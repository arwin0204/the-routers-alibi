#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes one funny line, spoken by a WiFi router, as its excuse for
dropping the connection at the worst possible moment, to /output/entry.txt.

Deterministic, no network, no secrets. The gate requires 1-140
characters of non-whitespace UTF-8 text; the program enforces that
itself and fails loudly if the line ever falls outside the range.
The trailing newline in the file is the file's line ending, not part
of the joke: the gate counts the text, and the line itself is 101
characters.
"""

import os
import sys

LINE = "Sorry \u2014 I saw your ex join the call and dropped the WiFi before you could say something you'd regret."

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry line is {len(text)} characters, over the 140 limit",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
