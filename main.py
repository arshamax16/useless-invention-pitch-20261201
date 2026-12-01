#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — one-line pitch entry.

Writes a single pitch line (<=200 chars) to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    # Winner of 24 fresh candidates, scored + duelled in work/DUELS.md:
    # named object, plain job done worse than nothing, deadpan payoff
    # on the last two words, spoken to the investors.
    "Investors, I'm seeking $50,000 for 10% of the Self-Locking Fridge: "
    "it locks itself every time you open it, protecting your leftovers "
    "from the only person who eats them \u2014 you."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise SystemExit("entry must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    # Round-trip check: what the grader reads must be exactly the pitch.
    with open(path, "r", encoding="utf-8") as fh:
        if fh.read() != text:
            raise SystemExit("entry.txt round-trip mismatch")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
