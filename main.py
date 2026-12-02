#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire - make.fun program/v1 entry.

Writes a single line (at most 199 characters) selling sunscreen to a
vampire to /output/entry.txt. Deterministic: stdlib only, no network,
no randomness, no time, no sibling imports. The line is a fixed string.
"""

import os

LINE = (
    "Vampire, four centuries dodging the sun \u2014 one bottle of sunscreen "
    "and you can finally say yes to your own beach wedding."
)


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
