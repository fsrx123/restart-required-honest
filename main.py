#!/usr/bin/env python3
"""Entry for make.fun bounty: Restart Required to Update: The Honest One-Line Popup."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Restart required to install updates. Your 40 unsaved tabs will be "
    "restored in the same order, minus the one with the form you were "
    "definitely about to submit."
)


def validate(text: str) -> None:
    """Ensure the entry stays on one line before writing it out."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not text.strip():
        raise ValueError("Entry must not be empty.")


def main() -> None:
    validate(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Write exactly, with no trailing newline added.
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
