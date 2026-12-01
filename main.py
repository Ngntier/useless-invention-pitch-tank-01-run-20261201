"""Useless Invention Pitch Tank entry.

Writes one pitch line (<=200 chars) selling a completely useless
everyday invention to MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os


LINE = (
    "Meet the CrumbKeeper: a toaster that collects every crumb and "
    "returns it to your bread, slice by slice. Zero waste, zero toast "
    "\u2014 we're raising $500k to crumb the future."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
