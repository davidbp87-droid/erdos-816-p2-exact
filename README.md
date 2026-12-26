# Erdős #816 — exact p_2(N) for N≤14 (finite partial)

Erdős #816 (Erdős–Hajnal): every graph on 2n+1 vertices with
n^2+n+1 edges contains two equal-degree vertices joined by a path of
length 3. Chen–Ma (2025) proved the sharp form for n≥600 and
Liu–Zeng for all n≥2: p_3(2n+1)=n^2+n, uniquely K_{n,n+1}, where
p_ell(N) is the maximum number of edges in an N-vertex graph with no
two equal-degree vertices joined by a path of length ell (Chen–Ma's
generalisation). This package computes exact p_2(N) for small N only;
the ell=3 problem itself is already solved and nothing about it is
claimed here.

## Result (exact, computer-assisted)

  N     : 5 6 7  8  9 10 11 12 13 14
  p_2(N): 3 6 6 10 11 15 16 21 22 28

Even orders agree with Chen–Ma's formula p_2(2n)=n(n+1)/2
(6,10,15,21,28), a consistency check. Odd orders p_2(2n+1) for
n=2..6 are 3,6,11,16,22; in particular p_2(2n+1)=n(n+1)/2+1 for
n=4,5,6, while n=2,3 fall one below that formula. Extremal graphs
and degree sequences are in `results.json` (degrees come in equal
pairs, e.g. 6,6,5,5,4,4,3,3,2,2,2,1,1 at N=13).

Method: MILP (HiGHS via scipy.optimize.milp, mip_rel_gap=0,
solver-certified optimality) with edge variables, degree indicators,
equal-degree indicators, and one constraint per 2-path; degrees
ordered nonincreasing by relabeling. Witnesses are checked directly
from the definition in `verify.py`, which also recomputes p_2(N) for
N≤7 by exhaustive branch-and-bound with no solver, and includes
negative controls. Optimality for N≥8 is solver-trusted.

Attempts at p_5(2n+1) for small n (below Liu–Zeng's n≥11 threshold)
did not certify optimality in budget with either CEGAR or all-paths
MILP formulations and are not claimed.

## Novelty / prior work

Checked 2026-12-26: no Erdős Problem a Day submission and no
December 2026 Zenodo/DataCite claim for #816 located (December 2026
Lean formalisations of Chen–Ma declared); no OEIS sequence for
p_2(N) located by description or values (hence no b-file/Links
values found to duplicate). Prior work declared: Chen–Ma (2025,
arXiv:2503.19569) ell=3 large n, p_1 asymptotics, p_2(2n)=n(n+1)/2;
Liu–Zeng ell=3 all n and ell=5 for n≥11; Zhao–Wang–Lu odd ell≥7
large n; Attwa et al. density version; Chen–Liu–Zeng even ell large
n (half graph). No exact odd-order p_2 values were located in these
sources. Negative searches are not a priority proof.

## Reproduce

  python3 compute.py    # MILP p_2(5..14); writes results.json
  python3 verify.py     # witness check + brute force N<=7 + controls

Requires Python 3, numpy, scipy (HiGHS) for compute.py; verify.py is
standard library only.
