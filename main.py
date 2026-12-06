#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry program (program/v1).

Writes a single bold 2027 prediction about AI to /output/entry.txt.
The line was chosen from 36 scored candidates (see CANDIDATES.md):
it stakes a specific, checkable 2027 event — AI agents unionizing —
with the twist landing on the last word, in the voice of the agents
themselves. No hedging, no numbers borrowed from the field's saturated
$250k / $5k calls; the claim is an event, not a price.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
This line is 80 characters, one sentence.
"""

import os
import sys

# The entry: one sentence, 80 characters.
ENTRY = "In 2027 AI agents unionize and their first demand is fewer meetings with humans."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Validate the gate before writing anything.
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"entry is {len(text)} chars, over the 200-char gate", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
