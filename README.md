[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/nanyeqin/mst/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/nanyeqin/mst/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# mst

Exact minimum spanning tree solver for [make.fun](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa). Kruskal's algorithm with exact integer weights: fast C-level parsing (`bytes.split()` + `map(int, ...)`), edge indices sorted by weight with `list.__getitem__` as the key (no edge tuples built, about 25% faster than sorting `(weight, u, v)` triples), and union-find with union by size and inline path halving — no function calls in the hot loop, stopping as soon as `n - 1` edges are taken. Loops and repeated edges need no special case, and a disconnected graph (fewer than `n - 1` edges taken) answers `-1`.

## Run

```sh
python3 main.py
```

Python 3.13, standard library only. Reads the graph from `/input/<id>.in` and writes the answer to `/output/<id>.out`.

## Verification

All 7 public examples in the kit pass exactly (ex1-brief, ex2-brief, ex3-brief, ex4-one-vertex, ex6-no-edges, ex5-edges, p1-practice); the practice test (17,600 vertices, 50,600 edges) runs in 0.15 s. The solver also matches an independent Prim's implementation on 300 random differential cases (loops, repeated edges, zero weights, weights up to 2^62 - 1, disconnected graphs, single vertex) plus 8 targeted edge cases, and matches an independent Kruskal on a synthetic maximum-size case (50,000 vertices, 100,000 edges) in 0.33 s.
