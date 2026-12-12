"""Minimum Spanning Tree Blitz solver.

Reads the single case in /input/<id>.in (first line "n m", then m lines
"u v w" with 0-indexed vertices) and writes the exact MST total weight to
/output/<id>.out, or -1 when the graph is disconnected. Kruskal's algorithm
over edges sorted by weight, union-find with path halving and union by
size, Python integers throughout so huge weights stay exact.
"""

import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    n, m = nums[0], nums[1]

    # Edge tuples sort by weight first, which is all Kruskal needs.
    # Self-loops can never join a tree, so drop them while parsing.
    it = iter(nums[2:])
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    need = n - 1
    taken = 0
    total = 0

    for w, u, v in edges:
        # Find with path halving, inlined: this is the hot loop.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break

    answer = str(total) if taken == need else "-1"
    with open("/output/" + name[:-2] + "out", "w") as fh:
        fh.write(answer + "\n")


if __name__ == "__main__":
    main()
