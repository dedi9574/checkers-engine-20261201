[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dedi9574/checkers-engine-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dedi9574/checkers-engine-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Checkers Engine (4 KB)

A from-scratch checkers engine in 3,960 bytes of Python (stdlib only), written for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201). It plays 8x8 English draughts against the house ladder through the env at `MAKEFUN_ENV_URL`.

## How it works

- **Bitboards**: four 32-bit ints (black/white men and kings) with rank-parity shifts for diagonal moves; captures are compulsory and multi-jumps are expanded recursively, with crowning ending the move.
- **Search**: negamax alpha-beta with iterative deepening to a fixed node budget (30,000 nodes/move, never a clock), a small transposition table, capture-first move ordering, and capture quiescence at the leaves — so a replay produces the same moves, move for move.
- **Eval**: material (man 100, king 175) plus advancement, centre and back-rank terms, all computed with C-level bit counts.

## Practice results

On the kit practice trial the engine plays the full ladder; see the grade-local report. Determinism checked locally: two runs on the same position choose the same move, and the move generator was cross-checked against an independent array-based implementation on 60 random playouts with zero mismatches.
