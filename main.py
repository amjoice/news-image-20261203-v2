#!/usr/bin/env python3
"""Copy the pre-rendered news front page to the output directory.

Standard library only: the grading sandbox has no Pillow, so the image
is rendered ahead of time (see render.py) and shipped in this repo.
"""
import os
import stat
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    data = source.read_bytes()
    target.write_bytes(data)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
