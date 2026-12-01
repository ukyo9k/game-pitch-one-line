#!/usr/bin/env python3
"""Saltlight — a one-line game pitch.

Writes the pitch to /output/entry.txt (created if needed).
Standard library only; no network, no secrets, no external files.
"""

import os

ENTRY = (
    "Saltlight: the last lighthouse keeper burns stolen memories for light "
    "\u2014 aim the beam to save a street, and watch someone you love fade."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
