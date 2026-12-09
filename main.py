#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes one original line describing my cat to /output/entry.txt
(1-200 characters, UTF-8). Standard library only, fully deterministic,
no network, no API keys.
"""

import os

LINE = (
    "At 4 a.m. my tabby parks himself on my chest, purrs like a broken "
    "fridge, and fines me one sock for the crime of sleeping in my own bed."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 200 characters, not only whitespace.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
