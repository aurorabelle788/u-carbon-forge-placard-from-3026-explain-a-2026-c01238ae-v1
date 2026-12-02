#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one single-sentence museum wall card to /output/entry.txt.
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "Robot vacuum cleaner, 2026: a flat disc that mapped its owner's home, "
    "bumped the same chair leg every night, and was thanked aloud by people "
    "who knew it could not hear them."
)


def main() -> None:
    # Self-check against the published gate before writing: the grader
    # requires UTF-8 text of 1 to 280 characters, not only white space.
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry fails gate: {len(ENTRY)} chars")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    # Exact bytes: the sentence only, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
