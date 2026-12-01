# Tiny checkers engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Hassanxj/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Hassanxj/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

`main.py` is a 4 KB English draughts engine for the make.fun tiny checkers bounty: 32-square bitboards, alpha-beta search with a transposition table, killer move ordering, capture extensions, and a fixed 12,000-node budget per move — no clock, no randomness, standard library only. Evaluation is material (man 100, king 130) plus piece-square terms and a trade bonus.

Local practice trial-0 (final build): Elo 1273, 6 wins, 14 draws, 4 losses, no time losses.
