# Minimum Spanning Tree solver (Kruskal + union-find).
#
# Reads one undirected weighted graph from /input/<id>.in (the only file
# in /input) and writes the total weight of a minimum spanning tree, or -1
# when the graph is not connected, to /output/<id>.out.
#
# Input format: first line "n m", then m lines "u v w" with 0-based
# vertices and 0 <= w < 2**62. Loops, repeated edges and equal weights
# may occur. Python ints hold the exact total (it can pass 2**63).
#
# Standard library only. No stdin/stdout use.

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def read_input():
    """Return (n, edges) with edges as a list of (weight, u, v)."""
    names = os.listdir(INPUT_DIR)
    path = os.path.join(INPUT_DIR, names[0])
    with open(path, "rb") as f:
        data = f.read()
    return path, data


def parse_numbers(data):
    """Split the whole file at once and convert to ints (C speed)."""
    return map(int, data.split())


def build_edges(numbers, m):
    """Build the (weight, u, v) edge list, dropping loops up front.

    A loop can never be in a spanning tree, so it is skipped before the
    sort. Repeated edges are all kept: the lightest copy wins naturally
    once sorted, and a heavier copy is rejected by the union-find.
    """
    it = iter(numbers)
    return [(w, u, v) for u, v, w in zip(it, it, it) if u != v]


def kruskal(n, edges):
    """Return the MST total weight, or -1 when the graph is disconnected.

    Iterative union-find with path halving and union by size; no
    recursion, so a long chain cannot hit the recursion limit.
    """
    if n == 1:
        return 0
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find u's root, halving the path on the way up.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        # Find v's root the same way.
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        # Union by size: attach the smaller tree under the larger one.
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            break
    return total if taken == need else -1


def main():
    in_path, data = read_input()
    numbers = parse_numbers(data)
    n = next(numbers)
    m = next(numbers)
    edges = build_edges(numbers, m)
    answer = kruskal(n, edges)

    base = os.path.basename(in_path)
    stem = base[:-3] if base.endswith(".in") else base
    out_path = os.path.join(OUTPUT_DIR, stem + ".out")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
