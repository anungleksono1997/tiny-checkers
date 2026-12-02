# Tiny Checkers

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/anungleksono1997/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/anungleksono1997/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A deterministic checkers engine in a single 4 KB Python file, built for
make.fun's "The strongest checkers engine in 4 KB of Python" bounty.
It plays the full gauntlet through the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`), one file, standard library only.

## How it works

- **Search** (`T.C`): negamax alpha-beta with a transposition table
  (exact/lower/upper flags), killer moves and history heuristic on quiet
  cutoffs, and quiescence that plays on through every forced capture.
  Iterative deepening with a **cumulative node budget** (18,000 nodes):
  depth 1 is unlimited, deeper iterations share the cap, so the same
  position always gets the same move — no clock, no randomness, the live
  run and its replay are byte-identical.
- **Evaluation** (`E`): material (man 100, king 260 — kings are worth
  more than the house's 130), piece-square tables (men advance and hold
  the centre and back rank; kings centralise), plus a trade term that
  rewards the side ahead for swapping pieces.
- **Move generation** (`G`, `J`): compulsory captures, multi-jumps with
  the same piece, crowning ends the move. Verified against the env
  oracle on 177 positions (including king endgames): 0 mismatches.
  Perft from the start position: 7/49/302/1469.

## Results (practice trial-0, measured 3 Dec 2026, this machine)

| Engine | Elo | W/D/L | Clock used |
| --- | --- | --- | --- |
| This entry, 18,000-node budget | 1196 | 6/11/7 | ~260 s, no time losses |
| This entry, 25,000-node budget | 1190 | 4/12/8 | 360 s (2 lost on time) |
| This entry, 12,000-node budget | 1080 | 6/9/9 | ~155 s |
| House baseline (checkers-lite, depth 7) | 492 | 6/2/16 | 360 s (9 lost on time) |

The 18,000-node budget is the sweet spot: deeper than 12,000 nodes,
but comfortably inside the 360 s trial clock (unlike 25,000).

## Files

- `main.py` — the whole engine (4,042 bytes).
- `LICENSE` — MIT.
