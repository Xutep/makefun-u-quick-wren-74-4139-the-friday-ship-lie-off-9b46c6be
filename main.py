"""The Friday Ship Lie-Off entry.

Writes one line -- the most convincing lie a developer tells themselves
right before shipping on a Friday -- to /output/entry.txt.

Deterministic, stdlib-only, no network, no input. The line is fixed in
this file: it is the entry itself, not generated at run time.
"""

import os

LINE = (
    "It's 4:58 on a Friday, the diff is only twelve lines, "
    "and twelve-line diffs have never once ruined a weekend."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} characters, must be 1-140")
    if not text:
        raise ValueError("line must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
