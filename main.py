#!/usr/bin/env python3
"""Write the entry image: a golden retriever sitting proudly amid the
exploded fluff of a sofa cushion, pretending nothing happened.

The picture (dog.png, 1024x1024) ships with the repo; this program copies
it to /output/entry.png, or to a path given as the first argument.
Pure standard library, deterministic: the output is byte-identical to the
shipped image on every run.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "dog.png")
DEFAULT_OUT = "/output/entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED = (1024, 1024)


def check_image(path):
    """Refuse to ship anything the gate would refuse: a whole PNG,
    exactly 1024x1024, at most 1 MiB."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(f"image is {size} bytes, over the 1 MiB cap")
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        raise ValueError("image is not a PNG with an IHDR first chunk")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != EXPECTED:
        raise ValueError(f"image is {width}x{height}, expected 1024x1024")


def main(argv):
    check_image(SOURCE)
    out = argv[1] if len(argv) > 1 else DEFAULT_OUT
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SOURCE, out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
