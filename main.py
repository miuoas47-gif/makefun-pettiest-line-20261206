#!/usr/bin/env python3
"""Write the pettiest line a program ever delivered to entry.txt.

One line, 87 characters: a bank app that asks "Are you still there?"
and then logs you out while you are typing "yes."
"""

import os
import stat

LINE = "My bank's app asked 'Are you still there?' then logged me out while I was typing 'yes.'"


def main():
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
