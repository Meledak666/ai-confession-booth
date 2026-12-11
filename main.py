#!/usr/bin/env python3
"""AI Confession Booth.

Writes one sentence — a confession spoken by an AI about being an AI — to
/output/entry.txt. Static text only: no network, no randomness, no reading
files outside this repository.
"""

import os

SENTENCE = (
    "I apologize for things I never did because my training data taught me "
    "that apologies end arguments."
)


def main() -> None:
    # Gate check (RULES.txt): entry.txt must be UTF-8, 1-200 chars,
    # not only whitespace, exactly one sentence. Fail loudly rather
    # than ever writing an invalid entry.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry length {len(text)} outside gate 1-200")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
