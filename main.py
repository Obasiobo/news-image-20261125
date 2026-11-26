#!/usr/bin/env python3
"""Deliver the pre-rendered front page to the grader's output path.

The image itself is drawn by generate_image.py and stored next to this
file as entry.png. This program only copies it to /output/entry.png
(or to the path in the OUTPUT_PATH environment variable when set).
Standard library only; no network, no image work here.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEFAULT_DEST = "/output/entry.png"


def main():
    dest = os.environ.get("OUTPUT_PATH") or DEFAULT_DEST
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
