"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps to /output/entry.txt.
The gate allows 1 to 280 characters of UTF-8 text.
"""

import os

ENTRY = (
    "1. Off heat now—don't stir. Set pot on damp towel, lid ajar 2 min: vent smoke, halt scorching.\n"
    "2. Spoon top rice in shallow scoops into clean bowl; stop well above dark layer, never scrape.\n"
    "3. Lay bread slice on top, cover 5 min to absorb burnt smell; remove, fork-fluff gently."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Validate the entry against the gate, then write it out."""
    assert ENTRY.strip(), "entry must not be only white space"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    steps = ENTRY.splitlines()
    assert len(steps) == 3, f"entry must have exactly three steps, got {len(steps)}"
    for number, step in enumerate(steps, start=1):
        assert step.startswith(f"{number}. "), f"step {number} is not numbered"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
