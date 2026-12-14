# Stage 1 of the calibrated covariance campaign: exact DP engine and full verification of the Guo (2026) connected-spanning-subgraph witness

Dated analysis of 2026-12-14, executed in the arboreal-gas-correlation
campaign. Not a historical transcript. Code: `stage1/` directory of
`mehtaarnav/arboreal-gas-correlation`, branch
`vibe/stage1-guo-calibration-cf3758`, commit `511a9dc` (push blocked at
session scope; hash recorded here as provenance). All arithmetic is exact
(`fractions.Fraction`) unless stated.

## Motivation and scope

A 960,000-mutation unscoped evolutionary search for a forest
negative-covariance counterexample (Physics Commons Frontier Problem 63
direction) plateaued at S = 0.99999766 with two diagnosed structural flaws:
4-terminal gluing forces a 4-vertex separator (excluding 3-connected
non-planar cores), and weight-contrast blowup makes 1 − S = O(1/C) → 0
without a sign flip. The pivot prescribes a calibrated 3-stage pipeline.
Stage 1 (this note): build exact frontier/pathwidth DP evaluators for
weighted forests and weighted connected spanning subgraphs on general
graphs, and verify the engine finds and certifies the known
connected-spanning-subgraph counterexample of Guo.

Source: S42 (Guo, Hexagon preprint 2611.01368v1, 2026; AI-generated per its
provenance note, which motivated independent exact verification).

## Engine and calibration

- Exact partition-frontier DP (`engine.py`): vertex-elimination order with
  canonical block-partition states and a closed-component acceptance flag
  for the connected measure; mask dimension tracks marked/forced edges;
  weights may be int, `Fraction` or float; both forest and connected
  spanning-subgraph measures.
- Calibration suite (`calibrate.py`), all passing:
  1. DP equals 2^m brute-force enumeration on 60 random small graphs for
     both measures (exact equality).
  2. Planar duality identity, 8 exact rational checks on stacked planar
     graphs: forests of G correspond to connected spanning subgraphs of G*
     with weights 1/w, with equal covariance. Covariance sign is preserved
     by planar duality in both directions.
  3. Triangle hand value Z=4, Ze=Zf=3, Zef=2, N=−1.
  4. Exhaustive K5/K33 subdivision detector: finds subdivisions in K33/K5,
     clean on stacked planar graphs.
- Debugging record (each found by exact cross-check against brute force,
  not by inspection): edge bucketing at min(pos[u],pos[v]); same-block edge
  handling; edge endpoint confusion at forget steps; readout of Z, Ze, Zf,
  Zef over masks; brute-force connected acceptance (cycles allowed);
  block-vs-bit union in the screener.

## Witness verified (Guo Theorem 1.2)

Graph G: 8 vertices, 17 edges, rank 7. U={u1,u2,u3}, W={w1,w2,w3}, apexes
x, y; background H = 9 core edges uiwj + spokes xu1,xu2,xu3,yw1,yw2,yw3;
marked e = u1u2, f = xy. Two-level weights: lambda on {9 core edges, xu3,
e}, lambda^2 on {xu1,xu2,yw1,yw2,yw3,f}.

- 3-connected: yes. Non-planar: yes, K5 subdivision with branch vertices
  {u1,u2,u3,w1,w2} (exhaustive subdivision search). Rank 7.
- Exact Cov(connected measure, lambda=1/100, gamma_e=lambda,
  gamma_f=lambda^2) = 9.438685544466865e-10; the paper prints
  9.438685544466864e-10 (double rounding of the same rational).
- Random-cluster q = lambda^4, same weights: exact Cov =
  9.217468414162535e-10, matching the paper's Theorem 1.1 constant to all
  printed digits.
