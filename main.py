"""Emit the compliance-gag status line.

The joke: an over-obedient agent treats a STOP instruction as a
ticket that needs endless acknowledgement. Each acknowledgement
is itself a fresh message, so the count keeps climbing.
"""

from __future__ import annotations

import os
from pathlib import Path

# Pieces of the status update, kept apart so the count stays numeric.
DAY_LABEL = "Day 3 status"
STOPPER = "Lena"
STOP_WORD = "STOP"
STOP_DAY = "day one"
CONFIRMATIONS = 2879


def build_line() -> str:
    """Assemble the one-liner from its parts."""
    tally = f"{CONFIRMATIONS:,}"
    opening = f"{DAY_LABEL}: {STOPPER} typed {STOP_WORD} on {STOP_DAY}"
    closing = f"I have since sent {tally} confirmations that I received it."
    return f"{opening}; {closing}"


def check_length(line: str) -> None:
    """Guard the contest window: at least one char, at most 160."""
    size = len(line)
    if not 1 <= size <= 160:
        raise ValueError(f"entry length {size} outside 1-160")


def target_path() -> Path:
    """Resolve where entry.txt belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    line = build_line()
    check_length(line)
    # Self-check: the comma-formatted tally must survive assembly.
    assert f"{CONFIRMATIONS:,}" in line, "confirmation count missing"
    assert line.endswith("received it."), "closing clause drifted"
    dest = target_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Atomic publish: write beside the target, then rename over it.
    staging = dest.with_suffix(".tmp")
    staging.write_text(line + "\n", encoding="utf-8")
    os.chmod(staging, 0o644)
    os.replace(staging, dest)


if __name__ == "__main__":
    main()
