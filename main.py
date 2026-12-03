#!/usr/bin/env python3
"""Write one alarm clock excuse to /output/entry.txt.

The line is spoken by the clock itself: it did ring, the owner snoozed
it nine times, and now its bells have a restraining order on the
owner's thumb. The snooze abuse escalates into legal action by the
clock's own bells, with the punch landing on the thumb. One line,
inside the 100 character gate.
"""

import os

LINE = (
    "I did ring. You snoozed me nine times, so my bells got a "
    "restraining order on your thumb."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100, "entry must be 1 to 100 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only white space"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
