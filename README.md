[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/htyo00/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/htyo00/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers (English draughts, OpenSpiel dialect) engine in 4,096 bytes of
Python 3.13 standard library, written for the [make.fun competition
`tiny-checkers-01-run-20261201`](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: a zlib-compressed payload plus its unpacker.
It plays a trial through the env at `MAKEFUN_ENV_URL` (`POST /game`,
`/move`, until `{"status": "done"}`).

Engine: 32-square bitboards, alpha-beta with a transposition table, killer
moves, history heuristic, late-move reduction, capture-extension
quiescence, iterative deepening to a fixed node budget (8,000 nodes/move),
material + piece-square evaluation. Deterministic: fixed node budget, no
clock, no unseeded randomness.

## Files

- `main.py` — the engine (4,027 bytes as committed)
- `LICENSE` — MIT
