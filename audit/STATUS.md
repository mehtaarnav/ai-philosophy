# Verification and correction ledger

## Evidence policy

- Historical: an archived assertion, not independently verified.
- Reproduced: a newly executed finite or numerical check with explicit scope.
- Formal proof candidate: Lean source exists; build status must be established separately.
- Refuted or corrected: state exact discrepancy rather than altering original history.

## Reproduced checks

| Check | Cases | Result | Scope |
|---|---:|---|---|
| II-two-bit-equilibrium | 6561 | PASS | All ternary utility tables, integer additive tilts -4..4; tests two-bit claim only. |
| IV-parity-risk | 161 | PASS | All distributions with denominator 8 on F2^2; average includes zero mask; ratios 0.4, 0.5 |
| VII-public-fingerprints | 44 | PASS | Projection archive; explicit collision attack. Does not prove arbitrary adaptive secrecy theorem. |
| X-detection | 704 | PASS | 64 matrices, 512 null and 192 alternative outcomes; false positive 1/2, false negative 0, identical (archive,Z) laws for three nonzero hypotheses. |
| XII-interval-quotient | 20 | PASS | Equally spaced midpoints on [0,1], quotient distance between endpoints; general metric theorem not checked. |
| XIV-polynomial-hit-count | 3078 | PASS | Combinatorial miss probability for d exceptional points; assumes polynomial zero-set bound and feasible perturbation. |
| XV-reference-distance | 59925 | PASS | Exhaustive nonzero sensitivity rows, s<=3, m<=5, t<=2; exact disjoint Hamming balls. |
| XV-nonadaptive-design | 9 | PASS | Exact multiplicity enumeration s=2,3 t=0..3; s=4,t=0; remaining s=4 values not reproduced. |
| XVI-affine-minimax | 15336 | PASS | Exact finite world counts and uniform-prior Bayes risk, 18 configurations; rank recurrence checked. |
| XVII-balanced-pathways | 136 | PASS | All positive compositions n<=16; maximizer balanced. Not a check of mixing theorem. |
| XVIII-first-signal | 36 | PASS | Exhaustive query coverage cardinalities; confirms first-signal bound's counting argument, not full adaptive identification. |
| XIX-weighted-minimax | 126 | PASS | Independent memoized minimax over all informative prefix queries; 5318325 nonterminal decision states. |
| normative-switch | 1 | PASS | Both proper-score value functions improve in expectation; pointwise minimum decreases. |
| posterior-garbling | 10 | PASS | C is contracted A/B posterior mixture, dominated by mixture but not individually by A or B. |
| pressure-absorption | 4 | PASS | Checks algebraic exponents only, conditional on stated localized PDE inequalities. |
| fourier-truncation | 16785408 | PASS | Numerical stable algebraic conjugate evaluation; max absolute error vs archived rounded values 4.5548832439124e-7. Does not prove endpoint divergence. |

## Numerical audit of Phase XVI

The old chart values and recomputed rank recurrence are stored separately. The recurrence is r_j(d)->r_(j+1)(d) with stay probability 2^(d-r), increase otherwise; the Bayes risk is half of 1 minus expected 2^(d-r). Historical chart numbers must not be silently overwritten. Comparison:

| k-r | Archived r=4 | Recomputed r=4 | Archived r=8 | Recomputed r=8 | Archived r=16 | Recomputed r=16 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 29.972 | 29.972076 | 30.483 | 30.483001 | 30.516 | 30.515947 |
| 1 | 18.776 | 18.776178 | 19.441 | 19.440760 | 19.484 | 19.483756 |
| 3 | 5.546 | 5.546392 | 5.851 | 5.851224 | 5.871 | 5.871314 |
| 6 | 0.727 | 0.727430 | 0.772 | 0.772189 | 0.775 | 0.775159 |
| 7 | 0.365 | 0.364961 | 0.388 | 0.387594 | 0.389 | 0.389096 |

The computations use finite exhaustive cases or double-precision arithmetic as specified. Case counts overlap across checks; do not aggregate them into a count of theorems verified. Full proofs of Phases V–XI, XIII–XIV, XVII–XIX and analytic PDE claims remain outstanding where not explicitly reproduced. The preceding source archive contains unreviewed claims and is immutable. No original execution scripts were recovered.

## Observed formal verification

See [Lean verification](lean-verification.md) for the ten successfully compiled statements, their axiom dependencies, and the successful CI run. This supersedes the earlier provisional proof-candidate status for those exact statements only.

## Additional independent reproduction

`experiments/independent.py` adds exact rational checks of parity risk, full-sample parity identification, finite partition contraction, symmetric measurement ratio, adaptive reference design, and instrument-first decision trees. Its execution status is recorded in GitHub Actions; historical results remain unchanged if a reproduction differs.
