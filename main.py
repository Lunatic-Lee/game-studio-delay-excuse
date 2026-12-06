#!/usr/bin/env python3
"""One line excusing a game studio's delay, again.

Prints the excuse to stdout and writes it verbatim to /output/entry.txt.
No external dependencies.
"""

import os

ENTRY = "Our lead designer locked himself in the mocap studio for 214 days method-acting the loading screen, and now he IS the loading screen, so the game ships when he loads."


def main():
    assert "\n" not in ENTRY and len(ENTRY) <= 200
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
