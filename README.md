# mst-blitz-fastest-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/azkamahvin88/mst-blitz-fastest-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/azkamahvin88/mst-blitz-fastest-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest exact minimum-spanning-tree solver (Python 3.13, standard library only) for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty. Reads one graph from `/input/<id>.in` and writes the exact MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

## Run it

```sh
python3 main.py
```

## How it is fast

- **Kruskal, exact integers** — no floats (weights reach 2^62-1, totals pass 2^63).
- **C-speed parsing** — `bytes.split` + `map(int, ...)`; edges built with `zip` over strided slices.
- **C-speed sort** — Timsort keyed on the weight only (`key=itemgetter(0)`).
- **Inline union-find** — iterative find with path halving, union by size, early exit after `n-1` edges; no recursion (a long chain would blow the recursion limit).
- **Cheap shortcuts** — `n == 1` answers `0`; `m < n-1` answers `-1` without sorting.

Verified on all 7 public examples (including the 17,600-vertex practice test) plus synthetic hidden-like tests (dense, repeated weights, long chain, star, disconnected), checked against an independent Prim implementation.

---

<sub>Entered on [make.fun](https://make.fun/?ref=d7ry1fct&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
