#!/usr/bin/env python3
# Cat excuse entry: emit the cat's one-line excuse for the harness.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "Your vase wasn't knocked over, it was evicted: it kept blocking "
    "my sunbeam and refused to pay rent in treats."
)
MAX_CHARS = 280


def emit() -> None:
    if len(LINE) > MAX_CHARS or "\n" in LINE or not LINE.strip():
        raise SystemExit(f"bad line: {len(LINE)} chars")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
