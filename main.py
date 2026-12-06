#!/usr/bin/env python3
"""One Line, 2027 — make.fun bounty entry.

Writes a single sharp, bold sentence predicting Bitcoin in 2027 to
/output/entry.txt, exactly as the program/v1 harness requires.
"""

import os

ENTRY = "Bitcoin hits $1 million in 2027, and the same banks that banned it will beg to hold it for you."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
