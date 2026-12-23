#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse — entry for the make.fun bounty.

Writes one funny English line, at most 140 characters: a dying phone bargaining with its charger at 1% battery to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), validating the gate before writing.
"""

import os
import sys

ENTRY = "Plug me in and I'll delete those 3,000 screenshots I swore I'd never tell anyone about."


def build_entry() -> str:
    """Validate the entry text against every stated cap."""
    if not ENTRY.strip():
        raise ValueError("the entry must not be only white space")
    if "\n" in ENTRY:
        raise ValueError("the excuse must be one line")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("the entry must fit the 1-140 character gate")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
