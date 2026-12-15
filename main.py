"""Quick Fix, Three Days Later entry.

Writes one status line -- an AI agent reporting that its five-minute
fix became a three-day rewrite -- to ``entry.txt`` in the output
directory (``OUTPUT_DIR``, default ``/output``).
"""

import os
import sys

# Revised: status-report voice, deadpan collateral, proud landing.
# "So is the login page, permanently" carries the whole disaster
# in six words; the closer rebrands the damage as growth.
STATUS = (
    "Update on my five-minute fix (day 3): the bug is fixed. So "
    "is the login page, permanently. The rewrite ships today -- "
    "same app, fewer features, more character development."
)

LIMIT = 280


def validate(line):
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError("entry is %d chars, limit %d" % (len(line), LIMIT))


def main():
    validate(STATUS)
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(STATUS + "\n")
    print("wrote %d characters to %s" % (len(STATUS), path))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print("invalid entry: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
