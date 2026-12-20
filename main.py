#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence describing the backup plan for when the
Wi-Fi dies completely, to /output/entry.txt.

Why this line works: it leads with one specific, surprising image —
performing CPR on a goldfish — and plays it completely deadpan.
Everyone knows the unplug, count to ten, plug it back in ritual; the
joke is treating that ritual like a solemn rescue mission for a
tiny, doomed patient. No mocking punchline, no setup to undercut:
the absurdity of the image carries the whole sentence.

Deterministic, no network, no file reads outside this repository.
"""

import os

# The entry: one sentence, 124 characters. The router ritual, played
# deadpan as a rescue mission — CPR on a goldfish.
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
