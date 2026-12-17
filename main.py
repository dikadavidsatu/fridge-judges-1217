#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group-chat message to entry.txt."""

import os
from pathlib import Path

# The sentence is built from three beats so the joke's structure stays
# explicit and each beat can be tightened without touching the others:
#
# 1. REPORT — the premise up front. "Fridge report" plus the time and the
#    opening count tells the reader instantly who is speaking, when, and
#    why it is annoyed, so no setup words are wasted later.
REPORT = "Fridge report: 2 AM, fourth opening — "
#
# 2. SETUP — three concrete, escalating details (standing in the door
#    light, taking a single grape, nodding at the yogurt like a coworker).
#    Specifics are funnier than "someone opened me again", and listing
#    them as separate items makes the rhythm easy to check: each one is
#    shorter than a clause and the last, "and left", closes the scene.
SETUP_DETAILS = (
    "they stood in my light",
    "took one grape",
    "nodded at the yogurt like a coworker",
    "and left",
)
#
# 3. PUNCHLINE — deliberately last. "Nocturnal raccoon" reframes the
#    whole report: the fridge stops describing a family member and files
#    them as wildlife to be collected. Putting it at the very end means
#    the sentence ends on the laugh, with no trailing explanation to
#    dilute it, and the polite "please collect" keeps the deadpan
#    group-chat tone.
PUNCHLINE = "please collect your nocturnal raccoon."

ENTRY = REPORT + ", ".join(SETUP_DETAILS) + "; " + PUNCHLINE

MAX_CHARS = 180


def validate(entry: str) -> None:
    """Fail loudly if a future edit breaks the competition constraints.

    The cap and the single-line rule are the hard limits; the beat checks
    guard the joke itself, so an edit cannot quietly move the punchline
    away from the end or drop the report framing.
    """
    if not entry:
        raise ValueError("entry is empty")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not entry.startswith(REPORT):
        raise ValueError("entry must open with the fridge report beat")
    if not entry.endswith(PUNCHLINE):
        raise ValueError("entry must end on the punchline beat")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one sentence.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
