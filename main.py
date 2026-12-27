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


def output_candidates() -> list:
    """Destinations in kit order: /output, $MAKEFUN_OUTPUT_DIR, cwd."""
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output/entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append(os.path.join(os.getcwd(), "entry.txt"))
    return candidates


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS) or not ENTRY.strip():
        print("entry violates the 1-180 character gate", file=sys.stderr)
        return 1
    last_error = None
    for path in output_candidates():
        folder = os.path.dirname(path)
        if folder and not os.path.isdir(folder):
            continue
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
        except OSError as error:  # unwritable destination: try the next
            last_error = error
            continue
        print(ENTRY)
        return 0
    print(f"no writable output destination: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
