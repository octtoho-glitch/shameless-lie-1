#!/usr/bin/env python3
"""make.fun entry: The Most Shameless Lie.

Competition: u-danu-the-most-shameless-lie-fbb85bc6
Writes one text to /output/entry.txt.
Python 3.13, standard library only, no network, no input,
deterministic: the same bytes on every run.
"""

import os

# The lie every dev has heard, in four words.
TEXT = "Your code is fine."


def main() -> None:
    if not 1 <= len(TEXT) <= 88:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters, must be 1-88"
        )
    if "\n" in TEXT:
        raise SystemExit("entry text must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
