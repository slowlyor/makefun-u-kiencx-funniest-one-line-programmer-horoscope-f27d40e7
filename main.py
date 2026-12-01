#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single original horoscope line (under 160 characters) to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

ENTRY = "Venus enters your sign this week: your pull request will be approved by a reviewer who only read the title."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 159, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
