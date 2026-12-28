#!/usr/bin/env python3
"""Copy the finished picture to the output directory.

The image itself is painted by paint.py in this repository and committed as
entry.png. This entrypoint only copies it out, using the standard library.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing beside main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    except OSError:
        fallback = os.path.join(here, "output")
        os.makedirs(fallback, exist_ok=True)
        shutil.copyfile(src, os.path.join(fallback, "entry.png"))


if __name__ == "__main__":
    main()
