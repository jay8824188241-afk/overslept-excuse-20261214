#!/usr/bin/env python3
"""Emit one oversleeping excuse, checked against the 120-character gate."""

import sys
from pathlib import Path

# The whole entry: a dream so convincing it counted as a shift.
EXCUSE = (
    "My alarm woke the me in my dream; he got up, showered, "
    "and worked all day, so I slept through his sequel."
)
GATE_LIMIT = 120


def audit(text: str) -> None:
    """Refuse to ship anything the sealed gate would reject."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) > GATE_LIMIT:
        problems.append(f"entry is {len(text)} chars, over {GATE_LIMIT}")
    if problems:
        raise SystemExit("; ".join(problems))


def main(argv: list[str]) -> int:
    audit(EXCUSE)
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the byte count is part of the tie-break.
    destination.write_text(EXCUSE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
