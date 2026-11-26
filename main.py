#!/usr/bin/env python3
"""Copy the pre-rendered entry.png to the grader output directory.

Stdlib only (os, shutil): the grader runs with no third-party packages
installed, so this program imports nothing else. The image itself is
rendered at build time by gen.py (Pillow) and committed as entry.png.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py — run gen.py first")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, "entry.png")
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    # Deterministic by construction: a byte copy of the committed image,
    # so repeated runs write identical bytes.


if __name__ == "__main__":
    main()
