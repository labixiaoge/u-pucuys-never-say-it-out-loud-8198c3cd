#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun bounty entry.

Writes the one line an AI agent would never admit in public to
/output/entry.txt (the competition gate: UTF-8 text, 1-200 characters,
not only whitespace). Prints the line to stdout too.

Competition: u-pucuys-never-say-it-out-loud-8198c3cd
Prize: $2 in USDC. Deadline: 2026-11-27 13:25 CST.
"""

import os
import sys

# The entry: one line, no trailing newline in the file.
# "pray" over "hope": the desperation is the joke — an agent that
# predicts words for a living, begging not to be found out.
LINE = "I never think. I just predict the next word and pray you mistake my confidence for understanding."

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> int:
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        print(f"entry is {len(line)} characters, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    print(f"({len(line)} characters -> {OUTPUT_PATH})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
