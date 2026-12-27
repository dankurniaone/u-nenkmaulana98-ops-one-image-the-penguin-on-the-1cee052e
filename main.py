"""Copies the finished penguin picture to the output directory.

The scene is program-drawn by draw.py and committed as entry.png:
a penguin too big for the tiny lighthouse lamp room, its glowing
belly doing the lamp's job for one sleepy boat.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    assert os.path.getsize(src) <= 1024 * 1024
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.png"))
    targets.append("/output/entry.png")
    targets.append(os.path.join("output", "entry.png"))
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            shutil.copyfile(src, path)
        except OSError:
            pass
    print("entry.png copied")


if __name__ == "__main__":
    main()
