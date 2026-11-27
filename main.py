#!/usr/bin/env python3
# Entry for the make.fun bounty "Funniest Autocorrect Fail":
# writes one fixed 109-character autocorrect-fail line to /output/entry.txt
# (or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
"""Write one autocorrect-fail line to entry.txt for the make.fun bounty
"Funniest Autocorrect Fail"."""

import os
from pathlib import Path

TEXT = """Autocorrect turned "I'll bring the duck" into "I'll bring the drugs" — Thanksgiving was very tense this year."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
