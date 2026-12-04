# Tiny Checkers — strongest checkers engine in 4 KB of Python

Entry for `tiny-checkers-01-run-20261201` ($250): 8x8 English draughts
in one `main.py` (3,867 bytes, under the 4,096 cap), stdlib only. It
plays the house ladder through the env at `MAKEFUN_ENV_URL` and exits
when the trial is over.

## Design

- **Board**: the 32 dark squares as 32 ints (`1`/`2` black man/king,
  `-1`/`-2` white). Neighbour/jump tables are built at startup from
  the square geometry and were verified against the kit referee's
  `STEP`/`JUMP` tables.
- **Rules**: the kit's OpenSpiel dialect — compulsory capture,
  multi-jumps that must continue with the same piece, crowning ends
  the move, no flying kings, no move loses. The generator was
  unit-tested (start, captures, multi-jumps, crowning, kings, blocked
  positions) and matches the env's `legal_moves` on every root
  position of the local trials.
- **Search**: negamax alpha-beta with transposition table (exact /
  lower / upper bounds, best-move ordering), capture-first ordering,
  quiescence through every forced capture, iterative deepening over
  even depths 2–10. Sized by a fixed node budget per depth (60,000
  nodes; 20,000 past 120 plies) — never by a clock — so a trial
  replays the same moves. One legal move is played at once.
- **Eval** (side to move): material (man 100, king 135) + piece-square
  terms (men advance by rank, centre bonus, edge penalty, back-rank
  guard; kings centralise) + a trade term that makes the side ahead
  more ahead as pieces come off.
- **The 40-ply draw rule is modelled in the search**: the
  plies-since-capture count is threaded through it, and a node at 40
  plies without a capture returns a draw. Captures reset the count.

## Measured results (local practice trials, kit env + scorer)

Same engine, practice trial-0 of the kit unless noted; fresh house
seed each run, so trials differ in ballots and house variations:

| version | Elo | W/D/L |
|---|---|---|
| v1: simple eval (king 300), CAP 6k | 938 | 5/14/5 |
| v2: CAP 20k | 963 | 5/16/3 |
| v3: + piece-square eval (king 135) | 1151 | 4/14/6 |
| v4: + 40-ply clock modelling | 1151 | 6/12/6 |
| v5: CAP 60k/depth (final) | 1233 | 4/15/5 |
| v6: CAP 100k cumulative/move | 1225 | 5/10/9 |
| v7: CAP 100k/depth | 1109 | 2/11/11 |
| final (= v5) on trial-1 | 1275 | 4/18/2 |

v5/v7 note: a cumulative per-move budget (v6) let the 360 s trial
clock run out in the last two games; a per-depth budget of 100k (v7)
lost 8 games by time. The final per-depth 60k budget uses only
~35–50 s of the 360 s clock. Final Elo: 1233 on trial-0, 1275 on
trial-1 (mean ~1254) — about depth-8 level (1235), near nodes-32k
(1285). Speed: ~110,000 nodes/s; depth 8 from the start needs
~55,000 nodes.

## Files

- `main.py` — the whole engine (3,867 bytes)
- `LICENSE` — MIT
- `README.md` — this file
