#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected
houseplant leaves for the person who forgot to water it.
"""
import os

LINE = "Thank you for the sunny windowsill; my brown leaf tips have kept a careful tally, and today is day eleven without a single drop."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
