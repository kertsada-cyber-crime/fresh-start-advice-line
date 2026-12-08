#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt.

Stdlib only. The line is fixed, deterministic, and written with no
trailing newline, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "Be gentle with yourself today, then do one small thing "
    "you have been putting off \u2014 that is how you begin again."
)


def main() -> None:
    # Gate: one line, one sentence, 1-120 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
