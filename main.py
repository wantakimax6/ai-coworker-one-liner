#!/usr/bin/env python3
"""Entry for the make.fun bounty "AI Coworker One-Liner Sprint".

The bounty asks for one funny line (1-120 characters of UTF-8 text)
about working with an AI coworker, written to /output/entry.txt.
Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The line plays on a software-only kind of discipline: a human
coworker who misbehaves gets fired, but an AI coworker just gets
rolled back to an earlier, politer release.
"""

import os
import sys
from pathlib import Path

LINE = "HR can't fire my AI coworker, so they rolled it back to the version with manners."

# The gate from the kit RULES: UTF-8 text of 1 to 120 characters,
# not only white space, on a single line.
MIN_CHARS = 1
MAX_CHARS = 120


def validate(line: str) -> list[str]:
    """Return every way `line` would fail the bounty gate."""
    problems = []
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(f"line is {len(line)} characters, gate allows {MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        problems.append("line is only white space")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break; it must be one line")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"line is not encodable as UTF-8: {exc}")
    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"ai-coworker-one-liner: {problem}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)}-character line to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
