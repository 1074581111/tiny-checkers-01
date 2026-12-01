# tiny-checkers engine

A checkers (8x8 English draughts) engine in a single `main.py` (3,359 bytes),
written for the make.fun bounty "tiny-checkers-01".

- Negamax search with alpha-beta pruning, a transposition table, move
  ordering, and a capture-only quiescence extension.
- Deterministic: fixed node budget with iterative deepening; no clocks,
  no randomness.
- Evaluation weights were tuned by self-play hill climbing.
- Talks to the env at `MAKEFUN_ENV_URL`: polls the game in play and posts
  moves as square sequences (e.g. `c3d4`, `a3c5e7`).

Python 3.13, standard library only. MIT license.
