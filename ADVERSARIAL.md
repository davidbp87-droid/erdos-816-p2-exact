# Adversarial review — Erdős #816

Objections considered and disposition:

1. Encoding: eq[u,v] is forced to 1 if deg(u)=deg(v) (eq ≥ p[u,d]+
   p[v,d]-1 for all d) and appears only in upper-bound path
   constraints x_ua+x_av+eq[u,v] ≤ 2, so the solver never benefits
   from setting eq=1 spuriously. A feasible MILP solution therefore
   has no equal-degree pair with a common neighbour, and every such
   graph is MILP-feasible (set eq to the true equality indicator).
2. Degree ordering deg(0)≥deg(1)≥... is wlog by relabeling.
3. Path vs walk: ell=2 path u-a-v needs u≠v and a distinct; common
   neighbour formulation is exact. (For ell=5 attempts, walks were
   not substituted for paths; those attempts simply did not certify
   and are not claimed.)
4. Even orders reproduce Chen–Ma's p_2(2n)=n(n+1)/2 exactly, an
   external consistency check on the encoding.
5. Second implementation: exhaustive edge-subset branch-and-bound
   for N≤7 (no solver, definition-level test) agrees. Witnesses for
   all N checked from the definition. Optimality N≥8 solver-trusted.
6. Negative controls: complete graph K_6 and a witness with all
   missing edges at one vertex added are detected as forbidden.
