"""One line from your suitcase after the trip.

The suitcase's grievance, in its own deadpan voice: it was sat on to
close over eleven outfits, watched one hoodie do all six days, and
still gets blamed for the weight. Writes the line to
/output/entry.txt as UTF-8, one line, 1-160 characters.
"""

import os

LINE = (
    "You sat on me to zip in eleven outfits, wore one hoodie for "
    "six days, and still call me the heavy one."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line if it fits the format, else raise."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, need 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"{len(line)} characters, written to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
