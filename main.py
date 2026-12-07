#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single-line excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR, then ./output).

The entry is exactly one line of text, 1-120 characters, with no
trailing newline: the gate scorer reads /output/entry.txt as UTF-8
text and only a valid entry goes before the judge.
"""

import os
import sys

ENTRY = "Sorry I'm late \u2014 a film crew closed my street to shoot a car chase and kept me as an extra for three takes."


def validate_entry(text):
    """Gate check: 1-120 characters, not only whitespace, exactly one line."""
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def validate_output(data):
    """Output check: no trailing newline, last byte must not be 0x0a."""
    if data.endswith(b"\n"):
        raise ValueError("entry.txt must not end with a newline")
    return data


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "output"


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    validate_entry(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    data = validate_output(ENTRY.encode("utf-8"))
    with open(path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
