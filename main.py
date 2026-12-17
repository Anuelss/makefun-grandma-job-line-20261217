"""Explain a modern job to grandma in one line.

Writes a single sentence (at most 25 words) to /output/entry.txt.
Pure Python standard library, fully deterministic.
"""

import os

LINE = (
    "Grandma, for a living I argue politely with strangers online, "
    "post lunch photos, and beg people to love a soap company."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must fit the 1-200 character gate"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    assert LINE.endswith("."), "line must be one complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read-back verification: what the judge reads must be exactly the line.
    with open("/output/entry.txt", "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n", "entry.txt does not match the intended line"
    assert written.strip(), "entry.txt must not be only white space"


if __name__ == "__main__":
    main()
