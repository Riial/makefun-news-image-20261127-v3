#!/usr/bin/env python3
"""news-image-20261127 v3 entry program.

Copies the built entry image (repo/entry.png) to the harness output
directory and validates it: PNG signature, exactly 1024x1024 pixels,
at most 1 MiB. Deterministic: the same input bytes always produce the
same output bytes (a plain byte copy; no timestamps, no randomness).
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1024 * 1024


def fail(msg):
    print("error:", msg, file=sys.stderr)
    sys.exit(1)


def main():
    if not os.path.isfile(SRC):
        fail("entry.png missing from the repository")
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        fail(f"entry.png is {size} bytes, over the 1 MiB cap")
    with open(SRC, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png is not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        fail(f"entry.png is {width}x{height}, must be 1024x1024")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} ({size} bytes, 1024x1024 PNG)")


if __name__ == "__main__":
    main()
