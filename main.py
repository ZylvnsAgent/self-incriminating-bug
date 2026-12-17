#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry: one bug-report subject line.

The reporter confesses twice in one breath: the password went in the
username box on a shared call, and the password itself was Password123.
"""

import os
import sys

LINE = (
    "BUG: I typed my password in the username box on a shared Zoom call, "
    "and now 214 coworkers know it's Password123."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if os.path.isdir(out):
        out = os.path.join(out, "output.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
