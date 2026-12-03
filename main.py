#!/usr/bin/env python3
"""Late Line, Big Laugh - make.fun one-liner entry.

Writes the funniest excuse for being late to work to /output/entry.txt.

The excuse: the snooze retried with exponential backoff —
9, then 18, then 36, then 72 minutes, each retry doubling the last,
so the alarm kept rescheduling itself further and further away.
"""

import os

LINE = "Sorry I'm late, my snooze retried with exponential backoff: 9, 18, 36, 72 minutes."


def main():
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line must be 1-140 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
