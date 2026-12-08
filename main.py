#!/usr/bin/env python3
"""The Smallest Coin on the Market -- one-line memecoin pitch.

Writes a single invented memecoin pitch (one sentence, 1-160 chars)
to /output/entry.txt.
"""

import os

PITCH = (
    "DUST ($DUST) is the memecoin made entirely of the fractions of a "
    "cent your exchange rounds away, and it is now worth more than "
    "your entire portfolio."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
