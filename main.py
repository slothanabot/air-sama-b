"""Apakah semua air sama? -- make.fun one-liner entry (account B: keen-panda-72).

The entry answers, in one Indonesian line, whether all water is the
same and why, written to entry.txt. The answer is "Tidak", and the
reason is built from the word "air" itself: tears are salty, rain is
fresh, and "air muka" -- one's face, one's dignity -- is the most
expensive of all. Three kinds of water, three different prices, one
word doing all the work. Sharp, witty, and clear on first read.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = "Tidak. Air mata asin, air hujan tawar — dan air mukamu yang paling mahal."
LIMIT = 140


def check(line: str) -> str:
    """Return the entry line after enforcing the sealed gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if any(ch in text for ch in "\r\n"):
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    return text


def write_entry(line: str) -> Path:
    """Write the line to entry.txt in the make.fun output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    line = check(ENTRY)
    target = write_entry(line)
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
