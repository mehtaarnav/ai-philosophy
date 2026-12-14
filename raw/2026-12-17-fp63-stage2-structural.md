# Stage 2 of the covariance campaign: structural identities, a proved dichotomy lemma, and the small-fugacity conjecture

Dated analysis of 2026-12-17, continuing Stage 1 (C23) on Frontier
Problem 63 (Physics Commons: "find a network on which two links of a
random forest are positively correlated"). Protocol note: the session
provides no subagent primitive, so the prescribed independent-generation
protocol (universal proof / counterexample / unconventional reduction /
adversary) was executed as four serial workstreams launched from the
problem statement only, with machine-level adversarial verification
(two or more independent exact implementations per claim) and an
explicit adversarial pass on each surviving claim. Fresh-context
independence is approximated, not literal. All arithmetic is exact
(`fractions.Fraction` or Python ints); code:
[experiments/fp63_stage2](../experiments/fp63_stage2/README.md).

## Research ledger

### Established facts entering the stage

- Setup: weighted forest measure mu(F) ∝ prod_{e in F} lambda_e on a
  graph G; Rayleigh difference R_ef = (d_e Z)(d_f Z) - Z d_{ef} Z;
  Cov(N_e, N_f) = -z_e z_f R / Z^2; deleted-graph form Z_G = A + z_e B +
  z_f C + z_e z_f D over H = G - e - f, R = BC - AD (ordinary product).
- Kahn's conjecture (R >= 0 for all graphs, weights, pairs) is the exact
  negative of the Problem-63 search: a positive covariance witness is a
  sign change of R.
- Prior-art boundaries: 2-sum preservation of the Rayleigh property is
  known for matroids (Choe-Wagner, math/0307096; Wagner, math/0602648);
  large-fugacity negativity and the transfer-current SOS form of the
  leading terms at large lambda are known (Çiçeksiz-Ravichandran,
  arXiv:2610.00549, Thms 1.4-1.5); marked pairs forming a vertex cover
  are always negative (Physics Commons solution #782, Chen).

### New verified statements (this stage)

1. **Cross-pair 2-sum factorization (machine-verified, adversarially
   probed).** For a graph 2-sum G = G1 (+2) G2 along edge g (weight
   lambda_g), with e in G1 - g and f in G2 - g:

   R_G(e, f) = R_{G1}(g, e) · R_{G2}(g, f).

   In the sum convention N = Z_e Z_f - Z Z_ef this reads
   N_G(e,f) · lambda_g^2 = N_{G1}(g,e) · N_{G2}(g,f), matching the
   Choe-Wagner matroid 2-sum formula. Verified 200/200 exact random
   trials (67 of which uniquely pin the power lambda_g^2), 40/40 on
   K4 || triangle with adversarial extreme weights
   (lambda_g in [1/1000, 1000]), and cross-only confirmed (same-part
   pairs do not factor; their expansion carries a genuine correction
   term, observed negative in exact trials while R itself stayed >= 0).
   Stage-1 ledger item "corrected 2-sum identity unverified" is hereby
   resolved: the earlier candidate N-form (single power of lambda_g) was
   wrong because N carries z_g z_e z_g z_f factors; the clean R-form
   above is the correct statement. Consequence: a minimal
   positive-covariance witness must be 2-sum-indecomposable (and, by
   the block decomposition with N = 0 across 1-sums, 2-connected).

2. **L1 connectivity identity (verified 150/150; rediscovery).** With
   H = G - e - f, mu the weighted forest measure on H, and P the
   crossing event {F forest of H : F + {e,f} cyclic while F misses both
   connections} (for vertex-disjoint e, f: F contains two vertex-disjoint
   paths pairing v-x & u-y or v-y & u-x):

   R_G(e,f) = Z_H^2 · [ mu(P) - Cov_mu(1_{u~v}, 1_{x~y}) ].

   Equivalent, by complementing, to Çiçeksiz-Ravichandran Corollary 3.3
   (their addability form P(A_e)P(A_f) - P(A_ef)); recorded as a
   consistency confirmation, not a new theorem. New empirical
   sharpening: Cov_mu(u~v, x~y) > 0 in 125/150 exact trials — connection
   events in a weighted forest measure are typically POSITIVELY
   correlated, so Kahn's conjecture is equivalent to the crossing mass
   dominating a positive quantity: mu(P) >= Cov_mu(u~v, x~y).

3. **Lemma L2 (proved; machine-checked 0 violations).** Let F' be a
   forest of H with u~v and x~y in F'; let P1, P2 be the unique u-v and
   x-y paths in F'. Then:
   - (i) if E(P1) ∩ E(P2) = ∅, the disjoint partition
     F1 = P1 ∪ (F' - (P1 ∪ P2)), F2 = P2 satisfies: u~v and x not~y in
     F1, x~y and u not~v in F2 (path uniqueness in forests);
   - (ii) if E(P1) ∩ E(P2) ≠ ∅, the intersection is a common subpath S
     (intersection of two paths in a forest is a path), u, v attach at
     opposite endpoints of S, likewise x, y, and the through-endpoint
     pairings (u-x, v-y) are vertex-disjoint: F' contains a crossing
     configuration.
   Hence every F' containing both connections either splits as required
   by the positive sectors or contains a crossing. Proof is elementary
   (half a page, path-uniqueness only); exhaustive check over all
   forests of all pairs of K5, K3,3, prism, W5, W6, the Guo 17-edge
   witness, and 75 random 5-7 vertex graphs: 0 violations.

4. **Conjecture T1 (open; strong exact evidence).** The minimum-degree
   nonzero homogeneous part of R = BC - AD is coefficientwise
   nonnegative, for every graph, pair (e, f), and hence pointwise >= 0
   at all positive weights. If true, this yields a small-fugacity
   exclusion theorem — R(lambda·w) > 0 for 0 < lambda << 1 — the exact
   complement of the known large-fugacity theorem, and would confine any
   counterexample to an intermediate fugacity window. Evidence:
   coefficientwise and pointwise checks on all 10,674 connected pairs
   n <= 5, 300 random pairs on 6-7 vertices, 91 pairs on a dense
   14-edge 8-vertex graph, and all pairs of K5, K6, K3,3, K4,4,
   Petersen, prism, cube, W5-W7, Guo17: zero violations. Leading degree
   always in {1, 2, 3} or R identically 0. Degree-1 case proved by hand
   (leading part = z_{uy} when e = (u,v), f = (v,y), edge uy present, 0
   otherwise). **Precise remaining obstacle**: at the leading degree,
   negative pair contributions (F in n00, F' in n11, F ≠ ∅) must be
   compensated with multiplicity. L2 compensates the pair (∅, F') via
   either a crossing lift (F'-F'', F'') or a sector split (F1, F2), but
   lifts collide: pairs sharing the same crossing sub-configuration map
   to the same positive pair, and the naive split lift (F ∪ F1,
   F' - F1) can fail because x~y may hold in F ∪ F1 through a combined
   path. A correct counting (or a smarter injection) is the missing
   step.

### Falsified hypotheses (exact counterexamples)

- Stage-1 candidate N-form of the 2-sum identity
  (N_G(e,f) = N_{G1}(g,e) N_{G2}(g,f) / lambda_g): false as stated;
  resolved by the z-factor bookkeeping above (the R-form is the true
  statement). The Stage-1 "hand check failure 4 vs 10 on C4" was itself
  in error; the correct hand value for the cross pair in two triangles
  2-summed to C4 is 4, matching the factorization.
- det(L + J) forest-weight identity: false (0/60; n = 3 single-edge case
  gives det = 0 against sum 1 + 2 lambda). Determinant route closed.
- Full multivariate coefficientwise nonnegativity of R: false; K4 with
  opposite edges carries the negative coefficient
  -2 z02 z03 z12 z13 (degree 4). This is why T1 is stated only for the
  leading part.
- Homogeneous-fugacity counterexample hunt: R(lambda) is coefficientwise
  nonnegative and sign-change-free for all connected n <= 5 (10,449
  pairs) and all pairs of the 11 named graphs above — no counterexample
  in the homogeneous family at these sizes; also consistent with, but
  not implied by, known results.

### Precise unresolved obstacle

The sign of R in the intermediate-fugacity, inhomogeneous regime on
2-connected, 2-sum-indecomposable cores, outside the vertex-cover class
of #782: equivalently (L1 form) whether mu(P) >= Cov_mu(u~v, x~y) can
fail. T1, if proved, would confine any witness to a bounded fugacity
window and thereby sharpen the search space, but does not resolve it.

### Strongest active direction

Prove T1 via a multiplicity-correct compensation count at the leading
degree (L2 is the load-bearing lemma); alternatively search for a T1
counterexample among graphs where the crossing sub-configurations of
minimal n11 forests overlap heavily (the collision mechanism is the only
known route to failure). Secondary: exploit the exact 2-sum factorization
to build counterexamples from smaller ones constructively rather than by
search — note however that the factorization shows witnesses cannot be
composed from non-witnesses.

## Verification summary

- 2-sum factorization: 200/200 exact + 40/40 adversarial extreme weights
  + cross-only sanity + literature consistency (Choe-Wagner).
- L1: 150/150 exact (first implementation of the crossing event was
  wrong for edge-adjacent pairs and produced 45/100 failures; corrected
  to the definitional form before any claim was recorded).
- L2: 0 violations exhaustively on named graphs and 75 random graphs.
- T1: 0 violations on ~11,000 exact pair checks (coefficientwise and
  pointwise).
- Engine: triple consistency (sector polynomial == sector evaluation ==
  brute-force covariance identity) 1500/1500 (Stage 1) reloaded.
- Adversarial disclosure: no fresh-context subagents were available; the
  four roles ran serially in one context with machine-verified
  cross-checks. The strongest claims survived an explicit adversarial
  pass targeting extreme weights, index bookkeeping, and cross-only
  scope; two candidate identities were killed by adversarial testing
  before recording (N-form 2-sum; det(L+J)).

No discovery declaration: Kahn's conjecture is untouched; the stage
contributes one resolved Stage-1 obligation (2-sum identity), one proved
structural lemma (L2), one sharpened equivalent form of the target
inequality (L1/connection form), and one evidence-backed conjecture
(T1) with its precise obstruction.
