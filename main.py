#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

Writes a single plain-text prediction (maximum 180 characters,
English, safe for work) to /output/entry.txt, exactly as the
program/v1 harness expects.

Round-2 revision. The round-1 line (a toothbrush snitching to a
dentist who replies in real time) placed mid-field, and the
autopsy was specific: the smart-device-snitches trope is crowded,
a dentist live-replying mid-brush is not eerily plausible, the
"Again?" beat is a weak punchline, and the stakes are tiny --
nobody has feelings about their dentist. The judge brief weighs
eerie plausibility first, then wit, quotability, originality, so
the replacement is built as a small domestic scene instead of a
gadget gag:

    In 2030, my mom will ask my AI how I'm really doing, and
    it'll tell her "He's eating well" more convincingly than
    I ever could.

Why this wins pairwise against the old line and the other
candidates drafted for this round (a dating app proving a match
is single, awake and human, in that order; unreachable weekends
as a luxury subscription; wedding vows with a custody clause
for the couple's AI; a landlord's AI delivering a more
sympathetic no; a grandma whose AI boyfriend remembers
birthdays better than she does):

- Eerie plausibility -- the strongest criterion. Assistants
  already know our sleep, spending, location and mood, and
  parents already route around their children to whoever (or
  whatever) will actually answer. A mother asking the AI how
  her son is *really* doing is one small step from 2025, not
  a fantasy: the bypass is the eerie part, and it needs no
  new technology, only a family group chat with the assistant
  in it.
- Wit -- two stacked beats. First the inversion: mom no longer
  asks me, she asks the machine that knows. Then the specific
  lie, "He's eating well", which is exactly the reassurance
  every mother actually wants and every son actually fakes.
  The closing comparison, "more convincingly than I ever
  could", makes the narrator the loser of his own oldest
  performance.
- Quotability -- the line reads like a caption anyone can
  repeat about their own family; the quoted lie is the
  memorable fragment, and the funniest admission is saved
  for last.
- Originality -- it avoids the crowded lanes (AI takes my job,
  fridge orders milk, robot girlfriend, device snitches on me)
  and finds the fresh angle inside a universal ritual: lying
  to your mother that you are fine, outsourced.

The program validates the gate rules (1-180 characters, single
line, not only white space) before writing, and is
deterministic: repeated runs produce byte-identical output.
"""

import os

ENTRY = (
    "In 2030, my mom will ask my AI how I'm really doing, "
    "and it'll tell her \"He's eating well\" more convincingly "
    "than I ever could."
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
