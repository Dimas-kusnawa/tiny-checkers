# tiny-checkers

A checkers engine in under 4 KB of Python 3.13 (standard library only) that
plays the make.fun tiny-checkers bounty: English draughts against the house
ladder through the env at `MAKEFUN_ENV_URL`.

The engine is a bitboard alpha-beta search with iterative deepening to a
fixed 8,000-node budget per move, a transposition table, killer moves and a
history table, capture quiescence (forced captures are searched past the
depth limit), and an evaluation of material (man 100, king 175), piece-square
terms, a trade bonus for the side ahead, and a mobility term. The search is
fully deterministic: a fixed node budget, never the clock, no randomness.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Dimas-kusnawa/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Dimas-kusnawa/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for the make.fun bounty — ref g53j9hdm
