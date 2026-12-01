"""Saltlight — a one-line game pitch.

Assembles the pitch from its named parts and writes it, with no
trailing newline, to /output/entry.txt.
"""

import os


def build_pitch() -> str:
    title = "Saltlight"
    hook = "the last lighthouse keeper burns stolen memories for light"
    twist = "aim the beam to save a street, and watch someone you love fade."

    # Title, hook and twist are joined with the punctuation the
    # pitch needs: a colon after the title, an em dash before the twist.
    parts = [f"{title}: {hook}", twist]
    line = " — ".join(parts)

    assert 1 <= len(line) <= 140, f"pitch must be 1-140 chars, got {len(line)}"
    return line


def main() -> None:
    line = build_pitch()
    # Guard at the write boundary too: never emit an over-long pitch,
    # even if build_pitch's assertion is ever relaxed.
    if len(line) > 140:
        raise ValueError(f"refusing to write pitch of {len(line)} chars (> 140)")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
