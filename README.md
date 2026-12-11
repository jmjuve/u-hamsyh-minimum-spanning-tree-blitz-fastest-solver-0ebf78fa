# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jmjuve/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jmjuve/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in pure Python 3.13
(standard library only) for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Task

Read one undirected weighted graph and write the total weight of its
minimum spanning tree, or `-1` when the graph is not connected.
Weights are exact integers from `0` to `2^62 - 1`, so the answer can
pass `2^63` (about `9.1 x 10^22` on the hidden tests) — every weight
and the total are computed with exact Python integers, never floats.

## How it works

- **Kruskal's algorithm:** edges sorted once by weight, then taken in
  order while they join two different components.
- **Union-find** with iterative path halving and union by size — no
  recursion, so the 49,800-vertex chain case cannot hit a recursion
  limit.
- **Self-loops dropped before sorting** (a loop can never join a
  tree), which also shrinks the sort on loop-heavy cases.
- **Early exit:** stops as soon as `n - 1` tree edges are taken, and
  answers `-1` immediately when fewer than `n - 1` edge lines exist
  for `n > 1` vertices.
- **Fast parsing:** the whole input is read as bytes and parsed in one
  C-level pass with `map(int, data.split())`.
- **File I/O:** reads the single case from `/input/<id>.in` and writes
  `/output/<id>.out` (the kit's contract — standard input/output are
  not used in grading); falls back to stdin/stdout when `/input` is
  absent, for local testing.

## Input / output

Input: first line `n m`, then `m` lines `u v w` (undirected edge
between vertices `u` and `v`, numbered `0` to `n - 1`, of weight `w`).
Parallel edges and zero-weight edges are all handled; a graph of one
vertex is connected and answers `0`.

Output: one line, the exact MST total weight as a decimal integer,
or `-1`.

## Local check

All 7 public examples pass byte-for-byte in file mode (the practice
test in 181 ms against its 1.5 s cap), 300 randomized small graphs
agree exactly with an independent heap-based Prim implementation, and
synthetic large sparse (50,000 vertices / 100,000 edges), dense,
equal-weight, zeros-and-giants and disconnected cases all agree with
Prim too.

## License

MIT — see `LICENSE`.
