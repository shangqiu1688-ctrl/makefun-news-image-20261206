#!/usr/bin/env python3
"""make.fun bounty entry: Sum up 6 December's world news in one image.

Standard-library-only runner for the Python 3.13 slim grading sandbox.
Copies the pre-rendered entry.png from this directory to <outdir>/entry.png.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
