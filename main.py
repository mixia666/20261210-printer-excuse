#!/usr/bin/env python3
"""The Printer Excuse Open: one line, one laugh.

The program writes a single excuse for a printer that quits exactly
when the deadline lands, to /output/entry.txt. The joke turns on a
surprise reframe - the machine is not broken, it has unionised - and
the punchline names the worst possible moment: a boarding pass two
minutes before midnight. Gate: 1-160 characters, one line, no trailing
whitespace beyond the line itself.
"""

import os

# Setup: the denial that it is broken. Punchline: the strike's demand,
# aimed at the exact moment you need the printer most.
_SETUP = "The printer isn't broken \u2014 it's on strike, and its only demand"
_PUNCHLINE = "is that I stop printing boarding passes at 11:58 p.m."
EXCUSE = f"{_SETUP} {_PUNCHLINE}"


def main() -> None:
    text = EXCUSE.strip()
    # Gate checks, mirrored locally: 1-160 chars, single line.
    assert 1 <= len(text) <= 160, f"excuse is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "excuse must be a single line"
    assert text.strip(), "excuse must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
