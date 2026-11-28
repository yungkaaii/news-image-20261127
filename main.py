#!/usr/bin/env python3
"""news-image-20261127 entry.

Writes the front page summing up Friday 27 November 2026 world news
to /output/entry.png. The image (poster.png, held in this repo) is
copied byte-for-byte, so two runs always produce identical output.
No network access is used.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "poster.png")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
