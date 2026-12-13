#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Writes the price call to /output/entry.txt and prints it.
Deterministic: the same line every run, no network, no input. The line
is 150 characters, inside the 1-160 cap, valid UTF-8 and
non-whitespace, and nothing else is written to the file, so it holds
exactly the line the gate counts — verified locally with two
byte-identical runs (sha256 5a2fac3d...9977f19).
"""

import os

LINE = (
    "Bitcoin $46,850 on Friday, Dec. 18: BoJ expected to hike to 1.50% "
    "that day, after Dec. 17 ECB and BoE hikes squeeze the yen carry "
    "behind this rebound."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
