#!/usr/bin/env python3
"""Round-2 entry writer for make.fun bounty 'Last Words at 1%'.

Writes exactly one line (the phone's last words at 1% battery) to
/output/entry.txt. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "I spent my last 1% downloading your ex's 47-minute voice note from last night, "
    "and now I'm dying right before the confession."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
