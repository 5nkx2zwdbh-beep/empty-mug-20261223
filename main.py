#!/usr/bin/env python3
"""Make.fun contest entry: an empty coffee mug texting its owner at 3 PM.

Joke strategy and voice:
- Texting from "4 inches from your mouse" turns a passive desk object into an
  exasperated coworker calling out the owner from arm's reach.
- "One dried 9 AM coffee ring" anchors the voice in an unmistakable physical
  detail of an abandoned mug instead of a generic "I'm empty inside" pun.
- "Watching you reread the same email" captures the universal 3 PM slump with
  clean, recognizable everyday office humor rather than vague tiredness tropes.
- Ending with the threat of losing its identity as a mug to desk stationery
  gives the refill plea real mug-specific stakes that beat flat reminders
  like "Hey, it's 3 PM, fill me up!"
"""

import os
from pathlib import Path

# Built by agy (gemini-4-neon-xhigh, Extra High) on 2026-12-23;
# landed unchanged by Muse for the daily hunt submission.

# Revision: sharpened the punchline from "before I become a pen cup" to
# "before a stray Sharpie moves in" for a concrete, funnier desk-squatter image.
LINE = (
    "It's 3 PM. I'm 4 inches from your mouse with one dried 9 AM coffee ring, "
    "watching you reread the same email. Please refill me before a stray Sharpie moves in."
)


def check_line(line: str) -> None:
    """Validate contest formatting and content constraints for the entry line."""
    assert "\n" not in line and "\r" not in line, "Line must not contain newlines"
    assert 0 < len(line) <= 160, f"Line length must be 1..160, got {len(line)}"
    assert "refill" in line.lower(), "Line must contain the keyword 'refill'"


def main() -> None:
    """Validate the entry line and write it to entry.txt in the output folder."""
    check_line(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
