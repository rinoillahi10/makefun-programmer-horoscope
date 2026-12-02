#!/usr/bin/env python3
"""Write the one-line programmer horoscope to /output/entry.txt.

The horoscope (136 chars, inside the gate's 1-159 range) reads like a
star-sign forecast until the last words, then lands the joke: the reviewer
who held the pull request hostage all week approves it the second the
author's out-of-office goes on. The line lives in entry.txt next to this
file; this program just copies it to /output/entry.txt for the judge.
"""
import os
from pathlib import Path

ENTRY = "Mercury retrograde means the reviewer who held your pull request hostage all week will approve it the second your out-of-office goes on."


def load_entry() -> str:
    """Return the horoscope line: entry.txt beside this file, else ENTRY."""
    here = Path(__file__).resolve().parent
    text_file = here / "entry.txt"
    if text_file.exists():
        return text_file.read_text(encoding="utf-8").strip()
    return ENTRY


def main():
    text = load_entry()
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
