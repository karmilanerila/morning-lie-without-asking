#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The lie you tell yourself every morning: write the exact one sentence to /output/entry.txt."""
import os

ENTRY = "'Saving money, no cafe coffee today,' I tell myself at 7:52 for the fourth morning running, as the barista writes my name and 'oat, extra shot' on the cup without asking."


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()
