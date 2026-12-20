#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence describing the backup plan for when the
Wi-Fi dies completely, to /output/entry.txt.

Deterministic, no network, no file reads outside this repository.
"""

import os

LINE = (
    "When the Wi-Fi dies, I unplug the router, count to ten out loud, "
    "and plug it back in like I am performing CPR on a goldfish."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
