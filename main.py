#!/usr/bin/env python3
"""Write a one-line excuse for hitting snooze one more time."""

from pathlib import Path


LINE = (
    "One more snooze — my dream just promoted me to toast manager, "
    "and quitting before HR finished the paperwork felt rude."
)


def output_path() -> Path:
    output_dir = Path("/output")
    if output_dir.is_dir():
        return output_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
