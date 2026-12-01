[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/1074581111/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/1074581111/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-01 — a 4 KB Python checkers engine

An English draughts (8x8 checkers) engine in a single `main.py` of at most
4,096 bytes, Python 3.13, standard library only. Built for the make.fun
bounty "tiny-checkers-01" by GitHub user 1074581111 with Muse (Meta).

Rules as served by the competition environment (WCDF): men move and capture
forward only, kings in all four diagonal directions, captures are forced,
captured pieces are removed at once, and crowning ends the turn.

Inside: negamax search with alpha-beta pruning, a transposition table,
capture-only quiescence search and iterative deepening, all sized by a fixed
node budget (never by a clock), so every replay plays the same moves.
Evaluation: material (man 100, king 190) plus advancement, back-rank guard
and centre terms, tuned by self-play against the previous build and the
house baseline.

Build notes: the evaluation weights were tuned by self-play — candidate
weight sets played 20-game matches against the previous build and against
a fixed-depth-7 baseline engine, and only a set that won the head-to-head
without losing to the baseline was adopted. The final set (king 190,
advancement 1 per row, back-rank guard 28, centre 9) scored 7 wins, 34
draws and 3 losses over 44 verification games. The node budget LIM=11000
was set from a full 24-game rehearsal against the official gauntlet: the
previous budget left about half of the trial clock unused, and 11000
keeps total thinking time near 230 of the 360 seconds available, leaving
headroom for a slower grading machine.

Deterministic: no randomness, no model calls, no file or network access.
