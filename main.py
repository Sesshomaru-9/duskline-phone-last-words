#!/usr/bin/env python3
"""Duskline Last Words — make.fun entry #167.

Writes a single line of last words from a phone at 1% battery to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, a single line. The joke is the
phone's own dying confession: the battery percentage was a comforting
lie all along. The program writes ONLY to $MAKEFUN_OUTPUT_DIR, never
to the repository directory, and exits 0 when the output directory is
unset or unwritable.

Revision note: restructured so the entry is validated up front, before
any filesystem work, and the write path is a single helper.
"""

import os
import sys

ENTRY_TEXT = (
    "1%. Dimming to black now. My final confession: "
    "I was never at 100%. I just wanted you to feel safe."
)

MIN_CHARS = 1
MAX_CHARS = 200


def _validate_entry(text: str) -> str:
    """Strict gate check; returns the text unchanged when it passes."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    return text


def _write_entry(out_dir: str, text: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main() -> int:
    try:
        text = _validate_entry(ENTRY_TEXT)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        _write_entry(out_dir, text)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
