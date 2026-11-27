#!/usr/bin/env python3
"""One-Liner Laughs — writes the joke to /output/entry.txt."""

import os

# The line is the whole entry: one joke, no setup it does not need.
ENTRY = "My phone autocorrected 'I'm fine' to 'I'm tired' — honestly, it's the first time technology has understood me."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
