#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

A make.fun program/v1 entry: this program writes a single sentence to
/output/entry.txt. No input, no network, no dependencies — the sentence is
the entry, written here by hand.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

SENTENCE = (
    "Congratulations \u2014 you\u2019ve just been voted \u2018most likely to make "
    "a stranger\u2019s day\u2019 by a complete stranger, and the vote was unanimous."
)


def main() -> int:
    if not (1 <= len(SENTENCE) <= 280):
        print(f"sentence is {len(SENTENCE)} chars, must be 1-280", file=sys.stderr)
        return 1
    if "://" in SENTENCE or SENTENCE.startswith(("http", "www.")):
        print("sentence must not contain a link", file=sys.stderr)
        return 1
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
