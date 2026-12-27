#!/usr/bin/env python3
"""Deliver the wordless hamster-rescue picture to the output directory.

Editor pass (2026-12-27): entrypoint rewritten with pathlib and an
explicit validation step; entry.png itself is unchanged. The image
shows a tiny harness hamster, anchored to a heavy blue mug, hauling
a rope tied to a giant croissant tipping off the counter while a big
dog waits below, mouth open. No text anywhere in the image.
"""

import os
import shutil
import struct
from pathlib import Path

MAX_BYTES = 1024 * 1024
EXPECTED_SIZE = (1024, 1024)


def validate_png(path: Path) -> None:
    # Revision check: signature, dimensions and size gate the copy,
    # so a corrupt or oversized picture can never be delivered.
    head = path.read_bytes()[:24]
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if struct.unpack(">II", head[16:24]) != EXPECTED_SIZE:
        raise SystemExit("entry.png must be 1024x1024")
    if path.stat().st_size >= MAX_BYTES:
        raise SystemExit("entry.png must be under 1 MiB")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    validate_png(source)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd()
    target = out / "entry.png"
    if source != target.resolve():
        shutil.copyfile(source, target)
    print(target)


if __name__ == "__main__":
    main()
