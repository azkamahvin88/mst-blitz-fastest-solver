"""Minimum Spanning Tree Blitz — fastest exact solver.

Reads the graph from /input/<id>.in (the only file in /input) and writes the
exact MST total weight (or -1 when disconnected) to /output/<id>.out.

Algorithm: Kruskal with exact integer weights.
  - Parse: bytes.split + map(int, ...) — all C-speed.
  - Edges built with zip over strided slices (C-speed), sorted by weight with
    Timsort keyed on the weight only (key=itemgetter(0)).
  - Union-find: iterative find with path halving, union by size, early exit
    once n-1 edges are taken. No recursion (a long chain would blow the
    recursion limit), no floats (weights go to 2**62-1, totals past 2**63).
"""

import os
from operator import itemgetter


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    case_id = name[:-3]

    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        answer = 0
    elif m < n - 1:
        # Fewer edges than a spanning tree needs: cannot be connected.
        answer = -1
    else:
        answer = solve(n, m, nums)

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write(str(answer))
        f.write("\n")


def solve(n, m, nums):
    # nums = [n, m, u1, v1, w1, u2, v2, w2, ...]
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort(key=itemgetter(0))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if ru != v:
            if size[ru] < size[v]:
                ru, v = v, ru
            parent[v] = ru
            size[ru] += size[v]
            total += w
            taken += 1
            if taken == need:
                break

    return total if taken == need else -1


if __name__ == "__main__":
    main()
