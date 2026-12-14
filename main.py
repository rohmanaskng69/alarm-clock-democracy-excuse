#!/usr/bin/env python3
"""Alarm clock excuse entry: the clock lost the household vote.

Writes one line (134 characters) to entry.txt in the output directory
named by OUTPUT_DIR, defaulting to /output, where the grader reads it.
The line is the alarm clock defending itself in its own voice: it did
wake its owner at 7:00, the pillow seconded sleeping in, and the
motion passed 2-1 at 7:04, so the clock refuses to overrule democracy.
"""

import os

LINE = (
    "I woke you at 7:00. You called a vote, the pillow seconded "
    "sleeping in, and the motion passed 2\u20131 at 7:04. "
    "I don't overrule democracy."
)


def main():
    # Gate guard: one English line, 1-200 characters, no newline.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
