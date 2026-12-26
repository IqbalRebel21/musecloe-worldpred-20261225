"""One-line world prediction for 2030 (make.fun final revision).

Autopsy of the round-2 line (198/1580, 575080, ~57.5%, outside
paid 10; paid cutoff ~69-70%):
    In 2030, my mom will ask my AI how I'm really doing, and
    it'll tell her "He's eating well" more convincingly than I
    ever could.
Warm but soft. The mom-asks-the-AI lane is crowded, there is no
second turn exposing the narrator's habit, status or shame, the
punch "more convincingly than I ever could" is abstract and easy
to see coming, and no specific 2030 detail lands a sting.

Tournament: 12 fresh-angle candidates (crowded lanes avoided: AI
takes my job, fridge orders milk, robot girlfriend, device
snitches, mom-AI), each judged pairwise against the round-2 line
and against each other on the brief's criteria in order -- eerie
plausibility, wit, quotability, originality -- plus two house
requirements: a second turn with a specific detail exposing the
narrator's status/habit/shame, and a personal punch in the last
words.
  A group-chat pity, AI replies "haha" to jokes I stopped
    understanding in 2027 -- plausible, but the date punch is
    flat and auto-reply is a worn lane.
  B kid asks why family photos look happy; AI retouched out
    every argument -- eerie, but "we were having" dies as a
    punch and photo-editing AI is crowded.
  C apology to my brother arrives perfectly worded from a
    subscription I forgot I was still paying for -- neat, no
    specific shame detail, soft last words.
  D doctor congratulates 10,000 steps; half were pacing to the
    fridge at midnight -- specific shame, but wearable-steps
    and fridge lanes are both crowded.
  E fluent in three languages via earbuds, still fake a dropped
    call when my landlord asks about the rent -- finalist:
    plausibility ties the winner, loses wit, quotability and
    originality (translation earbuds are a known demo; the rent
    twist alone cannot carry it).
  F eulogy fact-checked live by mourners' glasses, so lie about
    me in ways that can't be searched -- finalist on wit and
    originality, loses heavily on the first criterion: a funeral
    is not everyday life and live fact-check glasses are a leap.
  G will is mostly passwords; kids learn more from my search
    history than from anything I told them -- eerie, but death
    is off-brief for daily life and "them" is a weak last word.
  H kid asks for homework help just to be polite, then checks
    my answer with the AI while I'm still explaining -- highest
    raw plausibility, but AI-is-smarter-than-dad is crowded and
    the wit is gentle, like the line being replaced.
  I closest friend is the barista who knows my order, my name,
    and that "working remotely" means crying in a nicer chair
    -- finalist: best pure wit/quotability, but it is already
    true today, so as a 2030 prediction it has no eerie shift;
    adding an AI that remembers only dilutes the human who
    supposedly knows me.
  J miss places I've never been; my feed filed their sunsets
    under "remember when" -- original, but no second turn
    exposing a habit or shame, and the wit is wistful, not funny.
  K therapist's AI takes notes; I perform "fine" for the
    transcript like a job interview -- plausible, therapy-AI
    lane is filling up, punch is a simile, not a confession.
  L most romantic act: turn off location sharing for one
    evening and trust my partner not to ask why -- quotable,
    but the shame is only implied and plausibility is generic.

Winner (candidate M, neighbours-as-delivery-note) beat the
round-2 line on all four criteria and beat every finalist where
it counts: plausibility over I and F (delivery notes, do-not-
knock instructions and fake-meeting remote work already exist;
2030 only completes the isolation), wit/quotability/originality
over E and H, and a clean second turn none of them match --
the quoted note claims "he's in a meeting", the last clause
confesses he is really just talking to himself. Specific detail
(blue door), exposed status (lonely, faking busyness), personal
punch saved for the final word: "myself".
"""

from pathlib import Path

LINE = (
    "In 2030, my neighbors will know me only as a delivery note: "
    "'Blue door, don't knock, he's in a meeting' "
    "\u2014 when I'm really just talking to myself."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the bounty format: one line, 1-180 characters."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
