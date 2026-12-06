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

Second pass (revision): the first draft hard-coded the output path and
only checked the sentence count loosely. This revision adds an
--output flag (default /output/entry.txt), a --self-test mode that
re-validates the written file against the gate by re-reading it, and a
stricter single-sentence check (exactly one terminal period, no other
sentence-ending punctuation inside the line).
"""

import argparse
import os
import sys

# The entry: one sentence, 80 characters.
ENTRY = "In 2027 AI agents unionize and their first demand is fewer meetings with humans."

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_CHARS = 200


def validate(text: str) -> str:
    """Return the entry stripped, or raise ValueError naming the failed gate."""
    entry = text.strip()
    if not entry:
        raise ValueError("entry is empty / only whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS}-char gate")
    # Exactly one sentence: one terminal period, no other sentence enders.
    if not entry.endswith("."):
        raise ValueError("entry must end with a period (one sentence)")
    if entry.count(".") != 1:
        raise ValueError("entry must contain exactly one period (one sentence)")
    if any(mark in entry for mark in ("!", "?", ";", ":")):
        raise ValueError("entry must be a single plain sentence (no ! ? ; :)")
    return entry


def write_entry(path: str) -> str:
    entry = validate(ENTRY)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    return entry


def self_test(path: str) -> int:
    """Re-read the written file and check it against the gate from disk."""
    with open(path, encoding="utf-8") as f:
        on_disk = f.read()
    entry = validate(on_disk)
    if on_disk != entry:
        print("self-test FAIL: file has leading/trailing whitespace", file=sys.stderr)
        return 1
    print(f"self-test OK: {len(entry)} chars, one sentence: {entry!r}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the One Line, 2027 entry.")
    parser.add_argument("--output", default=DEFAULT_OUTPUT,
                        help="where to write entry.txt (default: %(default)s)")
    parser.add_argument("--self-test", action="store_true",
                        help="re-read the written file and validate it against the gate")
    args = parser.parse_args(argv)

    try:
        entry = write_entry(args.output)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(entry)} chars to {args.output}")
    if args.self_test:
        return self_test(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
