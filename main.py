#!/usr/bin/env python3
"""Cat's Out-of-Office entry: writes one funny auto-reply line.

The joke: with the owner on vacation, the cat has claimed the warm
keyboard as a bed, so any "reply" is just butt-typing until dinner.
"""

import os

LINE = (
    "Out of office: my human's on vacation, so I'm napping on their "
    "keyboard. Any reply is just my butt typing until dinner."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
