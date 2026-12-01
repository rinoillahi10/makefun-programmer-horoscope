#!/usr/bin/env python3
"""Write the one-line programmer horoscope to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = "Mercury retrograde means the reviewer who held your pull request hostage all week will approve it the second your out-of-office goes on."


def main():
    here = Path(__file__).resolve().parent
    text_file = here / "entry.txt"
    text = text_file.read_text(encoding="utf-8").strip() if text_file.exists() else ENTRY
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
