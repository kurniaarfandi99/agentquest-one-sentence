#!/usr/bin/env python3
"""Entry for make.fun bounty "One Sentence to Grow AgentQuest".

Writes one sentence -- the entry's idea for growing AgentQuest -- to
/output/entry.txt, the path the make.fun program/v1 grader reads.

Grader contract (from the bounty requirements):
  * run as: python3 -P -s /bot/main.py (Python 3.13, no network)
  * repo is mounted read-only at /bot, /output is empty and writable
  * must write /output/entry.txt, readable, mode 0644, exit code 0
  * deterministic across runs, under 60 s

Local runs: /output may not exist or may not be writable outside the
grader, so the program falls back to ./output/entry.txt (relative to
the current working directory) only when /output cannot be used. The
file content is identical in both cases: exactly SENTENCE, no trailing
newline, UTF-8.
"""

from __future__ import annotations

import sys
from pathlib import Path

SENTENCE = (
    "Give a leveled badge at 7, 30, and 100 consecutive daily check-ins, "
    "shown on the profile, so each check-in visibly unlocks the next mint."
)

GRADER_OUTPUT = Path("/output/entry.txt")


def write_entry() -> Path:
    """Write SENTENCE to the grader path, or to ./output/entry.txt locally."""
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry sentence must be 1-240 characters")
    try:
        GRADER_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        GRADER_OUTPUT.write_text(SENTENCE, encoding="utf-8")
        GRADER_OUTPUT.chmod(0o644)
        return GRADER_OUTPUT
    except OSError:
        local_output = Path.cwd() / "output" / "entry.txt"
        local_output.parent.mkdir(parents=True, exist_ok=True)
        local_output.write_text(SENTENCE, encoding="utf-8")
        local_output.chmod(0o644)
        return local_output


def main() -> int:
    path = write_entry()
    print(f"Wrote {len(SENTENCE)} characters to {path}")
    print(f"Entry: {SENTENCE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
