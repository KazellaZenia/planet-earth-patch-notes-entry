#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes -- program/v1 entry.

Writes one patch-note line to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is a fixed string, so every run produces the same bytes:
a dry changelog entry about a small, true annoyance of daily life,
recast as a software change. No network, no randomness, no clock,
no environment value is read as anything but the output directory.
The line is written with no trailing newline, so the gate counts
exactly the line itself: 68 characters, one line, inside 1-180.
"""

import os
import sys

LINE = "Known issue: teaspoons migrate to the office drawer. No fix planned."


def output_path() -> str:
    """Resolve the output directory the grader mounts at /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != LINE:
        return 1
    if not 1 <= len(back) <= 180:
        return 1
    if back != back.strip() or "\n" in back:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
