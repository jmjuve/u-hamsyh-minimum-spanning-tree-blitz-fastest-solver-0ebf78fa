#!/usr/bin/env python3
"""Minimum spanning tree total weight (exact, Kruskal + union-find).

Contract (kit rules override the listing's stdin/stdout wording):
  - read the graph from /input/<id>.in (the only file in /input)
  - write the answer to /output/<id>.out
  - first line: n m; then m lines: u v w (0-based, 0 <= w < 2**62)
  - answer: MST total weight, or -1 when the graph is not connected;
    a 1-vertex graph is connected, answer 0.
  - weights are exact integers (never float); the total may exceed 2**63.

Fallback for local use: when /input holds no .in file, read stdin and
print the answer to stdout.

Speed: one C-level split + int parse of the whole file, edges as
(w, u, v) tuples sorted once, iterative union-find with path halving
and union by size, self-loops dropped before sorting, early exit once
n - 1 tree edges are taken. Stdlib only.
"""

import os
import sys


def solve_bytes(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        return 0
    # Fewer than n-1 edge lines (loops included) can never connect n vertices.
    if m < n - 1:
        return -1
    # Build (weight, u, v) edges, dropping self-loops (never in a tree).
    it = iter(nums)
    next(it)
    next(it)
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    if len(edges) < n - 1:
        return -1
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving, inlined
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        # find(v) with path halving, inlined
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_dir = "/input"
    out_dir = "/output"
    in_path = None
    case_id = None
    if os.path.isdir(in_dir):
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                in_path = os.path.join(in_dir, name)
                case_id = name[:-3]
                break
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        ans = solve_bytes(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
            f.write(str(ans) + "\n")
    else:
        # Local fallback: stdin -> stdout.
        ans = solve_bytes(sys.stdin.buffer.read())
        sys.stdout.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
