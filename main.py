#!/usr/bin/env python3
"""Write the finished one-liner to the expected output location."""

import os
from pathlib import Path

# The joke lives in one constant so the wording cannot drift between runs.
ENTRY = (
    "I kept the README to 'works on my machine' because step 38 of the "
    "setup guide was 'rename your home folder to mine' and step 39 was "
    "'congratulations, you are me now.'"
)
LIMIT = 280

def check_entry(text: str) -> None:
    assert 0 < len(text) <= LIMIT, "entry must fit the character limit"
    assert text.isascii(), "entry must stay within plain ASCII"
    assert "\n" not in text and "\r" not in text, "entry must be one line"

def destination() -> Path:
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"

def write_entry(target: Path) -> None:
    """Persist the validated line with a trailing newline and 0644 mode,
    so repeat runs leave exactly the same readable file behind."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="ascii")
    target.chmod(0o644)

def main() -> None:
    check_entry(ENTRY)
    write_entry(destination())

if __name__ == "__main__":
    main()
