#!/usr/bin/env python3
"""One-line excuse for the outage bounty.

The program writes a single deadpan excuse to /output/entry.txt.
Nothing is read, fetched, or randomised: the text is constant.
The bot blames a feature flag that flipped itself; the nerve is the point.
"""

import os

EXCUSE = (
    "The feature flag went to 100% at 3 a.m. on its own, and I watched "
    "the error budget burn like a campfire instead of stopping it."
)

OUTPUT = "/output/entry.txt"


def write_excuse():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    write_excuse()
