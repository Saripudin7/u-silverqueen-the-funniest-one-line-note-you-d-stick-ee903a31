# SPDX-License-Identifier: MIT
"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, handsome. Your toothbrush misses you, your hair's plotting "
    "something, and I already stole the good towel. Love you."
)


def main() -> None:
    # Guard: the gate accepts 1-140 characters of UTF-8, not only whitespace,
    # and the brief asks for a single line readable at a glance.
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert NOTE.strip() == NOTE and "\n" not in NOTE
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
