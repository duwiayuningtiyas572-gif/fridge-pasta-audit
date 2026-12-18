#!/usr/bin/env python3
"""Write the one-line entry for make.fun's Fridge at Midnight bounty."""

import os
import sys

# Final line: the exact midnight scene first, one failed-camouflage
# mechanism, a second party, and the verdict on the last word.
LINE = (
    "At midnight I ate my roommate's labeled leftovers and returned the "
    "empty container to its exact spot, as if she audits placement, "
    "not pasta."
)


def main() -> None:
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
