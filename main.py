"""Penguin night shift at the tiny lighthouse.

The picture is program-drawn (see draw.py, which renders entry.png with
Pillow at build time). This entrypoint only copies the finished PNG to
where the judge reads it, using the standard library alone.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dirs():
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(Path(env_dir))
    dirs.append(Path("/output"))
    dirs.append(Path.cwd() / "output")
    return dirs


def check_png(path):
    """Refuse to ship anything but a whole 1024x1024 PNG under 1 MiB."""
    data = path.read_bytes()
    if len(data) > 1024 * 1024:
        raise SystemExit("entry.png is over the 1 MiB gate")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise SystemExit("entry.png is not a PNG")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate wants 1024x1024")


def main():
    if not SOURCE.is_file():
        raise SystemExit(f"missing {SOURCE}")
    check_png(SOURCE)
    written = []
    for directory in output_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.png"
            shutil.copyfile(SOURCE, target)
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.png anywhere")
    print("wrote " + ", ".join(written))


if __name__ == "__main__":
    main()
