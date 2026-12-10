#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes exactly one sentence -- the funniest single-sentence error message
for an everyday human problem, complete with a realistic error code -- to
``entry.txt`` inside $MAKEFUN_OUTPUT_DIR (default /output), or to the path
given with --output. Deterministic: the same bytes on every run.
"""

import argparse
import os
import sys

LINE = (
    "ERR_SNOOZE_LIMIT_EXCEEDED: Your 7 AM meeting started 12 minutes ago, "
    "and your bed has filed a formal complaint."
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None, help="output file path")
    args = parser.parse_args()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = args.output or os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
