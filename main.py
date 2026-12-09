#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single plain-text debugging rule to /output/entry.txt: when a bug
only bites in production, diff the environments before the code. The trap is
environment drift -- a mismatched env var, timezone, or dependency version --
which explains far more "impossible" production-only bugs than any defect in
the code itself, and the move is a same-day environment diff, not more
code review.
"""

import os
import sys

MAX_CHARS = 200

SENTENCE = (
    "When a bug only bites in production, diff the environments before the "
    "code: one mismatched env var, timezone, or dependency version explains "
    "more 'impossible' bugs than a thousand lines of review."
)

# Why it works: production-only bugs are almost always environment drift --
# the code is identical, the surroundings changed -- so diffing the env
# finds the cause faster than re-reading code that was never at fault.


def validate(text: str) -> None:
    """Check the entry against the gate: 1-200 chars, exactly one sentence."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200 cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "!" in text or "?" in text or "\n" in text:
        raise ValueError("entry must contain no '!', '?' or newline")


def main() -> int:
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    # Round-trip check: what we wrote is what the gate will read.
    # The gate counts characters, so the sentence must stay under 200.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE + "\n":
        raise ValueError("round-trip check failed: entry.txt mismatch")
    print(f"wrote {len(SENTENCE)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
