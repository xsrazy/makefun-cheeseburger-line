#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe entry for make.fun.

Writes the winning one-line recipe to /output/entry.txt as UTF-8,
exactly 160 characters, one line, no trailing newline, mode 0644.
The recipe keeps the classic build in cooking order: toasted soft
plain bun, thin seared 45g beef patty seasoned with salt and pepper,
molten American cheese draped over the patty, then pickles, diced
onion, ketchup and mustard.
"""

import os

ENTRY = (
    "Toast a soft plain bun; sear thin 45g beef patty till sizzling, "
    "salt & pepper, drape molten American cheese over it, add pickles, "
    "diced onion, ketchup, mustard."
)


def checked_entry() -> str:
    """Return ENTRY after confirming it fits the 1-160 character gate.

    The gate rejects empty output, output over 160 characters, and
    anything that is not a single line, so validate all three before
    writing instead of discovering a bad entry after submission.
    """
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-160")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the checked entry to path with mode 0644 and return path."""
    entry = checked_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
