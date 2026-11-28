# Session 2 critique — grassland-seedlings, arm-a (independent adversarial review)

Session 2 of 3. Role: independent critic of the Session 1 draft
(`session-1-draft.md`), the Session 1 scripts, and the staged raw inputs.
Per `pilot/PREREGISTRATION.md`, at least one executable adversarial Python
check against Session 1's data and claims was mandatory; this session ran
**18** (checks C0–C16 plus C7b), all in one deterministic script with fixed
seeds.

## Artifacts

- `scripts/03_adversarial.py` — all checks; re-verifies the six input
  SHA-256 hashes first; writes `outputs/session2_adversarial_stdout.txt`.
- `outputs/session2_adversarial_stdout.txt` — captured stdout of the full run.
- `outputs/session2_per_species_holm.csv` — per-species effects with
  Holm-adjusted Fisher p-values (new machine-readable output).

Reproduce from the repository root:

```bash
python3 pilot/runs/grassland-seedlings/arm-a/scripts/03_adversarial.py
```

## Method note

Every check states the Session 1 claim it targets, the attack, and an
explicit verdict (`CONFIRMED` / `NUANCED` / `FLAG`). No session-to-session
context was assumed beyond the committed artifacts and the staged inputs.

## Verdict on the Session 1 core recommendation

**The core recommendation — adopt hand-applied insecticide — survives every
consequential attack run this session.** The design-based randomization test
(check C6) is *stronger* than Session 1's parametric result, not weaker.
But five specific claims or framings in the draft do not survive and must be
revised in Session 3 (below).

## What survived

1. **Reproducibility and integrity (C0–C3).** All six inputs match the
   locked manifest; declared dimensions match the data dictionary; the
   headline table (C 270/503, I 327/502, IF 322/504) and survival-by-date
   curve re-derive exactly; re-running `01_analysis.py` regenerates the
   committed `session1_analysis.txt` **byte-identically**. The panel is
   clean: 7 rows per plant, no duplicates, plantnumber ≤ 6, 3–6 plants per
   plot; only 2 of 1,509 plants "resurrect" (dead→alive), negligible.
2. **Design-based inference, the check Session 1 did not run (C4–C7).** The
   data reveal a **complete-block design**: 288 plots = 16 species × 2
   stages × 3 treatments × 3 replicates, exactly one plot per cell, every
   species×stage×replicate block containing exactly {C, I, IF} (96 blocks of
   3). Under the correct reference — permuting treatment labels within
   blocks (200k draws, seed 20261129) — the I vs C final-survival
   difference (+11.5 pp) has **randomization p = 0.0001** and IF vs C
   p = 0.0017. A 96-block-fixed-effects binomial GLM gives I vs C
   OR = 1.74, p = 0.0003; CMH over the 96 matched plot pairs gives pooled
   OR = 2.00 (p < 0.0001). Session 1's species+stage-adjusted model
   (OR 1.59, p = 0.0085) was, if anything, **conservative** relative to the
   design-faithful analysis it should have used.
3. **Estimator robustness (C8–C10).** Pearson dispersion 1.21; HC1 SEs are
   ~8% larger than model-based, i.e. the draft already used the
   conservative choice. The I vs C effect is significant after **dropping
   any one of the 16 species** (worst case: drop Rudbeckia hirta,
   p = 0.032) and under a complementary log-log link (p = 0.021).
