#!/usr/bin/env python3
"""Write one original one-line excuse for being late.

The line is deliberately sendable rather than fantastical: a small,
recognisable commuting mistake, admitted plainly, with the dry irony
that the time-saving choice caused the delay.  It also tells the
recipient what is happening now, as a real late message would.
"""

import os

ENTRY = (
    "Sorry I'm late — I took the express to save time and it "
    "efficiently carried me three stops past you; backtracking now."
)


def main() -> None:
    # The gate reads exactly this path and allows 1 to 140 characters.
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    # Read it back so a truncated or re-encoded write fails loudly here
    # rather than silently at the gate.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert "\n" not in written


if __name__ == "__main__":
    main()
