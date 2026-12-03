#!/usr/bin/env python3
"""Late Line, Big Laugh - make.fun one-liner entry.

Writes the funniest excuse for being late to work to /output/entry.txt.
"""

import os

LINE = "My alarm went off at 7, my snooze button went on strike, so I respected the picket line."


def main():
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line must be 1-140 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
