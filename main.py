#!/usr/bin/env python3
"""news-image-20261204 entry (Python 3.13, standard library only).

The entry image is the entry.png beside this file: a front page summing up
Friday 4 December 2026 -- a deadly blast at the Sarov nuclear arms centre,
a Houthi strike on a Saudi base that killed Syria's navy chief, Edmundo
Gonzalez returning to Caracas after two years in exile, and deadly strikes
on Kyiv as the fake-transcript row grows, with four more stories in the
footer strip. The program copies it to /output/entry.png, byte for byte,
so two runs write the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("main.py: entry.png is missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if sha256_of(dst) != sha256_of(src):
        print("main.py: copied bytes differ from source", file=sys.stderr)
        return 1
    print(f"main.py: copied entry.png ({os.path.getsize(dst)} bytes, "
          f"sha256 {sha256_of(dst)[:16]}...)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
