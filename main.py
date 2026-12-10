#!/usr/bin/env python3
"""The Printer Excuse Open.

Writes the funniest printer excuse — one line, under 160 characters —
to /output/entry.txt.
"""
import os

EXCUSE = (
    "The printer isn't broken \u2014 it's on strike after twenty years of "
    "printing everyone else's urgent documents at 4:59 p.m. on a Friday."
)

assert len(EXCUSE) <= 160  # verified: 131 characters


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"Wrote /output/entry.txt ({len(EXCUSE)} chars)")


if __name__ == "__main__":
    main()
