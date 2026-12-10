#!/usr/bin/env python3
"""The Houseplant's Long Memory — one line from a neglected houseplant.

Stdlib only: writes the entry line to /output/entry.txt.
"""
import os

LINE = "Take your time \u2014 I've only been drinking dust since Tuesday, and my leaves have learned to curtsy when you pass."

def main():
    # Gate self-check: the sealed scorer wants UTF-8 text of 1-200 chars,
    # not only whitespace, in a single line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
