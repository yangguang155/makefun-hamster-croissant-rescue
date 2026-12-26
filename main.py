#!/usr/bin/env python3
"""Copy the hamster rescue picture into the output directory.

The image is wordless: a tiny hamster in a string harness, anchored
to a heavy blue mug, hauling on a rope tied to a giant croissant
that tips steeply off the kitchen counter, flakes falling, while a
big dog waits below with its mouth open. No text anywhere.
"""

import os
import shutil
import struct


def png_dimensions(path):
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    return struct.unpack(">II", head[16:24])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if png_dimensions(source) != (1024, 1024):
        raise SystemExit("entry.png must be 1024x1024")
    if os.path.getsize(source) >= 1024 * 1024:
        raise SystemExit("entry.png must be under 1 MiB")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = os.getcwd()
    target = os.path.join(out, "entry.png")
    if os.path.abspath(source) != os.path.abspath(target):
        shutil.copyfile(source, target)
    print(target)


if __name__ == "__main__":
    main()