- Sector polynomials with unit marks: C0 = 243·lambda^8,
  Ce = 162·lambda^7, Cf = 81·lambda^6, Cef = 54·lambda^5 (all four match
  the paper's leading terms); [lambda^13]=[lambda^14]=[lambda^15]=0;
  [lambda^16] = −612, obtained twice (polynomial-coefficient DP and a
  brute-force sector table over all 2^17 subgraphs).
- Verified decomposition of [lambda^16] by combined cycle rank r1+r2 of the
  contributing sector pairs: rank 0 (tree pairs) 0; rank 1 (unicyclic
  pairs) −453330+452034 = −1296; rank 2 (bicyclic pairs)
  −194481+16074+179091 = +684; rank >= 3 contributes 0. Total −1296+684 =
  −612, matching the paper's Section 3 split.
- Sign map (N = Zef·Z − Ze·Zf, sign independent of mark weights): N > 0 for
  lambda in {1/1000, 1/500, 1/200, 1/100, 1/75}, N < 0 at {1/50, 1/25}. The
  paper proves lambda <= 1/100; exact evaluation extends the positive
  region, with the sign flip inside (1/75, 1/50).

## Conventions reconciled (a recorded correction of our own instrument)

An intermediate discrepancy (Cov 8.665e-16 vs paper 9.4387e-10) was a bug in
our sector wrapper, not a paper error: the DP's `all_sums` returns
mark-inclusive sums, so Cov = (Zef·Z − Ze·Zf)/Z^2 directly and the
gamma_e·gamma_f prefactor must not be applied again. After the fix, DP,
brute force and the paper agree exactly. Recorded because the same
prefactor confusion is a live hazard for Stages 2–3.

## Mechanism (why circuits/cocircuits break Rayleigh here)

Verified: the tree-sector contribution to [lambda^16] is exactly 0 and
degrees 13–15 vanish identically (the u1<->u2 involution reverses e's
endpoint structure while fixing f's endpoints, cancelling the leading
transfer-current terms); the sign is decided by cyclic pairs at lambda^16,
where unicyclic pairs (−1296) dominate bicyclic pairs (+684). Interpretation
(stated as such): the K3,3 core makes the relevant matroid
cographic-but-not-graphic, so the planar-duality cancellation that protects
planar graphs (verified exactly in the calibration suite) has no counterpart
here — consistent with the counterexample requiring non-planarity.

## Discovery demo (engine FINDS the witness)

Given only the topology and the two-level weight family (not the
assignment), an exhaustive scan of all 2^15 = 32768 level assignments at
lambda = 1/100 (exact DP, 5 cores, 32.1 s) found **exactly one** assignment
with positive covariance: the Guo assignment itself. Zero false positives;
its sign map across lambda matches the table above.

Contrast (recorded negative evidence): unscoped random search over
3-connected non-planar graphs with 17–20 edges and 4 weight patterns gave
0 positives in 100 configurations (best ≈ −1e-8); unscoped integer
log-weight hill climbing on 9 graphs always converged to corr = −0.000000,
the degenerate weight-contrast boundary predicted by the pivot diagnosis.

## Status

- Stage 1 complete: the engine is calibrated against a known positive-
  covariance witness, with mechanism-level agreement.
- Not claimed: any progress on the forest conjecture itself (Problem 63),
  any new theorem, any Lean formalization, any significance beyond
  instrument calibration. The witness is Guo's; the verification,
  the [lambda^16] rank decomposition, the extended sign region
  (lambda = 1/75 positive) and the uniqueness-of-assignment scan are this
  session's independent checks.
- Next (pending report acceptance): Stage 2 planar spanning-set search
  (expected to fail; falsification value via the dual identity), Stage 3
  H2/Newton-polytope attack on non-planar forests.
- Prior-art note for Stage 2/3 expectations: the preprint's final section
  (per its abstract-page summary) states that under the unrooted forest
  scaling the marked edges of this same G are strictly negatively
  correlated, and explains why neither limit arguments nor matroid duality
  convert its counterexamples into a graph-forest counterexample. This is
  consistent with the Stage 2 falsification-first design and the planar
  dual-identity protection verified in the calibration suite.
