#!/usr/bin/env python3
"""Write one line -- a cat's name and why it is called that -- to entry.txt.

Python 3.13, standard library only, no network. The output is fully
deterministic: the same single line on every run.
"""

import os

LINE = (
    "Miso, because on her first night home she climbed into a bowl of "
    "miso soup, fell asleep in it, and woke up with noodles draped over "
    "her whiskers."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 280 characters, not only
    # whitespace, on exactly one line. Refuse to write anything else.
    if not (1 <= len(LINE) <= 280) or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line fails the 1-280 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
