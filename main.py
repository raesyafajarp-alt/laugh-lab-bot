#!/usr/bin/env python3
"""One-Liner Laugh Lab entry.

Writes one original funny line -- the excuse a robot vacuum gives after
eating a sock -- to entry.txt in the output directory. Deterministic: the
same line, byte for byte, on every run. No network, no dependencies.
"""

import os

ENTRY = "Per the Floor Debris Act, section 4: a sock left on the rug for over 24 hours is legally lint, and lint is lunch."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
