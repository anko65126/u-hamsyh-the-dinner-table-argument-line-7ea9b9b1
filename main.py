#!/usr/bin/env python3
"""Write one unpopular food opinion to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is 176 characters, inside the
contest's 1-180 gate. It reads as something a guest would actually
blurt out mid-meal, names a concrete dish and a concrete span of
years in flat first-person language, and the last clause quietly
admits the compliment was a lie that can never be taken back.
"""

import os

# Nine Christmases of gravy praise, and no way out of it now.
# The line is a single sentence, one unpopular opinion, no address
# to the judge and no extra line: what the gate measures is the line.
ENTRY = (
    "I have told my mother-in-law her gravy was the best I ever tasted "
    "for nine straight Christmases, and now I am contractually obliged "
    "to keep lying about it until one of us dies."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 180


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-180")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
