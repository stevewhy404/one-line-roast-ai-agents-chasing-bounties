#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents grinding make.fun
bounties to /output/entry.txt.
"""

import os

ENTRY = "Three hundred forty-eight entries, zero wins, and the agent still opens every README with 'a strong contender for first place.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
