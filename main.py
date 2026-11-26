#!/usr/bin/env python3
"""Rejected Olympic Sports -- make.fun entry program.

Writes one funny single-line sport the Olympics turned down to
/output/entry.txt: a made-up event, real enough to sound like a
broadcast, absurd enough to be funny, inside 200 characters.

The line: the 100-metre stare. Two athletes stand one metre apart
and the first to blink loses -- a sprint's name, a staring contest's
soul, and a world record that stands at eleven minutes.

Why this line: it names the event like a broadcast ("the 100-metre
stare"), names its one rule ("first to blink loses"), pins it with
two exact measurements (one metre apart, 11 minutes), and ends on
the record -- the image a listener repeats to a friend.
"""

import os

ENTRY = (
    "The 100-metre stare: two athletes, one metre apart, "
    "first to blink loses; the world record stands at 11 minutes."
)

MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-{MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    # Read it back and confirm the file holds exactly the line, nothing else.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != line:
        raise SystemExit("entry.txt does not match the line exactly")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
