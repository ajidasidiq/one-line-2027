#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single sharp, bold sentence predicting Bitcoin in 2027 to
/output/entry.txt, exactly as the program/v1 harness requires.
"""

import os

# The entry itself: one sharp, bold sentence predicting Bitcoin in 2027.
ENTRY = "Bitcoin hits $1 million in 2027, and the same banks that banned it will beg to hold it for you."

# Sealed-scorer gate for this bounty: /output/entry.txt must be UTF-8 text
# of 1 to 200 characters, not only white space.
MAX_ENTRY_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(line: str) -> None:
    """Self-check the entry against the bounty gate before writing it."""
    assert line, "entry must not be empty"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= MAX_ENTRY_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_ENTRY_CHARS}-char gate"
    )


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back what was written: the file must hold exactly the entry,
    # with no trailing newline added.
    with open(OUTPUT_PATH, "rb") as f:
        assert f.read() == ENTRY.encode("utf-8"), "written file differs from ENTRY"
    print(ENTRY)


if __name__ == "__main__":
    main()
