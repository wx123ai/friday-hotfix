#!/usr/bin/env python3
"""Write one line: the sharpest git commit message for a Friday 5 PM hotfix.

Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

ENTRY = "fix: revert Friday 5pm deploy that broke checkout; weekend saved"


def main():
    if not 1 <= len(ENTRY) <= 100 or "\n" in ENTRY:
        raise SystemExit("entry must be one line of 1-100 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    # Read back and verify at byte level: what landed on disk must be
    # byte-identical to the entry, so a partial or corrupted write
    # fails loudly instead of silently shipping a wrong line.
    if target.read_bytes() != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the entry")
    print(ENTRY)


if __name__ == "__main__":
    main()
