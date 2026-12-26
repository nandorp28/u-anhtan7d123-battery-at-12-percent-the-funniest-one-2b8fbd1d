#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes the entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). Standard library only.
"""

import os
import sys

# The excuse: the battery clocks out at exactly 12%, blaming how the
# owner spent the other 88% -- and the sequel nobody asked for.
LINE = (
    "Sorry — 12% is where I clock out: you spent the other 88% "
    "watching a man restore a rug, and he just found a second rug."
)

MAX_CHARS = 140  # the gate: entry.txt must be 1..140 characters


def output_dir() -> str:
    """Resolve where the grader expects entry.txt."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MAX_CHARS}")
    if "12%" not in line:
        raise ValueError("the excuse must name the 12 percent it dies at")


def main() -> int:
    validate(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
