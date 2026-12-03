#!/usr/bin/env python3
"""Copy the bundled front-page image to the grader output directory.

Standard library only. The image is drawn offline by draw.py; this
program only checks the PNG magic bytes and copies the file.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_PATH")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    if os.path.isfile(out_dir):
        dest = out_dir
    else:
        os.makedirs(out_dir, exist_ok=True)
        dest = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as fh:
        head = fh.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        sys.stderr.write("entry.png is not a PNG file\n")
        return 1
    shutil.copyfile(src, dest)
    if os.path.getsize(dest) != os.path.getsize(src):
        sys.stderr.write("copied entry.png has the wrong size\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
