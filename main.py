#!/usr/bin/env python3
"""Write the funniest one-line excuse for running late today."""

import os

LINE = (
    "Sorry I'm late: my Roomba unionized overnight and blockaded the "
    "hallway until I agreed to weekends off and a tiny hard hat."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
