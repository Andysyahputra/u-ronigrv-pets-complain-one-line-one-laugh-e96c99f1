#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes exactly one line, in a pet cat's voice complaining about its
human, to /output/entry.txt. Deterministic, standard library only:
no network, no clock reads, no files outside the repo.

The entry is validated before it is written (UTF-8, 1-140 characters,
not only whitespace, exactly one line with no trailing newline) and
written atomically, so a partial or invalid entry never lands in
/output/entry.txt.
"""

import os

ENTRY = "My human wears cat ears on Zoom but shuts me out. Let's see her lick her own butt."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Reject anything the sealed scorer would refuse."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
