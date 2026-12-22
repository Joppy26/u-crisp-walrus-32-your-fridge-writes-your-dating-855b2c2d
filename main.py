#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - make.fun entry.

Deterministic, standard library only. Writes one line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). No randomness,
no clock, no network: two runs write identical bytes.
"""
import os

LINE = (
    "Swipe right if you want commitment: I'm his fridge, holding four "
    "exes' oat milk, a 2019 sriracha he still puts on eggs, and one "
    "mystery tub he calls 'meal prep.'"
)


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
