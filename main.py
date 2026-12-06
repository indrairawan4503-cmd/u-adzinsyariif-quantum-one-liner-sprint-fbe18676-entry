#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Writes exactly one funny line, spoken by a quantum computer working a
customer-support desk, to /output/entry.txt.
Deterministic: no network, no randomness, no wall-clock. Exit 0.
"""
import os

LINE = (
    "Hi, this is quantum tech support. I've already tried turning it off "
    "and on again in every universe \u2014 it worked in 47% of them, so your "
    "ticket is resolved and also still open. Please reboot your router in "
    "the other 53% and call back if you're still there. If you aren't, "
    "don't."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Optional convenience copy to the repo root; must never crash the run
    # (the grader mounts the repo read-only).
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
