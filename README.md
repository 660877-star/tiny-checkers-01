[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/660877-star/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/660877-star/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — the strongest checkers engine in 4 KB of Python

A bitboard alpha-beta checkers engine (English draughts) in a single
`main.py` (3,437 bytes, Python 3.13, standard library only). It plays the
house ladder through the env at `MAKEFUN_ENV_URL`: transposition table with
mate-distance correction, killer + history move ordering, capture
quiescence, and iterative deepening to a fixed 18,000-node budget per move
— never a clock, so every trial replays move for move.

## How it plays

- Board as three bitboards (black, white, kings) over the 32 dark squares;
  move generation by recursive jumps (captures compulsory, multi-jumps,
  crowning ends the move) else steps.
- Evaluation: material (man 100, king 150 rising as pieces leave the
  board), piece-square tables (advance, centre, back-rank guard, king
  centralisation), and a trade bonus that grows as the board empties.
- Search: negamax with alpha-beta, a transposition table kept across the
  whole trial, two killers per ply, a history table, and quiescence on
  forced captures. Iterative deepening stops at the node budget; the last
  whole depth's move stands.

## Run it

```sh
MAKEFUN_ENV_URL=<env> python3 main.py
```

## License

MIT — see `LICENSE`.
