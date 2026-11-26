#!/usr/bin/env python3
"""One Word for the Boss — writes the single word for the boss.

The word is the whole entry: one word, 1-30 UTF-8 characters, written to
/output/entry.txt. The word was chosen after scoring 8 candidates on the
judge's three criteria (funny / true / fresh) and head-to-head tests against
the crowded words (micromanager, ghost, meetings) — see CANDIDATES.md.
"""

from pathlib import Path

WORD = "Slacktator"  # Slack + dictator: the boss who rules through Slack,
# demanding instant replies. Top-1: funny 5, true 5, fresh 5 (see
# CANDIDATES.md). 10 characters, no hyphen, no space, capital first only.
# Kept as a module constant so the entry text has exactly one source of truth.
# Gate: 1-30 chars, one word — 10 chars here, well inside the limit.


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
