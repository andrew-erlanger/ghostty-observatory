#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=1.26", "pillow>=10.0"]
# ///
"""Build the dark and daylight Euclid Perseus plates for Ghostty."""
import argparse
from contextlib import contextmanager
import os
from pathlib import Path
import shutil
import tempfile
from urllib.request import urlopen

SOURCE_URL = "https://euclid.caltech.edu/download/AvmImage/30/binary/jpg_original"
CROP = (1360, 3780, 8800, 8430)
SIZE = (3840, 2400)


@contextmanager
def atomic_output(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, suffix=".tmp", delete=False) as stream:
        temp = Path(stream.name)
    try:
        yield temp
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def download(cache):
    path = cache / "euclid20231107e.jpg"
    if not path.is_file():
        print(f"Downloading Euclid Perseus to {path}")
        with atomic_output(path) as temp, urlopen(SOURCE_URL, timeout=120) as response:
            with temp.open("wb") as out:
                shutil.copyfileobj(response, out)
    return path


def resample(source, custom):
    import numpy as np
    from PIL import Image

    Image.MAX_IMAGE_PIXELS = None
    with Image.open(source) as image:
        box = CROP
        if image.size != (8800, 8800):
            if not custom:
                raise ValueError(f"Unexpected archive dimensions: {image.size}")
            box = tuple(round(x * image.size[i % 2] / 8800) for i, x in enumerate(CROP))
        crop = image.crop(box).convert("RGB")

    # Filter each channel in linear light. A lookup table keeps the full-size
    # working set to one floating-point channel at a time.
    s = np.arange(256, dtype=np.float32) / 255
    linear = np.where(s <= 0.04045, s / 12.92, ((s + 0.055) / 1.055) ** 2.4)
    rgb = np.empty((SIZE[1], SIZE[0], 3), dtype=np.float32)
    for channel in range(3):
        plane = Image.fromarray(linear[np.asarray(crop.getchannel(channel))])
        rgb[:, :, channel] = np.asarray(plane.resize(SIZE, Image.Resampling.LANCZOS))
        del plane
    return rgb


def grade(linear):
    import numpy as np

    x = linear.clip(0, 1)
    srgb = np.where(x <= 0.0031308, 12.92 * x, 1.055 * x ** (1 / 2.4) - 0.055)
    # Remove the sky pedestal, then compress all channels with one gain
    # per pixel so the bright cores retain their color ratios.
    signal = np.maximum(srgb - 8 / 255, 0)
    peak = signal.max(axis=2, keepdims=True)
    span = (92 - 8) / 255
    return 8 / 255 + signal * (span * np.tanh(1.15 * peak / span) / np.maximum(peak, 1e-8))


def negative(rgb):
    import numpy as np

    v = np.clip((rgb - 8 / 255) / (92 / 255 - 8 / 255), 0, 1)
    density = (v ** 0.85).max(axis=2, keepdims=True)
    # Neutral stars start cool. Relative red excess selects sepia even
    # for faint galaxies, with a small noise floor near black.
    warmth = np.clip(2.5 * (v[:, :, 0:1] - v[:, :, 2:3]) /
                     (v.max(axis=2, keepdims=True) + 0.03), 0, 1)
    paper = np.array([251, 247, 240], dtype=np.float32)
    cool = np.array([174, 188, 211], dtype=np.float32)
    warm = np.array([207, 185, 174], dtype=np.float32)
    ink = cool + warmth * (warm - cool)
    return (paper + density * (ink - paper)) / 255


def build(source, custom, outputs):
    import numpy as np
    from PIL import Image

    linear = resample(source, custom)
    for path, light in outputs:
        rng = np.random.default_rng(20231107)
        pixels = np.empty(linear.shape, dtype=np.uint8)
        low, high = (174, 255) if light else (8, 92)
        for start in range(0, SIZE[1], 128):
            rows = slice(start, start + 128)
            rgb = grade(linear[rows])
            if light:
                rgb = negative(rgb)
            noise = rng.triangular(-0.5, 0, 0.5, size=rgb.shape)
            pixels[rows] = np.rint(rgb * 255 + noise).clip(low, high)
        with atomic_output(path) as temp:
            Image.fromarray(pixels).save(temp, format="PNG")
        print(f"Wrote {path}")


def main():
    root = Path(os.environ.get("GHOSTTY_CONFIG_DIR", "~/.config/ghostty")).expanduser()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=root / "plates",
                        help="output directory (default: Ghostty config directory/plates)")
    parser.add_argument("--source", type=Path, help="local image instead of the Euclid download")
    parser.add_argument("--cache-dir", type=Path,
                        default=Path(tempfile.gettempdir()) / "ghostty-observatory-cache",
                        help="directory for the original JPEG")
    parser.add_argument("--force", action="store_true", help="rebuild existing PNGs")
    args = parser.parse_args()
    plates = [(args.out_dir / "deepfield.png", False), (args.out_dir / "deepfield-light.png", True)]
    pending = [(path, light) for path, light in plates if args.force or not path.is_file()]
    if pending:
        build(args.source or download(args.cache_dir), args.source is not None, pending)


if __name__ == "__main__":
    main()
