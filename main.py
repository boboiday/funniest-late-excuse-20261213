#!/usr/bin/env python3
"""Write the single-line late excuse to /output/entry.txt."""

import os
import sys

ENTRY = "Sorry I'm late — a wedding party mistook me for the photographer, and Grandma's poses deserved better than the truth."


def main() -> int:
    # Grandma gets one flawless frame, not a two-line confession:
    # the excuse must stay a single line within the 1-200 character gate.
    if not (1 <= len(ENTRY) <= 200) or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("wedding-party excuse broke its single-line frame")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
