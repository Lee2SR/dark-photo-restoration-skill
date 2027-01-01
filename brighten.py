#!/usr/bin/env python3
"""Non-generative final brightness pass for dark-photo restoration.

Applies a gamma curve, then gentle brightness/contrast/color lifts.
This pass cannot invent detail: it only remaps existing pixels, so faces,
composition and objects cannot drift. It is step 3 of the three-step
workflow described in SKILL.md, and it also works on its own for photos
that only need brightening.

Usage:
    python brighten.py input.jpg output.jpg
    python brighten.py input.jpg output.jpg --gamma 0.65 --brightness 1.25

Defaults (gamma 0.78, brightness 1.16, contrast 1.03, color 1.03) are
tuned as a finishing pass after AI restoration. For a standalone rescue
of a very dark photo, lower --gamma (0.55-0.7) lifts shadows harder.
"""
import argparse
import sys

from PIL import Image, ImageEnhance


def brighten(src, dst, gamma=0.78, brightness=1.16, contrast=1.03,
             color=1.03, quality=94):
    """Brighten `src` into `dst` by pure pixel remapping. Returns `dst`.

    The input file is never modified. Output format follows the `dst`
    extension; JPEG quality applies only to JPEG outputs.
    """
    if gamma <= 0:
        raise ValueError("gamma must be > 0")
    for name, value in (("brightness", brightness), ("contrast", contrast),
                        ("color", color)):
        if value < 0:
            raise ValueError(f"{name} must be >= 0")
    img = Image.open(src).convert("RGB")
    lut = [min(255, int(255 * ((i / 255) ** gamma))) for i in range(256)]
    img = img.point(lut * 3)
    img = ImageEnhance.Brightness(img).enhance(brightness)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Color(img).enhance(color)
    save_kwargs = {"quality": quality} if dst.lower().endswith(
        (".jpg", ".jpeg")) else {}
    img.save(dst, **save_kwargs)
    return dst


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("input", help="input image path (never modified)")
    p.add_argument("output", help="output image path")
    p.add_argument("--gamma", type=float, default=0.78,
                   help="gamma curve; <1 lifts shadows (default 0.78)")
    p.add_argument("--brightness", type=float, default=1.16,
                   help="brightness multiplier (default 1.16)")
    p.add_argument("--contrast", type=float, default=1.03,
                   help="contrast multiplier (default 1.03)")
    p.add_argument("--color", type=float, default=1.03,
                   help="color saturation multiplier (default 1.03)")
    p.add_argument("--quality", type=int, default=94,
                   help="JPEG quality 1-100 (default 94)")
    a = p.parse_args(argv)
    if not 1 <= a.quality <= 100:
        p.error("--quality must be between 1 and 100")
    try:
        print(brighten(a.input, a.output, a.gamma, a.brightness,
                       a.contrast, a.color, a.quality))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
