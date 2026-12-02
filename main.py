#!/usr/bin/env python3
"""Write one dramatic, funny line in the voice of a neglected houseplant
to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib-only and deterministic. Self-checks on every run: the output is
valid UTF-8, 1-140 characters (the bounty gate), not only whitespace, a
single line with no trailing whitespace, and byte-identical to the line
below when read back. Exits non-zero if any check fails.
"""

import os
import sys

LINE = "Here lies Fern: beloved centerpiece, survived by the thriving spider plant and an owner who watered everything in this house except me."

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    # Self-checks before writing.
    if not 1 <= len(LINE) <= 140:
        print(
            f"error: line is {len(LINE)} characters, must be 1-140",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1
    if LINE != LINE.rstrip():
        print("error: line has trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line is not a single line", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")

    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare bytes and text.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("error: round-trip bytes differ", file=sys.stderr)
        return 1
    if back.decode("utf-8") != LINE:
        print("error: decoded text differs", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
