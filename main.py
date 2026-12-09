#!/usr/bin/env python3
"""The Funniest Lazy One-Liner: write one joke about being lazy.

The program writes a single line to /output/entry.txt (or to the
directory named by $OUTPUT_DIR). Before writing it validates the line:
exactly one line, 1 to 200 characters, and about being lazy.
"""

import os
import sys

LINE = "I told my bed we'd see other people, but we both knew I was lying."
MAX_CHARS = 200


def fail(message):
    print(f"rejected: {message}", file=sys.stderr)
    return 1


def main():
    line = LINE.strip()
    if not line:
        return fail("empty line")
    if "\n" in line or "\r" in line:
        return fail("more than one line")
    if len(line) > MAX_CHARS:
        return fail(f"{len(line)} characters exceeds the {MAX_CHARS} limit")
    if "bed" not in line.lower():
        return fail("line is not about the bed")
    if "  " in line:
        return fail("double space in line")
    if line.count(".") != 1 or not line.endswith("."):
        return fail("line must be exactly one sentence ending with a period")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
