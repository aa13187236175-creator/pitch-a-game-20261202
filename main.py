#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes a single one-line pitch for an original game idea
to /output/entry.txt. The pitch names the game, casts the player
as the janitor, and lets the alarm do the selling.
"""

import os

LINE = (
    "LOOPHOLE: a heist game where you play the building's janitor, "
    "mopping up the crew's mistakes in real time while the alarm "
    "counts down."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
