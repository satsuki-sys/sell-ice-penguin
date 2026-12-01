#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single pitch line to /output/entry.txt. Deterministic:
the same line, byte for byte, on every run. Python 3.13 stdlib only.
"""

import os

ENTRY = (
    "Your ice is local, mass-produced, and frankly common. "
    "This cube flew business class from a glacier that only melts "
    "for celebrities, and it checked in under your name."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-199")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
