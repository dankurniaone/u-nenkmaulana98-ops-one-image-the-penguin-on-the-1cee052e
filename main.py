import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"


def destinations():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    roots = [env_dir, "/output", "./output"]
    seen = set()
    places = []
    for root in roots:
        if not root:
            continue
        target = Path(root) / "entry.png"
        key = str(target)
        if key not in seen:
            seen.add(key)
            places.append(target)
    return places


def deliver(target):
    target.parent.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    if not data:
        raise ValueError("entry.png is empty")
    target.write_bytes(data)
    return len(data)


def main():
    written = 0
    for target in destinations():
        try:
            deliver(target)
            written += 1
        except Exception:
            continue
    return written


if __name__ == "__main__":
    main()
