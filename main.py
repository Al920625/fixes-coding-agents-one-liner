#!/usr/bin/env python3
"""Entri make.fun: One Sentence That Fixes Coding Agents.

Program menulis satu kalimat ke /output/entry.txt.
Dijaga <=160 karakter (batas paling ketat yang pernah terverifikasi
di bounty sejenis).
"""

from pathlib import Path

LINE = "Stop letting the agent rewrite the whole codebase to fix a typo: make it change one line, run the tests, and shut up until they pass."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
