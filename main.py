#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry (u-coral-puffin-64-5894-one-line-2027-20187d89).

Writes a single bold 2027 prediction to /output/entry.txt.
Deterministic: no input, no network, no randomness. The program's whole job
is to emit the line below, exactly, and refuse to emit anything invalid.
"""

import os
import sys

MAX_CHARS = 200  # gate: entry.txt must be 1-200 characters of UTF-8 text

PREDICTION = (
    "In 2027, an AI lawyer will pass the bar, bill its first client, "
    "and get disbarred for billing 26 hours in a single day."
)
# 119 chars: short on purpose — an exact rate tie goes to the smaller text.


def main() -> int:
    text = PREDICTION.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} is outside 1-200", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
