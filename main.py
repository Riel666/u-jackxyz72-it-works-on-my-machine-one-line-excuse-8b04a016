#!/usr/bin/env python3
"""Write one entry for "It Works on My Machine: One Line Excuse" to /output/entry.txt.

The entry is "None of My Lies": plain UTF-8 text under the 200-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "I tested against a cached Tuesday, a .env from March, and a database named 'final_FINAL'; at 9:04 the CEO clicked Pay on production, which had none of my lies."


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
