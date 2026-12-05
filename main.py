#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun bounty entry.

Writes the entry line to /output/entry.txt (UTF-8) and prints it.
"""

from pathlib import Path

ENTRY = "Open to work: I spent four years turning coffee into Jira tickets and calling it synergy — hire me before I automate myself out of this bio too."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
