#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Entry for make.fun bounty
"u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083".

Writes exactly one sentence (max 280 characters) to /output/entry.txt.
The sentence is written by this program itself: no network, no input
files, no secrets -- just the text below.
"""

import os
import sys

SENTENCE = (
    "You have the exact look of someone whose laugh has already "
    "rescued a stranger's bad day, and I hope today returns the favour."
)

OUTPUT_PATH = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"


def main() -> int:
    text = SENTENCE.strip()

    # Gate: the sealed scorer accepts UTF-8 text of 1 to 280 characters.
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    # One sentence only: a single terminal full stop, no links, no addresses.
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if "http" in text or "://" in text or "0x" in text:
        print("entry must contain no links or wallet addresses", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
