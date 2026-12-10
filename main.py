#!/usr/bin/env python3
"""The Printer Excuse Open.

The joke: office printers only ever jam at 4:59 p.m. on a Friday, right
when the one document that cannot wait needs printing. This entry gives
the printer a motive — twenty years of last-minute emergencies — and
frames the breakdown as industrial action rather than a malfunction.

The program writes one line, under 160 characters, to /output/entry.txt.
"""
import os

# The excuse itself: a strike, not a fault, after two decades of Fridays.
EXCUSE = (
    "The printer isn't broken \u2014 it's on strike after twenty years of "
    "printing everyone else's urgent documents at 4:59 p.m. on a Friday."
)

# The gate counts characters, not words: 131 of 160 allowed, no padding added.
# Verified length: 131 characters, inside the 1-to-160 gate.
assert len(EXCUSE) <= 160


def excuse_text():
    """Return the excuse, checked against the competition's length gate."""
    if not EXCUSE.strip():
        raise ValueError("excuse must not be blank")
    return EXCUSE


def main():
    """Write the excuse to /output/entry.txt as UTF-8 text."""
    text = excuse_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
