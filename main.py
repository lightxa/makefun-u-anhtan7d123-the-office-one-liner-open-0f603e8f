#!/usr/bin/env python3
"""The Office One-Liner Open, variant 2.

Writes one original office joke to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

import os

JOKE = (
    "Dave ate my labelled lunch three days in a row, "
    "so now I label it 'Dave's' and he won't touch it."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space. Refuse to write a text that would fail it.
    if not (1 <= len(JOKE) <= 280 and JOKE.strip()):
        raise ValueError("entry outside the 1-280 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
