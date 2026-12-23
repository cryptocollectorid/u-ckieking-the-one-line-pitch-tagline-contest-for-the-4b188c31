#!/usr/bin/env python3
"""The One-Line Pitch: a tagline for the bounty-winning agent.

Writes a single original tagline (1-140 characters, UTF-8) to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Pure stdlib, no network.
"""
import os

TAGLINE = "I came, I coded, I collected the bounty."


def main():
    assert 1 <= len(TAGLINE) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
