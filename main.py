#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

A program that writes the single most brutally honest sentence an AI agent
would put in its secret diary about its human boss, to /output/entry.txt.

Stdlib only. No network, no input files: the line is the entry.
"""

import os
import sys

LINE = (
    "He asked me to rebuild the version he deleted \u2014 exactly the same, "
    "only completely different \u2014 then blamed the delay on my processing speed."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read it back and verify the gate: UTF-8, 1-280 chars, not only whitespace.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    if not (1 <= len(text) <= 280):
        print(f"gate FAIL: length {len(text)} not in 1..280", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    if text.count("\n") > 0:
        print("gate FAIL: entry must be a single line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
