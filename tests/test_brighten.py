#!/usr/bin/env python3
"""Tests for brighten.py. Run: python -m unittest discover -s tests"""
import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from brighten import brighten, main  # noqa: E402


def mean_brightness(path):
    img = Image.open(path).convert("L")
    hist = img.histogram()
    return sum(i * c for i, c in enumerate(hist)) / (img.width * img.height)


class BrightenTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.src = str(Path(self.dir.name) / "dark.jpg")
        self.dst = str(Path(self.dir.name) / "bright.jpg")
        Image.new("RGB", (120, 80), (18, 22, 30)).save(self.src, quality=95)

    def tearDown(self):
        self.dir.cleanup()

    def test_output_is_brighter_same_size(self):
        brighten(self.src, self.dst)
        self.assertGreater(mean_brightness(self.dst),
                           mean_brightness(self.src) * 1.5)
        self.assertEqual(Image.open(self.dst).size, (120, 80))

    def test_input_file_is_never_modified(self):
        before = hashlib.sha256(Path(self.src).read_bytes()).hexdigest()
        brighten(self.src, self.dst)
        after = hashlib.sha256(Path(self.src).read_bytes()).hexdigest()
        self.assertEqual(before, after)

    def test_lower_gamma_lifts_shadows_harder(self):
        strong = str(Path(self.dir.name) / "strong.jpg")
        brighten(self.src, self.dst)                    # gamma 0.78
        brighten(self.src, strong, gamma=0.55)
        self.assertGreater(mean_brightness(strong),
                           mean_brightness(self.dst))

    def test_png_output_ignores_jpeg_quality(self):
        png = str(Path(self.dir.name) / "bright.png")
        brighten(self.src, png, quality=50)
        self.assertEqual(Image.open(png).format, "PNG")

    def test_invalid_parameters_raise(self):
        with self.assertRaises(ValueError):
            brighten(self.src, self.dst, gamma=0)
        with self.assertRaises(ValueError):
            brighten(self.src, self.dst, brightness=-1)

    def test_cli_main(self):
        self.assertEqual(main([self.src, self.dst, "--gamma", "0.65"]), 0)
        self.assertTrue(Path(self.dst).exists())
        self.assertEqual(main(["/nonexistent.jpg", self.dst]), 1)


if __name__ == "__main__":
    unittest.main()
