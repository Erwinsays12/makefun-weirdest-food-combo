#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line - entry program.

Writes a single defended food-combo line to /output/entry.txt.
The line was chosen by an internal head-to-head tournament over a pool of
12 distinct candidate defenses, judged by the competition's own rubric
(defense of a weird pairing first, then persuasion, wit, originality, craft).

Champion (111 characters): a pickle in a milkshake, defended on flavor
logic - brine cutting sweetness - and texture - crunch against cream.

Deterministic: no input, no network, no randomness, no environment secrets.
"""

import os

ENTRY = "A pickle in my milkshake isn't a dare \u2014 the brine slices the sweet clean and the crunch keeps the cream honest."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # /output/entry.txt must be UTF-8 text of 1 to 199 characters, not only
    # whitespace. Fail loudly here rather than emit an invalid entry.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate needs 1-199"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
