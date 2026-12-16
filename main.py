"""The funniest one-line text from your cat at 3 A.M.

Writes exactly one line (max 120 characters) to /output/entry.txt.
"""

import os
import sys

LINE = (
    "u up? i sat in the sink and my butt is wet. this is your "
    "fault somehow. fix it. also the bowl situation is dire."
)


def main() -> None:
    # Default is the grader path; an optional argv path is only for local tests.
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
