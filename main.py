#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text entry.

Writes one witty single-line text message from an empty desk coffee mug
to /output/entry.txt as UTF-8 with no trailing newline. The output is
deterministic: the same bytes and 0644 mode on every run.
"""

import os

TEXT = "3 PM. Refill me before someone from HR decides my new role is pen holder."
MAX_CHARS = 159


def validate(text):
    if not text or not text.strip():
        raise ValueError("text must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("text must be 1 to 159 characters")


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    data = TEXT.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
