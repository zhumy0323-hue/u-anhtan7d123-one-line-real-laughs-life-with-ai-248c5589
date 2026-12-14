"""Emit a single one-liner about daily life with an AI assistant."""

import os
from pathlib import Path

MAX_LENGTH = 140

LINE = (
    "I've told my AI 'make it shorter' so often "
    "it now answers 'good morning' with just 'gm.'"
)


def check(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    if not text.isprintable():
        raise ValueError("entry must contain printable characters only")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_LENGTH}"
        )


def write_entry(text: str) -> Path:
    """Write the validated line to entry.txt and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> None:
    check(LINE)
    target = write_entry(LINE)
    print(LINE)
    print(f"({len(LINE)} characters) -> {target}")


if __name__ == "__main__":
    main()
