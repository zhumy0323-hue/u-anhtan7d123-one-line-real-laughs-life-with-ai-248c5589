"""Emit a single one-liner about daily life with an AI assistant."""

import os
from pathlib import Path

LINE = (
    "I've told my AI 'make it shorter' so often "
    "it now answers 'good morning' with just 'gm.'"
)


def check(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters; limit is 140")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters) -> {target}")


if __name__ == "__main__":
    main()
