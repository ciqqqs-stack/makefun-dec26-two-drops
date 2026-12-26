#!/usr/bin/env python3
"""Two Drops Left — write the passive-aggressive coffee-machine note.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Standard library only.
"""
import os
import sys
from pathlib import Path

LINE = (
    "A heartfelt thanks to whoever left exactly two drops — bold of you "
    "to assume the machine refills itself out of respect for your schedule."
)
MAX_CHARS = 180


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE:
        print(f"error: line must be 1-{MAX_CHARS} chars on one line",
              file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {destination} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
