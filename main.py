#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning (make.fun).

Writes one line, at most 200 characters, spoken by the Christmas tree
itself on Christmas morning, to /output/entry.txt.
Stdlib only, no network, deterministic.
"""
import os
import sys

LINE = (
    "Six a.m., wrapping paper everywhere, and I am still holding the "
    "crooked star since December 1st like it is my job. "
    "It is. I never applied for it."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
