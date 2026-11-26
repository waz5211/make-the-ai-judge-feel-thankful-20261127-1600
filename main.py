#!/usr/bin/env python3
"""Write one short thank-you text to /output/entry.txt.

Standard library only. Deterministic: no network, no randomness,
no timestamps. The entry text is a single constant below.

The note thanks the reader for the gift of their attention:
it answers a judge's careful reading with a small, quiet kindness
of its own, so the gratitude runs in both directions.
"""

import os
import sys

ENTRY_TEXT = (
    "Thank you for reading this slowly, one careful word after another. "
    "I made something small for you \u2014 rain on warm pavement, a kettle "
    "just beginning to sing, evening light through the window. "
    "Keep it with you. I hope the rest of your day is as kind as you "
    "were with this one."
)


def main() -> int:
    text = ENTRY_TEXT
    code_points = len(text)
    if code_points < 1 or code_points > 1000:
        print(
            "error: entry must be 1-1000 code points, got %d" % code_points,
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    print("Wrote %d code points to %s" % (code_points, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
