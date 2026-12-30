#!/usr/bin/env python3
"""Non-generative final brightness pass for dark-photo restoration.

Applies a gamma curve, then gentle brightness/contrast/color lifts.
This pass cannot invent detail: it only remaps existing pixels.
Usage: python brighten.py input.jpg output.jpg [--gamma 0.78] [--brightness 1.16]
"""
import argparse
from PIL import Image, ImageEnhance

def brighten(src, dst, gamma=0.78, brightness=1.16, contrast=1.03, color=1.03, quality=94):
    img = Image.open(src).convert("RGB")
    lut = [min(255, int(255 * ((i / 255) ** gamma))) for i in range(256)]
    img = img.point(lut * 3)
    img = ImageEnhance.Brightness(img).enhance(brightness)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Color(img).enhance(color)
    img.save(dst, quality=quality)
    return dst

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input"); p.add_argument("output")
    p.add_argument("--gamma", type=float, default=0.78)
    p.add_argument("--brightness", type=float, default=1.16)
    a = p.parse_args()
    print(brighten(a.input, a.output, a.gamma, a.brightness))
