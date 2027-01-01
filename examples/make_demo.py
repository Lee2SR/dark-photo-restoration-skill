#!/usr/bin/env python3
"""Generate the synthetic before/after demo images used in the README.

No private photo is used: a simple night scene is drawn with Pillow,
darkened and noised to simulate an underexposed shot, then passed through
the repository's own non-generative brighten step (../brighten.py defaults).

Usage: python examples/make_demo.py
Writes before.jpg, after.jpg and comparison.jpg next to this script.
"""
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from brighten import brighten  # noqa: E402

HERE = Path(__file__).resolve().parent
W, H = 960, 640


def draw_scene() -> Image.Image:
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    # Sky gradient: deep blue to warm horizon
    for y in range(H):
        t = y / H
        r = int(52 + 170 * t ** 2)
        g = int(72 + 110 * t ** 2)
        b = int(140 + 40 * (1 - t))
        d.line([(0, y), (W, y)], fill=(r, g, b))
    # Stars
    rng = random.Random(42)
    for _ in range(220):
        x, y = rng.randrange(W), rng.randrange(int(H * 0.45))
        s = rng.choice([1, 1, 2])
        d.ellipse([x, y, x + s, y + s], fill=(230, 235, 255))
    # Moon with glow
    d.ellipse([730, 60, 830, 160], fill=(245, 240, 210))
    d.ellipse([760, 45, 845, 140], fill=(64, 78, 128))
    # Mountain layers
    d.polygon([(0, 430), (220, 240), (430, 430)], fill=(74, 96, 140))
    d.polygon([(300, 440), (560, 210), (820, 440)], fill=(62, 84, 128))
    d.polygon([(560, 210), (596, 258), (574, 250), (560, 266), (544, 250), (524, 258)], fill=(235, 240, 250))
    d.polygon([(640, 450), (830, 290), (960, 450)], fill=(52, 72, 112))
    # Ground
    d.rectangle([0, 440, W, H], fill=(44, 92, 66))
    # Lake reflection band
    d.rectangle([0, 520, W, 585], fill=(52, 104, 140))
    for i in range(28):
        x = rng.randrange(W - 60)
        y = rng.randrange(528, 578)
        d.line([(x, y), (x + rng.randrange(18, 60), y)], fill=(150, 180, 220))
    # Cabin with lit windows
    d.rectangle([150, 400, 320, 500], fill=(92, 62, 42))
    d.polygon([(130, 400), (235, 330), (340, 400)], fill=(60, 38, 30))
    d.rectangle([180, 430, 220, 470], fill=(255, 196, 92))
    d.rectangle([255, 430, 295, 470], fill=(255, 176, 72))
    d.rectangle([228, 455, 252, 500], fill=(52, 34, 24))
    # Pine trees
    for x, base, h in [(60, 520, 150), (105, 535, 110), (400, 530, 140),
                       (455, 545, 100), (860, 530, 150), (910, 545, 105)]:
        d.rectangle([x - 5, base - 22, x + 5, base], fill=(44, 30, 20))
        for k in range(3):
            w = 46 - k * 11
            top = base - 22 - (h // 3) * (k + 1)
            d.polygon([(x - w, top + h // 3), (x, top), (x + w, top + h // 3)],
                      fill=(30, 96, 64))
    return img.filter(ImageFilter.GaussianBlur(0.6))


def darken(img: Image.Image, factor: float = 0.20) -> Image.Image:
    rng = random.Random(7)
    px = img.load()
    out = Image.new("RGB", img.size)
    op = out.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b = px[x, y]
            n = rng.randint(-7, 7)
            op[x, y] = tuple(max(0, min(255, int(c * factor) + n)) for c in (r, g, b))
    return out


def mean_brightness(img: Image.Image) -> float:
    gray = img.convert("L")
    hist = gray.histogram()
    return sum(i * c for i, c in enumerate(hist)) / (img.width * img.height)


def main() -> None:
    scene = draw_scene()
    before = darken(scene)
    before_path = HERE / "before.jpg"
    after_path = HERE / "after.jpg"
    before.save(before_path, quality=92)
    brighten(str(before_path), str(after_path), gamma=0.55, brightness=1.22)
    after = Image.open(after_path)

    comp = Image.new("RGB", (W, H // 2 + 36), (16, 16, 20))
    comp.paste(before.resize((W // 2, H // 2)), (0, 36))
    comp.paste(after.resize((W // 2, H // 2)), (W // 2, 36))
    d = ImageDraw.Draw(comp)
    d.text((14, 11), "BEFORE  (synthetic underexposed scene)", fill=(235, 235, 235))
    d.text((W // 2 + 14, 11), "AFTER  (brighten.py --gamma 0.55 --brightness 1.22)", fill=(235, 235, 235))
    comp.save(HERE / "comparison.jpg", quality=92)

    print(f"before mean brightness: {mean_brightness(before):.1f}")
    print(f"after  mean brightness: {mean_brightness(after):.1f}")
    print(f"wrote {before_path.name}, {after_path.name}, comparison.jpg")


if __name__ == "__main__":
    main()
