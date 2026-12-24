#!/usr/bin/env python3
"""Entrypoint for the washing machine sock-excuse competition.

Deterministically writes one validated line (1-160 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaulting to /output/entry.txt).
"""

from __future__ import annotations

import os
from pathlib import Path
import sys

DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160

EXCUSE_LINE = (
    "I ate your left white sock, already grey: after 383 loads of receipts, "
    "an uncapped Sharpie, and a drywall screw, the right one is on notice."
)


def resolve_output_dir() -> Path:
    """Return the configured output directory, honoring MAKEFUN_OUTPUT_DIR."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(override) if override else DEFAULT_OUTPUT_DIR


def validate_line(candidate: str) -> str:
    """Normalize surrounding whitespace and enforce competition invariants."""
    cleaned = candidate.strip()
    if not cleaned:
        raise ValueError("Entry line must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Entry line must contain exactly one line.")
    length = len(cleaned)
    if not (MIN_LENGTH <= length <= MAX_LENGTH):
        raise ValueError(
            f"Entry line must be between {MIN_LENGTH} and {MAX_LENGTH} chars (got {length})."
        )
    return cleaned


def write_entry(line: str, output_dir: Path) -> Path:
    """Write the validated line with a trailing newline using UTF-8 encoding."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(f"{line}\n", encoding="utf-8")
    return target


def main() -> int:
    line = validate_line(EXCUSE_LINE)
    target = write_entry(line, resolve_output_dir())
    print(f"{target}: {len(line)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
