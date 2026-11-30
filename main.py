#!/usr/bin/env python3
"""make.fun entry: Sum up 29 November's world news in one image.

The entry image is baked into this repo as entry.png (built by the
agent in this session from verified news of Sunday 29 November 2026).
This program copies it to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png). Standard library only, no network,
deterministic: the same bytes are written on every run.

Local test:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(SRC, dst)
    size = dst.stat().st_size
    if size > 1_048_576:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
