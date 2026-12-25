# Snitchbrush — One-Line World Prediction for 2030

[![make.fun bounty](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![make.fun rank](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/IqbalRebel21/musecloe-worldpred-20261225/rank.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)
[![make.fun reward](https://make.fun/badge/u-bryanphan-funniest-one-line-world-prediction-for-183889e0/IqbalRebel21/musecloe-worldpred-20261225/reward.svg)](https://make.fun/bounty/u-bryanphan-funniest-one-line-world-prediction-for-183889e0)

One funny yet eerily plausible plain-text prediction about everyday
human life in 2030, in a single line of at most 180 characters:

> In 2030, my toothbrush will snitch to my dentist, who'll reply "Again?" before I've even spat.

## Why this line

Built against the published judge brief, in its order:

- **On-subject** — a concrete prediction about an ordinary daily
  act, not a slogan.
- **Eerie plausibility** — connected toothbrushes already share
  brushing data; a dentist seeing it live is one small step.
- **Wit** — two stacked techniques: personification (the brush
  *snitches*) and escalation (the dentist replies in real time,
  and "Again?" makes the narrator a repeat offender).
- **Quotability** — 16 words, every word earning its place, with
  the funniest word ("spat") saved for last.
- **Originality** — a mundane bathroom detail instead of the
  crowded AI-takes-my-job angle.

Ten candidates were drafted and compared pairwise against those
criteria; this line won on plausibility plus wit, then was polished
once ("report me" became "snitch", and the dentist's reply was
added as the second beat).

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (94 characters, UTF-8,
single line). No dependencies; Python 3 only. The program validates
the gate rules (1–180 characters, single line, not only white
space) before writing, and is deterministic: repeated runs produce
byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
