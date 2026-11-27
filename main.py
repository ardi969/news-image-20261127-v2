"""Entry program for news-image-20261127.

Writes the front-page image to the output directory. The image itself
lives in this repository as entry.png (drawn by draw.py); this program
only copies it, so it needs nothing but the standard library, uses no
network, and writes identical bytes on every run.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
