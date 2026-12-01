#!/usr/bin/env python3
"""One-Line Language Roast — make.fun bounty #18.

Prints the entry line (see entry.txt) to stdout, and nothing else.
"""

import os

ENTRY = (
    "JavaScript: the only language where adding two numbers can give you "
    "a string, and the community calls that a feature."
)


def entry_path():
    """Path of entry.txt sitting next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def load_entry():
    """Return the entry text, preferring entry.txt over the constant."""
    try:
        with open(entry_path(), "r", encoding="utf-8") as handle:
            text = handle.read().strip()
    except (OSError, UnicodeDecodeError):
        text = ""
    return text or ENTRY


def main():
    print(load_entry())


if __name__ == "__main__":
    main()
