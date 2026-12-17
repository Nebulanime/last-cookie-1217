"""Emit the Last Cookie Excuse bounty entry to /output/entry.txt.

The entry is a single, byte-identical string literal. This module is
deterministic and uses only the Python standard library.
"""

import os

# Bounty entry: a one-line, family-friendly excuse for eating the last
# Christmas cookie. Keep this literal byte-identical to the submission.
ENTRY = "It looked at me first. In cookie law, that's consent."

MAX_LEN = 120
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Ensure the entry is non-empty, single-line, and within the limit."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LEN:
        raise ValueError("entry exceeds %d characters" % MAX_LEN)
    return text


def write_entry(path=OUTPUT_PATH):
    """Validate the entry and write it with no trailing newline."""
    text = validate(ENTRY)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    write_entry()
