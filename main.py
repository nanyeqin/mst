# Minimum Spanning Tree Blitz: exact solver, Python 3.13 stdlib only.
#
# Reads the graph from /input/<id>.in, writes the answer to /output/<id>.out.
# (stdin is closed and stdout is not read, per the task rules.)
#
# Kruskal's algorithm with exact integer weights (up to 2^62 - 1, totals past
# 2^63 are kept as plain Python ints, never floats):
#   - parse the whole file at C speed: bytes.split() + map(int, ...)
#   - sort edge indices by weight with list.__getitem__ as the key, so the
#     sort compares plain ints instead of tuples and no edge tuples are
#     built at all (measured ~25% faster than sorting (weight, u, v)
#     triples: 41 ms vs 57 ms on the practice test, 115 ms vs 152 ms on a
#     synthetic 50,000-vertex / 100,000-edge case)
#   - union-find with union by size and inline path halving, no function
#     calls in the hot loop; stop as soon as n - 1 edges are taken
#   - loops and repeated edges need no special case (a loop's ends are
#     already in the same set, a repeated edge is simply tried again after
#     the cheaper copy joined the sets)
#   - trivial cases answer without sorting: one vertex is 0, no edges
#     with more than one vertex is -1
#   - if fewer than n - 1 edges are taken the graph is disconnected: -1
#     (a lone vertex, or one on no edge, is caught by this too)
# n <= 50,000 and m <= 100,000, so the whole input is a few MB and the
# sort plus one linear scan fit comfortably inside the ~1.1 s cap.

import os


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # Triples are (u, v, w) from index 2 on; weights sit at 4, 7, 10, ...
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        order = sorted(range(m), key=ws.__getitem__)
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            w = ws[i]
            u = us[i]
            v = vs[i]
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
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
        ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
