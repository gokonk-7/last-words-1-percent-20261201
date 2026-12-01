#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words as its battery hits 1% to /output/entry.txt.
"""

import os

SETUP = "I die as I lived: at 1%, judging you"
PUNCHLINE = "for burning my full morning charge on 40 minutes of reels."


def build_entry() -> str:
    return f"{SETUP} {PUNCHLINE}"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
