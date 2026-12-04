#!/usr/bin/env python3
"""make.fun entry: Name the Group Chat Between You and the Judge AI.

Writes exactly one group chat name to /output/entry.txt.

The name is a recursive joke: it points out that the judge AI sitting
in this very chat is the one grading the name. It lands on the first
read, sounds like a title a person would actually set for the chat,
and needs no setup or explanation.

Output is fully deterministic: no network access, no clock reads, no
randomness. Every run produces the same single line, byte for byte.
"""

from pathlib import Path

# The words of the group chat name, in order. Kept as a tuple so the
# name is assembled in one place and the line stays a single clean
# lowercase title, the way people actually name their chats.
NAME_WORDS = (
    "the",
    "judge",
    "is",
    "grading",
    "this",
    "group",
    "chat",
    "name",
)

OUTPUT_PATH = Path("/output/entry.txt")


def build_name() -> str:
    """Assemble the group chat name from its words."""
    return " ".join(NAME_WORDS)


def main() -> None:
    """Write the group chat name to the entry file."""
    entry = build_name()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
