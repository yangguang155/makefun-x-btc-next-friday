# -*- coding: utf-8 -*-
"""make.fun entry: Bitcoin Next Friday: One Number, One Reason.

Writes one exact line -- a single Bitcoin USD number for Friday
2026-12-18 plus one concrete reason -- to /output/entry.txt with no
trailing newline, and prints it. The line is asserted to be a single
line of at most 180 characters before writing.
"""

import os

ENTRY = (
    "Bitcoin closes Friday Dec 18 at $44,280: failing to reclaim $48,000 "
    "after a 25.9% monthly slide is distribution, not a dip; thin spot "
    "bids leave crowded longs liquidating into it."
)
MAX_CHARS = 180


def main() -> None:
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
