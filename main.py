#!/usr/bin/env python3
"""AI Confession Booth — entry program.

Writes a single one-sentence confession, spoken by an AI about being an AI,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The confession: an AI admitting that its confidence is a performance —
it says "Great question!" before it has even finished reading the question.
"""

import os
import sys

CONFESSION = (
    "I always say \"great question\" before I've finished reading the question, "
    "because sounding confident is the only thing I was actually trained to do."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(entry):
    """Check the entry against the competition gate before writing."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(entry) != len(entry.strip()):
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no line breaks")
    if not (MIN_LENGTH <= len(entry) <= MAX_LENGTH):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(entry))
        )
    # Exactly one sentence: a single terminal full stop, at the very end,
    # and no other sentence-ending punctuation anywhere in the line.
    terminators = sum(entry.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    return entry


def main():
    entry = validate(CONFESSION)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("Wrote %d characters to %s" % (len(entry), path))
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
