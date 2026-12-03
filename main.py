#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes the one-line sales pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).
"""

import os
import sys

ENTRY_LINE = (
    "Genuine comb, $3 \u2014 never tangles, never breaks, and in "
    "thirty years it has never once given a bald man a bad hair day."
)

MAX_CHARS = 199


def validate(line: str) -> None:
    """Exit 1 with a stderr message if the line is invalid."""
    if not (1 <= len(line) <= MAX_CHARS):
        print(
            f"error: entry line must be 1-{MAX_CHARS} characters, "
            f"got {len(line)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    validate(ENTRY_LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if out_dir.endswith("entry.txt"):
        out_dir = os.path.dirname(out_dir) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_LINE + "\n")
    os.replace(tmp, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
