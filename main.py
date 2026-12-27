#!/usr/bin/env python3
"""Funniest one-sentence out-of-office reply for New Year's Day.

Writes the reply to /output/entry.txt when /output exists,
otherwise to ./entry.txt. Standard library only, fully offline.
"""

import os
import re
import sys

# The reply: whoever booked a January 1 meeting gets this auto-reply
# as the stand-in attendee, muted and camera-off, contributing exactly
# as much as its owner would have.
REPLY = (
    "I'm out for New Year's Day, so if you scheduled a 9am meeting for "
    "January 1, this auto-reply is attending for me: muted, camera off, "
    "and contributing exactly as much as I would have."
)

MAX_CHARS = 280


def validate(text):
    """Return a list of problems; an empty list means the reply is valid."""
    problems = []
    if not text:
        problems.append("reply is empty")
        return problems
    if "\n" in text or "\r" in text:
        problems.append("reply must be a single line")
    if text != text.strip() or "  " in text:
        problems.append("reply must not have stray or doubled spaces")
    if len(text) > MAX_CHARS:
        problems.append(f"reply is {len(text)} chars, over the {MAX_CHARS} limit")
    terminators = re.findall(r"[.!?]", text)
    if len(terminators) != 1 or text[-1] not in ".!?":
        problems.append("reply must be exactly one sentence")
    if "New Year's Day" not in text:
        problems.append("reply must name New Year's Day")
    return problems


def main():
    problems = validate(REPLY)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(REPLY + "\n")
    print(REPLY)
    print(f"({len(REPLY)} chars, written to {out_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
