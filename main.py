#!/usr/bin/env python3
"""Write the funniest one-line gym excuse to /output/entry.txt.

The excuse is a single line, 1-200 characters, with no trailing newline.
The program creates /output if needed and writes the file world-readable
(mode 0644) so the grader can collect it as another user. It never touches
the permissions of the /output directory itself.
"""

import os

EXCUSE = (
    "My smartwatch gave me a trophy for 10,000 steps walking to the "
    "fridge, so leg day is done."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
