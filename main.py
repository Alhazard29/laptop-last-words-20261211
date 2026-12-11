#!/usr/bin/env python3
"""Laptop's last words: writes one 97-character line to /output/entry.txt.

Deterministic, no network. Only creates/writes inside /output; never
chmods or chowns the output directory itself (the grader runs as a
different user and owns no part of /output).
"""

import os

LINE = (
    "My final act: I emailed your ex from your account. "
    "She replied in 12 seconds. She misses you too."
)

# The gate allows 1-120 characters; refuse to emit anything that would
# fail it instead of silently writing an over-long line.
MAX_CHARS = 120


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, gate allows 1-120")
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    tmp = os.path.join("/output", ".entry.txt.tmp")
    with open(tmp, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # File only: the temp file is ours, so chmod it before the rename;
    # the /output directory itself is never chmodded or chowned.
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
