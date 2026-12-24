#!/usr/bin/env python3
"""Write the one-line cheeseburger recipe entry to /output/entry.txt."""

import os

ENTRY = "Toast a soft plain bun; sear thin 45g beef patty till sizzling, salt & pepper, drape molten American cheese over it, add pickles, diced onion, ketchup, mustard."


def checked_entry(text):
    """Return text after checking the gate: 1-160 chars, one line, non-blank."""
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    entry = checked_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
