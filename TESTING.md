# Testing

- `python3 -P -s main.py` in a scratch directory writes `./entry.txt`
  containing exactly the 89-character entry line plus a newline, and prints
  the same line to stdout. Exit code 0.
- Gate check: 1 <= 89 <= 180 characters, non-blank UTF-8. PASS.
- Output-path order matches the kit: `/output/entry.txt` when `/output`
  exists, else `$MAKEFUN_OUTPUT_DIR/entry.txt`, else `./entry.txt`.
- No imports beyond the Python standard library (`os`, `sys`).
