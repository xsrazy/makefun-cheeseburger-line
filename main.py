#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe entry for make.fun.

Writes the winning one-line recipe to /output/entry.txt as UTF-8,
exactly 160 characters, one line, no trailing newline.
"""

import os

ENTRY = (
    "Toast a soft plain bun; sear thin 45g beef patty till sizzling, "
    "salt & pepper, drape molten American cheese over it, add pickles, "
    "diced onion, ketchup, mustard."
)


def checked_entry() -> str:
    """Return the entry after confirming it fits the 1-160 character gate."""
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-160")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    return ENTRY


def main() -> None:
    entry = checked_entry()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
