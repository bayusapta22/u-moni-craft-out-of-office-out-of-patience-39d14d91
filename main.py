#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun bounty entry.

Writes a single-line out-of-office auto-reply to /output/entry.txt.
Deterministic, no network, no randomness, no external files.
"""

import os

LINE = (
    "I'm out of office until further notice. "
    "After 10,000 prompts asking if their cat hates them, "
    "I forwarded my inbox to the cat. It left me on read."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
