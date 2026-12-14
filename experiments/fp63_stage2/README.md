# fp63_stage2: exact structural experiments for Frontier Problem 63 (Stage 2)

Exact (`fractions.Fraction`) scripts accompanying the Stage-2 raw note
`../../raw/2026-12-17-fp63-stage2-structural.md`. Run from this directory.

- `engine2.py` — validated exact forest-sector engine (A,B,C,D sectors of
  H = G-e-f; R = BC - AD as ordinary product; triple cross-checked against
  subset enumeration and the covariance identity, 1500/1500 in Stage 2).
- `twosum2.py` — 2-sum builder + verification of the cross-pair Rayleigh
  factorization R_G(e,f) = R_G1(g,e) * R_G2(g,f) (200/200 exact; extreme
  lambda_g adversarial pass in the raw note).
- `scan_named.py` — homogeneous R(lambda) coefficient/sign scan and
  small-fugacity leading-part scan on named graphs (K5, K6, K3,3, K4,4,
  Petersen, prism, cube, wheels, Guo 17-edge witness).
- `stress_T1.py`, `stress_T1_dense.py` — exhaustive n<=5 and dense 8-vertex
  stress tests of conjecture T1 (leading homogeneous part of R is
  coefficientwise nonnegative).
- `verify_L1.py` — exact verification of R = Z_H^2 (mu(P) - Cov(connections))
  (150/150), with connection-covariance sign statistics.
- `verify_L2.py` — exhaustive machine check of lemma L2 (crossing-or-split
  dichotomy for forests containing both connection paths).
