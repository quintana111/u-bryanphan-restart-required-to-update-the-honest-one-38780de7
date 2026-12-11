#!/usr/bin/env python3
"""Writes exactly one brutally honest restart-required popup line to entry.txt.

Output path resolution, in order:
  1. env MAKEFUN_OUTPUT_DIR (joined with "entry.txt")
  2. env OUTPUT_PATH (verbatim)
  3. argv[2] if given as a directory (joined with "entry.txt")
  4. argv[1] if it looks like a file path ending in .txt
  5. "/output/entry.txt"
"""

import os
import sys

# Gate: exactly one line, 1-199 chars, no trailing newline in the file.
ENTRY = (
    "Restart required to install updates. "
    "Your 40 unsaved tabs will not be coming back. "
    "Neither will the 9 a.m. presentation. Click OK to grieve."
)


def resolve_output_path(argv):
    if os.environ.get("MAKEFUN_OUTPUT_DIR"):
        return os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    if os.environ.get("OUTPUT_PATH"):
        return os.environ["OUTPUT_PATH"]
    if len(argv) > 2 and os.path.isdir(argv[2]):
        return os.path.join(argv[2], "entry.txt")
    if len(argv) > 1 and argv[1].endswith(".txt"):
        return argv[1]
    return "/output/entry.txt"


def main():
    path = resolve_output_path(sys.argv)
    if os.path.isdir(path):
        raise IsADirectoryError(f"output path is a directory: {path}")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not 1 <= len(ENTRY) <= 199 or "\n" in ENTRY:
        raise ValueError("ENTRY must be a single line of 1-199 characters")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
