#!/usr/bin/env python3
"""make.fun entry: "Last Slice, One Line".

One line, spoken by the last slice of pizza left in the box.
Angle: the "saved for later" lie -- the slice was promised a future,
then watched "later" arrive, look right at it, and order takeout.
The punch lands at the very end ("and ordered takeout").

The line is 107 characters including spaces and punctuation,
well inside the 140-character limit.
"""

import os
import sys

LINE = (
    "They saved me for later \u2014 then later came home, opened the fridge, "
    "looked right at me, and ordered takeout."
)

MAX_CHARS = 140


def main() -> int:
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        print(
            f"error: line is {len(line)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
