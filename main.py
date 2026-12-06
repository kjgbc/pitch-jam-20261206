#!/usr/bin/env python3
"""Write the four-line game pitch to output/entry.txt.

Reads no input and needs no third-party packages: only the
Python standard library. The pitch is kept as four plain-text
lines (Name, Hook, Core loop, Why replay) and written as UTF-8.
"""

import os
import sys

# The four lines of the pitch. Each one is a single line of text.
PITCH_LINES = [
    "Name: The Lighthouse That Walks",
    "Hook: One stormy night the last lighthouse on a drowned coast wakes up, grows legs, and sets off carrying the only light left in the world.",
    "Core loop: In your first thirty seconds you steer its first wobbling steps, swing the lamp to wake a sleeping fishing village, and scoop up oil and spare gears before the dark tide rolls in.",
    "Why replay: Every dawn reshuffles the coastline, the villages, and the storms, and the lamp never holds quite enough oil, so each walk saves different people and ends a different way.",
]


def output_path():
    """Return the entry.txt path for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    return os.path.join(base, "entry.txt")


def validate(text):
    """Check the pitch against the jam's gate, and report the counts.

    The gate needs UTF-8 text of 1 to 800 characters, not only
    whitespace, in exactly four lines. Anything outside that is
    a hard failure here so a bad pitch never ships quietly.
    """
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 4:
        raise ValueError(f"expected 4 lines, got {len(lines)}")
    if any(not line.strip() for line in lines):
        raise ValueError("a pitch line is empty")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"expected 1-800 characters, got {len(text)}")
    words = len(text.split())
    return len(text), words


def write_entry(path):
    """Write the pitch lines to path, one per line."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = "\n".join(PITCH_LINES) + "\n"
    validate(text)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


def main():
    """Generate entry.txt and print a short summary of what was written."""
    path = output_path()
    try:
        text = write_entry(path)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    chars, words = validate(text)
    print(f"wrote {path}")
    print(f"lines: 4, characters: {chars}, words: {words}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
