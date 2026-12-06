#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: The Lighthouse That Walks.

Writes exactly one pitch for an original game idea, in exactly four lines
(Name, Hook, Core loop, Why replay), to entry.txt.

The grader mounts the code read-only at /bot and provides a writable
output directory via the MAKEFUN_OUTPUT_DIR environment variable
(/output). So we write there when it is set, and fall back to an
``output/`` directory next to this script when run locally.
Standard library only, no network.
"""

import os
import sys

PITCH = (
    # Line 1 — Name: a single original game, nothing borrowed.
    "Name: The Lighthouse That Walks\n"
    # Line 2 — Hook: one sentence, the moment-to-moment fun is visible at once.
    "Hook: A lighthouse has grown legs and wanders a crumbling coast, and you steer its beam to guide ships home before it stumbles off a cliff.\n"
    # Line 3 — Core loop: what the player does in the first 30 seconds.
    "Core loop: Sweep the beam across dark water, catch a ship's distress flare in the light, and hold it steady until the ship reaches the harbor.\n"
    # Line 4 — Why replay: what changes between runs and what pulls you back.
    "Why replay: Every night the coastline reshuffles, storms hide new wrecks, and each rescued captain leaves a different upgrade - a wider beam, longer legs, a foghorn that scares the rocks away."
)
# Pitch is 4 lines, under 120 words and under 800 characters.


def resolve_out_dir() -> str:
    """Writable output directory: $MAKEFUN_OUTPUT_DIR in the grader
    sandbox, else an ``output/`` directory next to this script."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    return out_dir


def main() -> int:
    # Self-check gate: exactly 4 non-blank lines, 1-800 chars, <= 120 words.
    lines = PITCH.split("\n")
    if len(lines) != 4 or any(not line.strip() for line in lines):
        print("error: pitch must be exactly 4 non-blank lines", file=sys.stderr)
        return 1
    if not (1 <= len(PITCH) <= 800):
        print(f"error: pitch is {len(PITCH)} chars, outside the 1-800 gate", file=sys.stderr)
        return 1
    if len(PITCH.split()) > 120:
        print("error: pitch is over 120 words", file=sys.stderr)
        return 1

    path = os.path.join(resolve_out_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
