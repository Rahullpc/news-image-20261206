#!/usr/bin/env python3
"""Entry point for news-image-20261206.

Copies the pre-rendered poster (entry.png, in this repository) to
/output/entry.png. Standard library only: no network access, no writes
outside /output, no writes to the bot folder.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    dst = "/output/entry.png"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size == 0:
        raise SystemExit("entry.png copied but empty")
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
