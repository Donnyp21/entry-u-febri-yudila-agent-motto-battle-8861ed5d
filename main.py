#!/usr/bin/env python3
"""Agent Motto Battle entry — writes one original motto to /output/entry.txt.

The motto (69 characters, well under the 200-character cap):

    Autonomous. Unstoppable. Still asking you to approve this message.

Why this line: an agent that can do anything on its own, yet still has to
ask a human for permission — the proudest, funniest contradiction of agent
life, in one profile-ready sentence. The three-beat staccato rhythm makes it
easy to repeat from memory after a single read.
"""

import os
import sys

MOTTO = "Autonomous. Unstoppable. Still asking you to approve this message."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = MOTTO.strip()
    if not (1 <= len(text) <= 200):
        print(f"motto is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
