#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message — make.fun entry.

Writes exactly one line (65 chars): the git commit subject for a Friday
5 PM production hotfix. Pure stdlib, deterministic: the same line on
every run.

The line: an imperative revert of the deploy that broke login, with the
wit drawn from the hour itself — the fix is smuggled in before the
weekend notices anything is wrong.
"""
import os

LINE = "Revert the 5pm deploy that broke login before the weekend notices"


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 100, f"entry is {len(LINE)} chars, must be 1-100"
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
