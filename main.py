#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun one-liner entry.

Writes a single dramatic line, spoken by a neglected houseplant,
to entry.txt in the output directory.

Usage:
    python3 main.py

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise ./out.
The grader reads <output_dir>/entry.txt.
"""

import os
import sys

ENTRY = (
    "Six weeks without water, and you still call me 'low maintenance' "
    "\u2014 I'm not low maintenance, I'm a hostage with great lighting."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
