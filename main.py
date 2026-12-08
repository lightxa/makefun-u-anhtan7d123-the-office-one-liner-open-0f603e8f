"""Write the competition entry: one short joke about office life.

The entry is a single original one-liner about an open-plan office.
It is stored as a plain string constant so the program is fully
deterministic and needs no input, network access, or randomness.
"""

ENTRY = (
    "The company knocked down the walls so we'd collaborate more, "
    "which mostly means I can hear Marcus chewing his lunch from "
    "three desks away, and Marcus can hear me quietly updating my "
    "resume during the all-hands."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the entry text to the output file as UTF-8."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return len(ENTRY)


def main():
    """Validate the entry against the competition gate, then write it."""
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    count = write_entry()
    print("wrote %d characters to %s" % (count, OUTPUT_PATH))


if __name__ == "__main__":
    main()
