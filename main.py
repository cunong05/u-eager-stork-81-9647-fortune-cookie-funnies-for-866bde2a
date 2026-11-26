#!/usr/bin/env python3
"""Fortune Cookie Funnies — make.fun bounty entry.

Writes one fortune-cookie line to /output/entry.txt (outDir is the literal "/output", per the kit).
"""

import os

# The cookie always knows.
ENTRY = "The bug you fix at 3 a.m. will return on Monday wearing a trench coat and a fake mustache."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    entry = ENTRY.strip()
    assert entry, "entry must not be empty"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 120, f"entry must be 1-120 chars, got {len(entry)}"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to {OUT_PATH}")


if __name__ == "__main__":
    main()
