#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes a single one-line excuse to /output/entry.txt.

Deterministic by design: the entry is a fixed string baked into this
file, so every run produces byte-identical output. No randomness,
no network, no input, no environment secrets.
"""

import os

ENTRY = (
    "All 847 tests pass. The app still does nothing, "
    "but now I can prove it does nothing 847 peer-reviewed ways."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
