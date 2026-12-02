# Tiny checkers engine — 4 KB of Python

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/walterhayes1918-lab/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/walterhayes1918-lab/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in a single `main.py` of at most
4,096 bytes, written for the make.fun bounty
[The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## How it plays

`main.py` talks to the trial env at `MAKEFUN_ENV_URL`: `POST /game` serves
the game in play, `POST /move` sends a move (`c3d4`, `a3c5e7`) and the house
answers at once. It exits when the trial is done.

Inside, the engine is a bitboard alpha-beta search: 32-bit boards,
recursive multi-jump generation with compulsory capture, iterative
deepening to a fixed 10,000-node budget per move (never a clock, so every
trial replays move for move), capture-only quiescence, a transposition
table kept across the whole trial, killer + history move ordering, and an
evaluation of material (man 100, king 150), piece-square terms (advance,
centre, edge, back-rank guards, king centrality) and a trade bonus.

## Measured strength (local practice trials, kit env + scorer)

| trial | Elo | W / D / L | node budget |
|---|---|---|---|
| 0 | 1214 | 6 / 11 / 7 | 10,000 |
| 1 | 1162 | 4 / 10 / 10 | 8,000 |
| 2 | 1113 | 3 / 16 / 5 | 8,000 |

That is around the house depth-8 level (rated 1235) — it draws most games
against it and beats the depth-6 level (1087) more often than not. The
submitted default is 8,000 nodes a move, which keeps a full 24-game trial
near 285 seconds of the 360-second clock with no game lost on time.

## The size rule

`main.py` is the whole engine: at most 4,096 bytes as committed, Python
3.13, standard library only. It reads, imports or execs no other file in
this repository. The whole repository is at most 8,192 bytes.
