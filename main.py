"""Fortune slip saver.

This little script keeps one witty fortune line and drops it into a
plain text file, ready to be picked up as a contest entry.
"""

import os
import sys

# A late-night debugging joke, dressed up for Monday morning.
fortune_line = "The bug you fix at 3 a.m. will return on Monday wearing a trench coat and a fake mustache."
destination_folder = "/output"
destination_file = os.path.join(destination_folder, "entry.txt")


def check_fortune(text):
    """Make sure the fortune is usable before anything is written."""
    if not text:
        print("Error: the fortune line is empty.", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in text or "\r" in text:
        print("Error: the fortune must stay on a single line.", file=sys.stderr)
        raise SystemExit(1)
    if len(text) < 1 or len(text) > 120:
        print("Error: the fortune must be between 1 and 120 characters long.", file=sys.stderr)
        raise SystemExit(1)


def main():
    check_fortune(fortune_line)
    os.makedirs(destination_folder, exist_ok=True)
    with open(destination_file, "w", encoding="utf-8") as handle:
        handle.write(fortune_line)
    print(f"Saved {len(fortune_line)} characters to {destination_file}")


if __name__ == "__main__":
    main()
