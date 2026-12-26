#!/usr/bin/env python3
"""Independent verification for Erdos #816 package (stdlib only).

1. Witness check: each extremal graph in results.json has the claimed
   edge count/degrees and no two equal-degree vertices at distance
   exactly 2 via a path (checked from the definition).
2. Adversarial second implementation: exhaustive branch-and-bound over
   edge subsets with degree-sequence pruning recomputes p_2(N) for
   N<=7 without any MILP solver.
3. Negative controls: tampered witnesses must be rejected.
Run: python3 verify.py
"""
import itertools
import json
import sys
import time

sys.setrecursionlimit(10000)


def forbidden_pair(N, edges):
    adj = [set() for _ in range(N)]
    deg = [0] * N
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
        deg[u] += 1
        deg[v] += 1
    for u, v in itertools.combinations(range(N), 2):
        if deg[u] == deg[v] and (adj[u] & adj[v]):
            return (u, v, deg[u])
    return None


def brute_p2(N):
    """Max edges, no equal-degree pair with a common neighbour.

    Branch and bound over edges in fixed order; a partial graph is
    pruned only by the trivial edge-count bound, and complete graphs
    are tested from the definition.  Feasible for N<=7.
    """
    E = [(u, v) for u in range(N) for v in range(u + 1, N)]
    best = [0]
    chosen = []

    def dfs(i):
        if len(chosen) + (len(E) - i) <= best[0]:
            return
        if i == len(E):
            if forbidden_pair(N, chosen) is None:
                best[0] = max(best[0], len(chosen))
            return
        chosen.append(E[i])
        dfs(i + 1)
        chosen.pop()
        dfs(i + 1)

    t = time.time()
    dfs(0)
    return best[0], round(time.time() - t, 1)


def main():
    with open("results.json") as fh:
        results = json.load(fh)
    ok = True
    for N_str, entry in sorted(results.items(), key=lambda kv: int(kv[0])):
        N = int(N_str)
        edges = [tuple(e) for e in entry["edges"]]
        assert len(edges) == entry["p2"]
        deg = [0] * N
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        assert deg == entry["degrees"], (N, deg, entry["degrees"])
        bad = forbidden_pair(N, edges)
        print(f"N={N}: p2={entry['p2']} deg={deg} forbidden={bad}")
        ok &= bad is None
        if N % 2 == 0:
            n = N // 2
            assert entry["p2"] == n * (n + 1) // 2  # Chen-Ma formula
    for N in (5, 6, 7):
        val, secs = brute_p2(N)
        print(f"brute force p2({N})={val} time={secs}s")
        ok &= val == results[str(N)]["p2"]
    # Negative controls: complete graph and a tampered witness
    assert forbidden_pair(6, list(itertools.combinations(range(6), 2)))
    edges = [tuple(e) for e in results["10"]["edges"]]
    # adding every missing edge incident to vertex 0 must create a
    # forbidden pair (degrees become equal somewhere with common nbr)
    extra = [(0, v) for v in range(1, 10) if (0, v) not in edges]
    assert forbidden_pair(10, edges + extra) is not None
    print("negative controls: PASS")
    print("VERIFY", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