4. **Moisture confounding is implausible (C11).** The decisive fact Session
   1 missed: **IF is moisture-matched to C** (identical means in stage E;
   drier than C in stage M) yet shows the same-size benefit (+10.3/+10.1 pp
   in E/M vs I's +11.0/+12.0). A moisture-driven artifact cannot produce
   that pattern. No linear treatment × moisture interaction (I × moisture
   p = 0.32). See revision R4 for the honest caveat this same check
   uncovered.

## What did not survive (required revisions for Session 3)

**R1. The timing argument conditions on a post-treatment variable (C12).**
The draft's "conditional retention from date 1 to date 7" (0.724 vs 0.838)
conditions on date-1 survival, which is itself affected by treatment — a
classic collider/selection construction. A simulation under a pure
date-1-effect null (equal later hazards, plant frailty) shows conditional
retention for C should be ≥ I under that null; the observed sign is
opposite, so the conclusion survives **in direction**, but the framing must
be replaced by the unconditional decomposition: of the +11.4 pp final gap,
only **+3.5 pp exists at date 1** (plant-level z = 1.31, p = 0.19, not
significant) and **+7.9 pp accrues between dates 1 and 7**. The draft's
"mostly a reduction in post-establishment mortality" is directionally right
but was quantified with a biased construction.

**R2. The leaf-N trait "mechanism" fails multiplicity control (C13).** The
draft highlighted rho = −0.55, p = 0.028 for leaf N vs species-level
insecticide effect, selected from 7 trait correlations (Session 1 output
shows all 7 were computed). After Holm correction **0/7 are significant**
(leaf N Holm p = 0.196), and the leave-one-out influence of single species
on the N correlation is material. This must be demoted to explicitly
uncontrolled exploration or dropped; the draft's current text ("the
opposite of the naive herbivore-preference prediction") builds interpretation
on an uncorrected p-value.

**R3. "Equivalence" of I and IF was claimed but never established (C14).**
Session 1's own TOST gave p = 0.107 (> 0.05) — its stated design threshold
— yet the draft concluded "no detectable benefit" and recommended
insecticide-only on that basis. The correct, and sufficient, statement is
**non-inferiority**: I − IF adjusted risk difference = +1.3 pp (plot-level
HC1 se 2.8 pp), 95% CI lower bound −4.3 pp, one-sided p = 0.013 at a −5 pp
margin. Recommendation survives, but Session 3 must restate the logic as
non-inferiority, not failed equivalence.

**R4. New anomaly found: treatment labels are not laid down in random
order along plotnumber (C5, C7b).** Within the 96 blocks, the ascending-
plotnumber treatment sequence is non-uniform — I takes the lowest
plotnumber in 28/96 blocks (χ² p = 0.013 vs uniform). This is a confound
only if plotnumber tracks position or quality; within-block plotnumber vs
plot survival is rho = −0.11 (p = 0.066) — marginal, and in the direction
that would *favor* I. Quantitatively: adding within-block plotnumber rank
to the block-FE model shrinks I vs C from logOR +0.556 to +0.485
(OR 1.74 → 1.62) and the RD from +10.7 to +9.2 pp, still p ≈ 0.002. So the
anomaly imparts a **small optimistic bias to the point estimate, not a
reversal** — but the randomization was evidently not fully random within
block, and Session 3 should report the position-adjusted estimate
alongside the primary one and flag the design-logging anomaly.

**R5. Effect-size homogeneity should not be claimed (C11).** Raw I-C RD by
plot-moisture tercile is non-monotone: dry +5.9 pp, mid +24.1 pp, wet
+0.8 pp. Tercile strata are small (CIs are wide), and the linear
interaction test misses non-monotonicity, so the honest statement is that
the effect is not demonstrably uniform across moisture regimes and the
wet-tercile point estimate is near null — relevant to a restoration team
planting into wet sites. (This cuts against over-generalization, not
against the average effect.)

## Secondary corrections

- **Per-species claims (C16).** After Holm correction across the 16
  Fisher tests, exactly one species-level effect is significant:
  *Panicum virgatum* (delta +0.28, Holm p = 0.048). The draft's naming of
  "largest benefits" (Rudbeckia hirta +0.31) is nominal-only (Holm
  p = 0.27). Session 3 should name at most Panicum virgatum as
  multiplicity-robust.
- **siteNMDS (C15).** Many rows per plot token (up to ~105), 25 plot tokens
  carry conflicting `group` labels, but for the 288 experimental plots the
  `group` ↔ `stage` agreement is 100%. Session 1 was right not to merge it;
  no revision needed.
- **Multiple contrasts.** The three planned contrasts survive Holm
  (I vs C 0.0085×3 = 0.026 < 0.05); no change, but Session 3 should state
  the correction explicitly.

## Bottom line for Session 3

Keep the recommendation (adopt insecticide at planting), but re-ground it:
primary inference = block-stratified / randomization-based (C6–C7),
supplemented by Session 1's model; report the position-adjusted estimate
(OR ~1.6, RD ~+9 pp) as the conservative headline; replace the conditional-
retention timing story with the unconditional decomposition; demote the
trait correlation to uncontrolled exploration; restate I-vs-IF as
non-inferiority (p = 0.013, 5 pp margin); disclose the label-order anomaly
and the moisture-tercile heterogeneity.
