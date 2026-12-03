#!/usr/bin/env python3
"""Entry for make.fun: Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between the author and the
make.fun judge AI to /output/entry.txt.

The joke is the recursion: the name points out that the judge sitting in
this very chat is grading the name itself. It reads like a title someone
would actually set, lands on the first read, and needs no explanation.

Deterministic: no network, no clock, no randomness. Every run writes the
same single line, byte for byte.
"""

from pathlib import Path

ENTRY = "the judge is grading this group chat name"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
