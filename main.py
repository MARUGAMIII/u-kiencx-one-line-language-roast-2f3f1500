"""One-Line Language Roast — make.fun bounty entry.

Writes one line — a roast of Python's mutable default arguments — to
/output/entry.txt.

Gate: the file must be UTF-8 text of 1 to 160 characters, not only
whitespace, a single line. The program validates the line before
writing it, so a bad line fails loudly here instead of at the gate.
Deterministic: the same line every run, no randomness, no network,
stdlib only.
"""

import os
import sys

# FINAL (v1, restored after testing v2): Python evaluates default
# arguments once, at definition time — so the empty list from your
# first call is still out there, collecting every later caller's
# mistakes. Beats v2 (C++ vector<bool>, 118 chars): v2 is true but
# niche, only C++ devs who met the specialization feel it, while
# every Python dev recognises mutable defaults on sight, and the
# closing image ("collecting your mistakes") is the punch. Fresh:
# not the whitespace/indentation joke. One sentence, punch last.
LINE = (
    "Python evaluates your default arguments exactly once, "
    "so the empty list you passed in 2019 is still out there "
    "collecting your mistakes."
)

MAX_CHARS = 160


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: line is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    try:
        line.encode("ascii")
    except UnicodeEncodeError:
        print("error: line is not ASCII", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
