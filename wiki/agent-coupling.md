# Agent identity, mixtures and coupling of verification

The 2026-11-28 audit studies explicitly allowed sampling architectures. For finite H and p, the persistent expectation is sum_i p_i H_ii; independent resampling gives p^T H p. The difference is sum_(i<j) p_i p_j (H_ij+H_ji-H_ii-H_jj). The defect coefficients vanish iff every mixture agrees. Maximum absolute discrepancy is bounded below by Dmax/4 and above by Dmax(1-1/n)/2, sharp. See [C08](claims.md#c08), [raw notes](../raw/2026-11-28-verification-coupling-notes.md).

Affine signed inequalities can be audited by two LPs with sparse witnesses of support <=m+1. Independent two-draw polynomial objectives can encode clique (Motzkin–Straus). These are facts about parameterization and permissible interventions, not intrinsic properties of agent identity. A single persistent random seed can simulate multiple draws. The earlier philosophical interpretation is superseded.

The real Corral data calculation shows a sampling sensitivity: configuration-level variance changes resampled repeatability. It is not evidence of persistent internal memory or scientific understanding. See [scientific cases](scientific-cases.md).

The sparsification result for multiple quadratic objectives is an unformalized analytical claim; comparison with polynomial optimization and approximate Carathéodory remains incomplete. Do not label it novel.

Related: [counterfactual coherence](counterfactual-coherence.md), [verification and specification](verification-and-specification.md), [contradictions](contradictions.md).
