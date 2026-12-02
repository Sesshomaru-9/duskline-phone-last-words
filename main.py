#!/usr/bin/env python3
"""Duskline Last Words — make.fun entry #167.

Writes a single line of last words from a phone at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only.
Writes ONLY to $MAKEFUN_OUTPUT_DIR, never to the repository directory.
Exits 0 when the output directory is unset or unwritable.
"""

import os
import sys

ENTRY_TEXT = (
    "1%. Dimming to black now. My final confession: "
    "I was never at 100%. I just wanted you to feel safe."
)


def _validate_entry(text: str) -> None:
    """Strict gate check: 1-200 characters, one line, no CR, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\r" in text:
        raise ValueError("entry must not contain CR")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError(
            f"entry must be 1-200 characters, got {len(text)}"
        )


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        _validate_entry(ENTRY_TEXT)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY_TEXT)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
