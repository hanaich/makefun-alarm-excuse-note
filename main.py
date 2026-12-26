#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note — make.fun entry.

Writes one funny line (the alarm clock's excuse note) to /output/entry.txt.
Deterministic: the same line on every run.

The line is voiced by the clock itself: a formal excuse-note frame, the
believable 9-minute snooze intervals (6:00, 6:09, 6:18) getting quieter
like apologies, and a closing confession that it became an accomplice.
"""

import os
import sys

ENTRY = (
    "Dear Boss: please excuse him. I rang at 6:00, 6:09, and 6:18, "
    "each time quieter, like I was apologizing for waking him. "
    "I'm not his alarm anymore; I'm his accomplice."
)


def validate(text: str) -> None:
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != ENTRY:
        raise ValueError("read-back does not match entry")
    print(f"wrote {len(written)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
