#!/usr/bin/env python3
"""Two Drops Left — write the passive-aggressive coffee-machine note.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only; no network. The line is
validated before writing so a future edit that breaks the limit
fails loudly instead of producing an ineligible entry.
"""
import os
import sys
from pathlib import Path

LINE = (
    "A heartfelt thanks to whoever left exactly two drops — bold of you "
    "to assume the machine refills itself out of respect for your schedule."
)
MAX_CHARS = 180


def validate(text):
    """Return ``text`` if it satisfies every entry rule, else raise.

    Rules: a non-empty string, no leading/trailing whitespace, a
    single line, and at most ``MAX_CHARS`` characters. Each failure
    names the specific problem (including the actual length).
    """
    if not isinstance(text, str):
        raise ValueError(f"entry must be a string, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARS}"
        )
    return text


def output_path():
    """Return the entry.txt path under $MAKEFUN_OUTPUT_DIR (or /output)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(text=LINE):
    """Validate ``text``, write it plus a trailing newline, return the path."""
    validate(text)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    return destination


def main():
    """Write the entry line; return 0 on success, 1 if it is invalid."""
    try:
        destination = write_entry(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {destination} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
