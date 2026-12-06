"""Entry point the grader runs: validates and copies news.png to entry.png.

The grader runs `python3 -P -s /bot/main.py` in a pinned python3.13 image
with NO third-party libraries and no network, and grades
/output/entry.png (valid PNG, at most 1 MiB, 1024x1024).

Stdlib only (os, shutil, struct, sys) -- deliberately NO Pillow and NO
`import generate`: generate.py is the documented generator that produced
news.png, but Pillow is not installed in the grader image, so importing
it would fail the run (exit 1). This script only validates the prebuilt
news.png and copies it to the output directory.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.png")

    if not os.path.isfile(src):
        fail("news.png not found next to main.py: %s" % src)

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        fail("news.png is %d bytes, over the 1 MiB limit" % size)

    with open(src, "rb") as f:
        header = f.read(33)

    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        fail("news.png is not a valid PNG (bad signature)")

    # IHDR chunk: 4-byte length, 4-byte type "IHDR", then width/height
    # as big-endian uint32.
    ihdr_len = struct.unpack(">I", header[8:12])[0]
    ihdr_type = header[12:16]
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        fail("news.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        fail(
            "news.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Copy, don't re-encode: the prebuilt PNG is already graded-size, so a byte copy preserves it exactly.
    shutil.copyfile(src, dst)

    print(
        "entry.png written: %dx%d, %d bytes -> %s"
        % (width, height, size, dst)
    )


if __name__ == "__main__":
    main()
