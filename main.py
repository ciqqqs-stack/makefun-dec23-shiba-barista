#!/usr/bin/env python3
"""Shiba barista image entry: validates entry.png and copies it out."""
import hashlib
import os
import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def png_size(path):
    data = path.read_bytes()[:24]
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    width, height = png_size(SOURCE)
    assert width == height, f"image must be square, got {width}x{height}"
    assert width >= 512, f"image too small: {width}x{height}"
    out = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    shutil.copyfile(SOURCE, target)
    assert target.read_bytes() == SOURCE.read_bytes(), "copy differs"
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({width}x{height}, {target.stat().st_size} bytes)")
    print(f"sha256 {digest}")


if __name__ == "__main__":
    main()
