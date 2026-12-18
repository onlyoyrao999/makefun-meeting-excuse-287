#!/usr/bin/env python3
"""Write a one-sentence excuse for missing a meeting."""

import os
from pathlib import Path

LINE = (
    "Sorry, I held the meeting in my head, we solved everything, "
    "and adjourned before reality sent the invite."
)


def check(line: str) -> str:
    """Gate mirror: one sentence, 1-150 chars, at most 20 words."""
    line = line.strip()
    if (
        not line
        or "\n" in line
        or len(line) > 150
        or len(line.split()) > 20
        or not line.endswith(".")
        or line.count(".") != 1
    ):
        raise ValueError(f"invalid one-liner ({len(line)} chars)")
    return line


def main() -> None:
    line = check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
