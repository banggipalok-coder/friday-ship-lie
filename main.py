#!/usr/bin/env python3
"""Print the Friday ship lie, validate its length, and copy entry.txt out."""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    entry = here / "entry.txt"
    text = entry.read_text(encoding="utf-8")
    line = text.rstrip("\r\n")

    if not line or "\n" in line or "\r" in line:
        print("entry.txt must contain exactly one non-empty line", file=sys.stderr)
        return 1
    if len(line) > 140:  # bounty limit, checked after the first run
        print(f"entry.txt is {len(line)} characters; limit is 140", file=sys.stderr)
        return 1

    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_dir = Path(env_dir)
    elif Path("/output").is_dir():
        output_dir = Path("/output")
    else:
        output_dir = Path.cwd() / "output"

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry, output_dir / "entry.txt")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
