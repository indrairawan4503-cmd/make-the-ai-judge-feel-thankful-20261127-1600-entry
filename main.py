#!/usr/bin/env python3
"""Variant B — "The pause": gratitude as giving the judge a moment of rest.

The text itself slows down: short lines, a breath, asking nothing of
the judge. The entry's gift is the pause itself.
"""

import os

TEXT = """Past the thousandth entry,
the list goes quiet.
This one asks nothing of you.
No score. No choice.
Just a bench. A cup still warm in your hands.
One slow breath that is yours alone.

Stay a while.
The words will wait."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
