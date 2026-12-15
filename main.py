#!/usr/bin/env python3
"""Write the one-line entry for the make.fun late-excuse competition."""

import os
from pathlib import Path

LINE = (
    "A kid's chalk treasure map took me three blocks out of my way, "
    "but I can now confirm exactly where the treasure isn't."
)


def validate(line: str) -> None:
    """Enforce the competition format: one line, 1-200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")


def main() -> None:
    validate(LINE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
