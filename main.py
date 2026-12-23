#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes exactly one line of text (1-160 characters) to /output/entry.txt.
Deterministic, no network, no randomness: every run writes the same line.
"""
import os

ENTRY = (
    "I kept your grey left sock, the one with the hole in the toe: after "
    "214 loads of coins, tissues and one AA battery, I was owed a tip."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert text and not text.isspace(), "entry must not be blank"
    assert 1 <= len(text) <= 160, f"entry must be 1-160 characters, got {len(text)}"
    assert "\n" not in text, "entry must be exactly one line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
