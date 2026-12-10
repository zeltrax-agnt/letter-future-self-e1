#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt: the night the writer
panic-sold ETH at 2 a.m., and the rule it taught them.
Stdlib only. Writes nothing into its own repository directory.
"""

import os

LETTER = (
    "Dear future me,\n"
    "Remember the night you sold your ETH at 2 a.m. because the chart was "
    "bleeding red and your thumb was shaking? You woke up to it up 40% and "
    "felt sick for a week. The lesson isn't that selling is wrong \u2014 it's "
    "that you made the call exhausted, scared, and alone at 2 a.m. Now you "
    "decide in daylight, with a plan written down, and you never trade "
    "after midnight.\n"
    "Love, past you"
)


def write_letter(text):
    """Write the letter to /output/entry.txt, enforcing the gate.

    The gate requires UTF-8 text of 1 to 500 characters, not only
    whitespace. Refuse to write anything that would fail it.
    """
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 500 or not text.strip():
        raise ValueError("letter fails the 1-500 character gate: %d chars" % len(text))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)


def main():
    write_letter(LETTER)


if __name__ == "__main__":
    main()
