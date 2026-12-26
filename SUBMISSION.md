# Submission — Erdős #816 (PARTIAL, finite)

Exact p_2(N) for N=5..14: 3,6,6,10,11,15,16,21,22,28, where p_2(N)
is the maximum number of edges in an N-vertex graph with no two
equal-degree vertices joined by a path of length 2 (Chen–Ma's
p_ell generalisation of Erdős #816, whose ell=3 case is solved by
Chen–Ma/Liu–Zeng). Even orders match Chen–Ma's p_2(2n)=n(n+1)/2;
odd orders give p_2(9)=11, p_2(11)=16, p_2(13)=22
(= n(n+1)/2+1 for N=2n+1, n=4,5,6). Extremal graphs included;
optimality by MILP (HiGHS, solver-trusted for N≥8), independently
recomputed by exhaustive search for N≤7, with negative controls.
Intended repository: erdos-816-p2-exact

## Consent and disclosure

- Submitter: David Balsa <davidbp87@gmail.com>
- Consent to publish: yes.
- This work was produced with Muse Spark 1.3 (AI) under David Balsa's
  authorisation. David authorised the work but did not personally check
  the mathematics.
- No human peer review has taken place.
- This is a finite partial result only. It does not solve the problem
  and is not prize-eligible.
