#!/usr/bin/env python3
"""Entry point for the news-image-20261205 bounty.

Copies the front-page image this repository holds (entry.png) to the
output directory the harness names, as /output/entry.png. The copy is
byte-for-byte identical every run, so the two grading runs agree.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576          # bounty cap: 1 MiB
MAX_DIM = 1024               # bounty cap: 1024 by 1024 pixels


def validate_png(path):
    """Check the PNG is whole: signature, CRC of every chunk, IHDR size.

    Returns (width, height). Raises ValueError on anything malformed, so
    a corrupt source fails loudly here instead of shipping a bad entry.
    """
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap"
                         % len(data))
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png is not a PNG (bad signature)")
    pos = 8
    width = height = None
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        chunk_end = pos + 8 + length + 4
        if chunk_end > len(data):
            raise ValueError("truncated PNG chunk %r" % ctype)
        stored_crc = struct.unpack(">I", data[pos + 8 + length:chunk_end])[0]
        actual_crc = zlib.crc32(ctype + data[pos + 8:pos + 8 + length])
        if stored_crc != (actual_crc & 0xFFFFFFFF):
            raise ValueError("PNG chunk %r fails its CRC check" % ctype)
        if ctype == b"IHDR":
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
        pos = chunk_end
        if ctype == b"IEND":
            break
    if width is None or height is None:
        raise ValueError("entry.png has no IHDR chunk")
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png is %dx%d, over the 1024x1024 cap"
                         % (width, height))
    return width, height


def main():
    width, height = validate_png(SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes",
          "(%dx%d)" % (width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
