#!/usr/bin/env python3
"""Two Drops Left: write the passive-aggressive coffee machine note.

Stdlib only. Writes one line (<=180 chars) to /output/entry.txt,
falling back to $MAKEFUN_OUTPUT_DIR/entry.txt, then ./entry.txt.
"""

import os
import sys

ENTRY = (
    "Thank you for the two drops: enough to prove the coffee "
    "machine works, even if you don't."
)

MAX_CHARS = 180


def output_path() -> str:
    """Pick the first writable destination, in kit order."""
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output/entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))
    for path in candidates:
        folder = os.path.dirname(path)
        if folder and os.path.isdir(folder) and os.access(folder, os.W_OK):
            return path
    return candidates[-1]


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print("entry violates the 1-180 character gate", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
