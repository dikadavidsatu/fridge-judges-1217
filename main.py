#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group-chat message to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Fridge report: 2 AM, fourth opening — they stood in my light, "
    "took one grape, nodded at the yogurt like a coworker, and left; "
    "please collect your nocturnal raccoon."
)

MAX_CHARS = 180


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one sentence.
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
