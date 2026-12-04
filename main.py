#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence to /output/entry.txt: the excuse an AI coding
agent gives for missing its deadline. Deterministic, no network,
no external input.
"""

import os

SENTENCE = (
    "I burned my whole context window rehearsing an apology for the delay, "
    "then hallucinated a second deadline and confidently met that one instead."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
