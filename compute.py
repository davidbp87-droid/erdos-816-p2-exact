#!/usr/bin/env python3
"""Exact p_2(N) for N=5..14, Erdos #816 generalisation, via MILP.

p_ell(N) (Chen-Ma) = max edges in an N-vertex graph with no two
equal-degree vertices joined by a path of length ell.  Erdos #816 is
ell=3 (solved: Chen-Ma, Liu-Zeng).  Here ell=2: Chen-Ma proved
p_2(2n)=n(n+1)/2; we compute exact values for N=5..14, including the
odd orders.  Variables: edge x_e, degree indicators p[v,d], and
eq[u,v] forced to 1 when deg(u)=deg(v); for every 2-path u-a-v,
x_ua + x_av + eq[u,v] <= 2.  Degrees are ordered nonincreasing
(relabeling symmetry).  HiGHS, mip_rel_gap=0, solver-certified
optimality.  Requires numpy, scipy.  Run: python3 compute.py
"""
import itertools
import json
import time

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

NS = list(range(5, 15))
ELL = 2


def p_ell(N, ell=ELL, timelimit=900):
    E = [(u, v) for u in range(N) for v in range(u + 1, N)]
    eidx = {e: i for i, e in enumerate(E)}
    ne = len(E)
    nv = ne + N * N + ne

    def pidx(v, d):
        return ne + v * N + d

    def qidx(u, v):
        return ne + N * N + eidx[(u, v)]

    rows, lb, ub = [], [], []
    for v in range(N):
        rows.append(([pidx(v, d) for d in range(N)], [1] * N))
        lb.append(1)
        ub.append(1)
        idx = [pidx(v, d) for d in range(N)] + \
            [eidx[tuple(sorted((v, u)))] for u in range(N) if u != v]
        rows.append((idx, list(range(N)) + [-1] * (N - 1)))
        lb.append(0)
        ub.append(0)
    for v in range(N - 1):
        idx = [pidx(v, d) for d in range(N)] + \
            [pidx(v + 1, d) for d in range(N)]
        rows.append((idx, list(range(N)) + [-d for d in range(N)]))
        lb.append(0)
        ub.append(np.inf)
    for u, v in E:
        for d in range(N):
            rows.append(([qidx(u, v), pidx(u, d), pidx(v, d)],
                         [1, -1, -1]))
            lb.append(-1)
            ub.append(np.inf)
    for path in itertools.permutations(range(N), ell + 1):
        if path[0] > path[-1]:
            continue
        idx = [eidx[tuple(sorted((a, b)))]
               for a, b in zip(path, path[1:])] + \
              [qidx(path[0], path[-1])]
        rows.append((idx, [1] * (ell + 1)))
        lb.append(-np.inf)
        ub.append(ell)
    M = lil_matrix((len(rows), nv), dtype=float)
    for i, (idx, val) in enumerate(rows):
        for j, vv in zip(idx, val):
            M[i, j] = vv
    c = np.concatenate([-np.ones(ne), np.zeros(N * N + ne)])
    t = time.time()
    r = milp(c=c, constraints=[LinearConstraint(M.tocsr(), lb, ub)],
             integrality=np.ones(nv), bounds=Bounds(0, 1),
             options={"time_limit": timelimit, "mip_rel_gap": 0})
    dt = time.time() - t
    assert r.status == 0, (N, r.message)
    edges = [list(E[i]) for i in range(ne) if r.x[i] > 0.5]
    deg = [0] * N
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    print(f"p2({N})={len(edges)} deg={deg} time={dt:.1f}s", flush=True)
    return {"N": N, "p2": len(edges), "degrees": deg, "edges": edges,
            "seconds": round(dt, 1)}


def main():
    results = {str(N): p_ell(N) for N in NS}
    with open("results.json", "w") as fh:
        json.dump(results, fh, indent=1)
    print("p2(5..14) =", [results[str(N)]["p2"] for N in NS])


if __name__ == "__main__":
    main()
