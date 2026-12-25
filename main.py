#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

Writes a single plain-text prediction (maximum 180 characters,
English, safe for work) to /output/entry.txt, exactly as the
program/v1 harness expects.

The line is built for the published judge brief, in its order:
on-subject everyday-life prediction first, then eerie plausibility
(a connected toothbrush reporting to a dentist is one small step
from products that already share brushing data), then wit and
quotability, with the funniest word saved for last.

Two techniques are stacked, per the winner pattern for one-liners:
personification (the toothbrush does not report, it *snitches*)
plus an escalation beat (the dentist answers in real time, and
"Again?" reveals the narrator is a repeat offender). The mundane
bathroom detail also stands apart from the crowded field of
AI-takes-my-job predictions, which serves originality without
giving up believability: every word is an ordinary object or act,
and the strangeness is only in how fast they now connect.
"""

import os

ENTRY = (
    'In 2030, my toothbrush will snitch to my dentist, '
    'who\'ll reply "Again?" before I\'ve even spat.'
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def validate(text):
    """Check the gate's rules before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
