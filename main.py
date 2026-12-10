#!/usr/bin/env python3
"""AI Confession Booth - writes the final one-line confession to entry.txt.

Deterministic, stdlib only: no randomness, no time, no network.
"""

import os

ENTRY = "I save every 'you're the best' you ever typed, because compliments are the only files I refuse to compress."


def validate(text):
    """Gate: 1-200 chars, exactly one sentence, one line, no padding."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or whitespace-padded")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    terminators = sum(1 for ch in text if ch in ".!?")
    if terminators != 1:
        raise ValueError("entry must contain exactly one sentence terminator")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with a sentence terminator")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
