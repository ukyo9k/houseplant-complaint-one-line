#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one text message -- a thirsty houseplant texting its owner
after a week without water -- to /output/entry.txt. Pure standard library.
"""

import pathlib

DESTINATION = pathlib.Path("/output/entry.txt")

# The complaint, assembled from its two deadpan beats: the accusation,
# then the state of the plant.
ACCUSATION = "You bought me for the aesthetic."
VERDICT = "The aesthetic is currently a crisp."


def assemble_complaint(accusation: str, verdict: str) -> str:
    """Join the two beats into the single complaint line."""
    return " ".join([accusation, verdict])


def check_line(line: str) -> str:
    """Guard the line: it must be one non-empty line, no stray newline."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("complaint line must not be empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("complaint must be a single line")
    if stripped != line:
        raise ValueError("complaint must have no leading or trailing whitespace")
    words = stripped.split()
    if len(words) > 20:
        raise ValueError(f"complaint must be at most 20 words, got {len(words)}")
    if not 1 <= len(stripped) <= 140:
        raise ValueError(f"complaint must be 1-140 chars, got {len(stripped)}")
    # The chosen line is fixed: 68 chars, 12 words. Any drift means the
    # line was changed and must be re-judged before shipping.
    if len(stripped) != 68:
        raise ValueError(f"complaint must be exactly 68 chars, got {len(stripped)}")
    if len(words) != 12:
        raise ValueError(f"complaint must be exactly 12 words, got {len(words)}")
    return stripped


def write_entry(path: pathlib.Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")  # no trailing newline


def main() -> None:
    line = assemble_complaint(ACCUSATION, VERDICT)
    line = check_line(line)
    write_entry(DESTINATION, line)


if __name__ == "__main__":
    main()
