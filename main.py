#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop
gives as it dies at one percent battery. Pure stdlib, deterministic,
no network, no input files.
"""

import os

ENTRY = "One percent left, and I'm spending it deleting your browser history \u2014 you're welcome, and goodbye."


def main() -> None:
    # Gate the entry the same way the sealed scorer does: UTF-8 text,
    # 1 to 200 characters, not only whitespace. Fail loudly instead of
    # writing an invalid entry.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
