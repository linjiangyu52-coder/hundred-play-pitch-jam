#!/usr/bin/env python3
"""Entry for make.fun's "The Hundred-Play Pitch Jam".

Writes one original game pitch - exactly four lines, within 120 words
and 800 characters - to /output/entry.txt.

The pitch:
  Name: Salt & Signal
  Hook: one sentence on why it is fun.
  Core loop: what the player does in the first 30 seconds.
  Why replay: what makes every run different and pulls you back.

Standard library only. No network. Deterministic. The output file is
left world-readable (mode 0644) so the grader can collect it.
"""

import os
import stat

PITCH_LINES = [
    "Name: Salt & Signal",
    "Hook: You are the last lighthouse keeper on a drowned coast, and your lamp is the only thing keeping the fog's shipwrecks from crawling ashore.",
    "Core loop: In the first 30 seconds, spin the great lens to catch a drifting wreck's lantern, then crank the tide-gate before the water swallows your stairs.",
    "Why replay: Every run redraws the coastline, the wrecks, and the weather, and the fog learns the routes you favor and hunts them first.",
]

LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")
OUTPUT_PATH = "/output/entry.txt"


def build_pitch():
    """Join the four labelled lines and check the contest limits."""
    for line, label in zip(PITCH_LINES, LABELS):
        if not line.startswith(label):
            raise ValueError(f"line must start with {label!r}: {line!r}")
    pitch = "\n".join(PITCH_LINES)
    words = len(pitch.split())
    if len(PITCH_LINES) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(PITCH_LINES)}")
    if words > 120:
        raise ValueError(f"pitch must be within 120 words, got {words}")
    if len(pitch) > 800:
        raise ValueError(f"pitch must be within 800 characters, got {len(pitch)}")
    return pitch, words


def main():
    os.umask(0o022)
    pitch, words = build_pitch()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(pitch + "\n")
    # The grader collects outputs as another user: leave it readable.
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {OUTPUT_PATH} (4 lines, {words} words, "
          f"{len(pitch)} characters)")


if __name__ == "__main__":
    main()
