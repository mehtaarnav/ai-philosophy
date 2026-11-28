# Final report — grassland-seedlings, arm-a (Session 3 of 3)

Session 3 task per `pilot/PREREGISTRATION.md`: read the inputs, the Session 1
draft, and the Session 2 critique; revise the analysis, verify the scripts,
reconcile the two sessions, and commit `final-report.md`. This session (a)
reproduced every committed analysis byte-for-byte, (b) independently audited
the statistical assumptions of **both** sessions — including the critic's own
claims, (c) corrected errors found in the critic, and (d) delivers the final
decision below. All checks are executable and deterministic:
`scripts/04_session3_reconciliation.py` (fixed seed 20261130; stdout captured
in `outputs/session3_reconciliation.txt`).

## Question

From `BRIEF.md`: should the restoration team hand-apply insecticide to
seedlings at planting to improve first-season establishment?

## Decision

**Adopt hand-applied insecticide at planting. Do not add fungicide.**

Insecticide alone raises first-season establishment by roughly +9 to +11
percentage points (risk-difference scale) or OR ≈ 1.6–1.7 (odds-ratio scale);
the most design-faithful analyses put the estimate at the upper end and the
most conservative (position-adjusted) estimate at the lower end, and every
surviving specification is statistically significant. Insecticide-only is
statistically non-inferior to insecticide+fungicide at a 5 pp margin
(one-sided p = 0.013), so the cheaper treatment is better supported. This is
the same bottom line as Sessions 1 and 2, now on a re-grounded, corrected
inferential footing.

## Reproduction and integrity (verified this session)

- All six staged inputs match the locked SHA-256 manifest (T0a).
- `01_analysis.py` and `03_adversarial.py` regenerate the committed Session 1
  and Session 2 outputs **byte-identically** (T0b; independent re-execution
  from a clean checkout).
- Panel structure confirmed: 1,509 plants, 3–6 per plot, exactly 7 census rows
  per plant, no duplicates; 2 of 1,509 plants "resurrect" (dead→alive);
  excluding them moves the I−C risk difference by 0.1 pp (+11.5 → +11.4 pp) —
  immaterial (T9).
- Species × treatment plant allocation is equal (36/36/36) except in species
  averaging fewer than 6 plants/plot (Boucu 4.9, Liaas 3.9), exactly as the
  Session 1 draft stated (T9).

## Design reconstruction (assumption behind all inference)

288 plots = 16 species × 2 successional stages × 3 treatments × 3 replicates,
one plot per cell; every species × stage × replicate block contains exactly
{C, I, IF} — a **complete-block design with 96 blocks of 3 plots** (C4, T1).
The plot is the experimental unit; plants and census rows are nested. Session
1's species+stage-adjusted model did not exploit the blocking; the
design-faithful analyses below are stronger, not weaker.

## Final inferential basis for I vs C

Headline table (final census, date 7): C 270/503 = 53.7%, I 327/502 = 65.1%,
IF 322/504 = 63.9%; raw I−C gap +11.5 pp.

1. **Randomization test** (permute treatment labels within the 96 blocks;
   plant-level statistic): p = 0.0001 for I vs C, 0.0017 for IF vs C
   (Session 2, 200k draws). Independently re-run this session with a
   different seed and 500k draws: p = 0.00010 and 0.00159 — stable (T2).
2. **Within-block sign test** (new in Session 3): the treated plot beats the
   control plot in 47 of 68 discordant blocks for I vs C (28 ties; exact
   p = 0.0022) and 43/62 for IF vs C (34 ties; p = 0.0032) (T1).
3. **Block-stratified models**: 96-block fixed-effects binomial GLM
   I vs C logOR +0.556, OR 1.74, p = 0.0003; CMH over 96 matched plot pairs
   pooled OR = 2.00, p ≈ 1e-5 (C7, T5).
4. **Position-adjusted (conservative) estimate** — see the anomaly below:
   block FE + within-block plotnumber rank: logOR +0.485, OR 1.62,
   p = 0.0021; risk difference +9.2 pp (se 2.9 pp, p = 0.0012) (C7b, T5).
5. **Session 1's adjusted plot-level GLM** (species+stage+covariates, HC1):
   OR 1.59 [1.12, 2.23], p = 0.0085; RD +8.9 pp. Holm-corrected across the
   three planned contrasts (RD scale): I vs C 0.0051 → 0.0154, IF vs C
   0.0141 → 0.0281, I vs IF 0.645 (T10) — the primary contrast survives
   multiplicity correction.
6. **Robustness**: significant after dropping any one of the 16 species
   (worst: drop Rudbeckia hirta, p = 0.032); under complementary log-log link
   (p = 0.021); GEE plant-level with plot exchangeable correlation OR = 1.94
   (Session 1) and 1.80 under a clean re-specification (T10). Pearson
   dispersion 1.21; HC1 SEs ~8% larger than model-based, i.e. the
   conservative choice was used (C8).

Assumption checks supporting these: complete panel, no dropout, negligible
resurrections (C3, T9); block structure exact (C4, T1); permutation p-values
seed-stable (T2); HC1-vs-model SE comparison (C8); jackknife (C9); link
sensitivity (C10).

## Timing of the effect (corrected framing)

Session 1's "conditional retention from date 1 to 7" construction conditions
on a post-treatment variable (collider); Session 2 correctly replaced it with
the unconditional decomposition, which reproduces exactly (T7): of the +11.5
pp final gap, **+3.5 pp exists at date 1** (plant-level z = 1.31, p = 0.19 —
not significant) and **+7.9 pp accrues between dates 1 and 7**. Session 2
also argued the collider bias runs *against* the conclusion via a simulation.
Session 3 correction: that simulation was uninformative (its committed output
shows C−I = −0.000; replay gives +0.0009, i.e. Monte-Carlo noise — the
parameterized frailty effect was too weak to move the composition). The
directional claim is nevertheless **provable analytically**: if treatment
raises every plant's date-1 survival probability by a constant while frailty
lowers both date-1 and later survival, the likelihood ratio of the treated
survivor pool is monotone in frailty, so treated date-1 survivors are
frailer on average and their conditional retention is lower. A corrected
simulation with an adequate frailty gradient confirms the sign (+0.004).
The timing conclusion stands: the effect is predominantly reduced
post-establishment mortality, not a one-time transplant-shock effect.

## The I vs IF contrast: non-inferiority, not equivalence

Session 1's TOST for equivalence at a 5 pp margin gave p = 0.107 —
equivalence was never established; Session 2 correctly reframed. Verified
numbers: I−IF adjusted risk difference = +1.3 pp (plot-level HC1 se 2.8 pp),
95% CI [−4.3, +6.9] pp, one-sided non-inferiority p = 0.013 at the −5 pp
margin (C14). Decision-relevant statement: insecticide-only is non-inferior
to insecticide+fungicide; any true fungicide benefit larger than 4.3 pp in
IF's favor is excluded.

## Treatment-label position anomaly (corrected — critic error found)

Session 2's C5 flagged that treatment labels are laid down along `plotnumber`
non-uniformly within blocks, reporting "I takes the lowest plotnumber in
28/96 blocks". **Session 3 correction: 28 is the count of the single order
(I, IF, C); the true I-first count is 45/96** (orders (I,IF,C)=28 and
(I,C,IF)=17), against 32 expected — exact binomial p = 0.004 — and C takes
the *highest* position in 46/96. The overall order anomaly (χ² = 14.5, 5 df,
p = 0.013; exact multinomial MC p = 0.013) is thus ~2× stronger than the
critic reported, and unambiguously I-favoring given the negative
within-block position–survival gradient (rho = −0.11, p = 0.066). The
quantitative impact reproduces (C7b, T5): adjusting for within-block
position shrinks I−C from logOR +0.556 (OR 1.74) to +0.485 (OR 1.62) and the
RD from +10.7 to +9.2 pp, still p ≈ 0.002. **The position-adjusted estimate
(OR 1.62, RD +9.2 pp) is the conservative headline**; the anomaly imparts a
small optimistic bias, not a reversal. The randomization was evidently not
fully random within blocks (a rotating layout with a phase bias is
consistent with the order counts); this is a design-logging anomaly that
should be disclosed in any write-up of the underlying experiment.

## Moisture: confounding implausible, heterogeneity unresolved

- Imbalance: I plots are wetter (6.19 vs 5.84; F = 4.49, p = 0.012;
  within-stage E +0.39, Welch p = 0.034; M +0.30, p = 0.31). But **IF is
  moisture-matched to C** (identical means in stage E; drier in M) yet shows
  the same-size benefit (+10.1/+12.0 pp in E/M) — a moisture artifact cannot
  produce that pattern; no linear treatment × moisture interaction
  (p = 0.32) (C11).
- Raw I−C RD by moisture tercile is non-monotone: dry +5.9 pp [−5.1, +16.9],
  mid +24.1 pp [+14.1, +34.1], wet +0.8 pp [−9.6, +11.3]. Session 3 addition:
  the HC1-robust interaction test is not significant (Wald χ²(4) = 5.82,
  p = 0.213; model-based LRT marginal at p = 0.022) (T8). **Status: the
  average effect is established; uniformity across moisture regimes is
  unresolved.** The near-null wet-tercile point estimate is a genuine
  uncertainty for teams planting into wet sites, not a demonstrated
  exception.

## Per-species and trait claims (corrected — shared sign-flip error found)

- Per-species I−C deltas: positive in 12/16 species (median +0.14, sign test
  p = 0.077). After Holm correction across 16 Fisher tests, exactly **one**
  species-level effect is multiplicity-robust: *Panicum virgatum*
  (delta +0.28, Holm p = 0.048) (C16, T11). Rudbeckia hirta's larger raw
  delta (+0.31) is nominal only (Holm p = 0.27).
- **Sign-flip error, present in Session 1 and inherited and re-affirmed by
  the critic (C13)**: `per_species_effects.csv`'s `logOR` column encodes
  OR(C vs I), not OR(I vs C) — `01_analysis.py` builds the Fisher table with
  the control row first and takes `log(orr)` as-is, so every value is
  negated (e.g., Panicum: stored −2.73, correct +2.73). Consequences:
  - Session 1's "the insecticide benefit correlates *negatively* with leaf N
    (rho = −0.55), the *opposite* of the naive herbivore-preference
    prediction" is reversed: with correctly oriented logOR, rho(N) = **+0.55**
    (raw p = 0.028), i.e. the nominal direction *matches* the naive
    prediction (high-N species gain more from insecticide). SLA similarly
    flips to +0.48, height to −0.46.
  - The multiplicity conclusion is unchanged: **0/7 trait correlations
    survive Holm** (N: Holm p = 0.196), so no trait mechanism is established
    — but the corrected hypothesis-generating direction is the *predicted*
    one, which is the version Session 3 records.
  - Session 2's added claim that single-species leave-one-out influence on
    the N correlation is "material" is itself **overstated**: dropping any
    one species leaves |rho| ≥ 0.49 (T6).
- A corrected, clearly oriented machine-readable table is committed:
  `outputs/session3_per_species_logOR_corrected.csv`.

## Community covariates

The raw plot-level awMPD–survival association (rho = −0.45, p ≈ 1e-15) is a
species-composition effect: 88.6% of awMPD variance is between species and
the within-species (residualized) association is null (rho = +0.07, p = 0.22).
No independent diversity benefit is detectable. Session 1's treatment of this
was correct and unchanged (verified this session).

## Session 1 GEE specification (new Session 3 finding)

The committed Session 1 run emits a `SingularMatrixWarning`. Root cause
identified: the GEE formula used the **species-level** trait `height`
(constant within species) alongside species fixed effects — rank 19 of 20
columns. The treatment coefficient is still identified, but the clean
re-specification (plot-level `heightinitial`) is full-rank and gives
OR = 1.80, p = 0.0008, confirming the reported sensitivity (T10).

## Supported conclusions (multiplicity-controlled)

1. Hand-applied insecticide at planting improves first-season establishment
   (+9 to +11 pp; OR 1.6–1.7). Supported by design-based randomization
   inference, block-stratified models, a 96-block sign test, and Session 1's
   adjusted model; robust to species jackknife, link choice, position
   adjustment, and resurrection rows.
2. Insecticide+fungicide also improves establishment vs control, and
   insecticide-only is non-inferior to it at a 5 pp margin (p = 0.013); no
   detectable fungicide benefit over insecticide alone.
3. The effect accrues predominantly after the first census (+3.5 pp at
   date 1, n.s., +7.9 pp later).
4. *Panicum virgatum* shows the only multiplicity-robust species-level
   benefit (Holm p = 0.048).
5. Both functional groups and both successional stages show positive
   effects (no detectable interaction).

## Unresolved mechanisms and questions

1. **Trait dependence** — the (corrected) nominal leaf-N/SLA pattern matches
   the naive herbivore-preference prediction but does not survive Holm
   correction across 7 traits; 16 species is too few. Unresolved.
2. **Moisture heterogeneity** — non-monotone tercile pattern, robust test
   n.s.; performance in wet sites genuinely uncertain. Unresolved.
3. **Biological mechanism** — reduced post-planting mortality is established
   *phenomenologically*; whether it is herbivory, pathogen pressure, or
   something else cannot be determined from the staged files (no herbivore
   or damage measurements).
4. **Exact size of any fungicide contribution** — the non-inferiority CI
   still allows IF to be up to ~4 pp better; a decision to add fungicide on
   other grounds is not excluded by these data.
5. **Within-block position effect** — plotnumber tracks outcome weakly
   (rho = −0.11, p = 0.066); whether it reflects spatial position, soil
   gradient, or planting order cannot be determined without layout data.

## Limitations

- One site system, one season; no replicate sites or years.
- Treatment assignment within blocks was not uniformly randomized along
  plotnumber (45/96 I-first; p = 0.004); the position-adjusted estimate is
  conservative but the possibility of residual within-block quality
  confounding cannot be excluded.
- No cost, labor, or chemical-exposure data in the staged files; the
  "worth adopting" judgment is on effectiveness only.
- No spatial coordinates; clustering of mortality across neighboring plots
  of different blocks cannot be tested (inference assumes between-block
  independence).
- `siteNMDS.csv` is many-rows-per-plot (up to ~105) with 25 plot tokens
  carrying conflicting group labels, but agrees 100% with `stage` for the
  288 experimental plots; it was correctly not merged at plant level (C15).
- The date-1 `survived` measurement cannot be distinguished from
  planting-quality effects with the staged data (Session 1's open question
  #2 remains open), though the large post-date-1 accrual does not depend on
  its interpretation.
- The three-census panel analysis here is deliberately simple; no
  formal survival-model (hazard) analysis was preregistered.

## Additional evidence required to change or refine the decision

1. Cost/effort data for the insecticide treatment vs the value of a ~9 pp
   establishment gain (Session 1's open question #5 — still unmet).
2. Plot layout (spatial coordinates) and block-assignment records, to rule
   out position/quality confounding and quantify the label-order anomaly.
3. Direct herbivore-pressure or damage measurements, to identify the
   mechanism and test the (corrected) leaf-N preference hypothesis with
   proper power.
4. Multi-site/multi-season replication, with a moisture-stratified design if
   planting wet sites, to resolve the tercile heterogeneity.
5. A fungicide-only arm, to decompose the I/IF contrast if fungicide cost is
   material to the decision.

## Resource accounting (verified against GitHub Actions)

Per `pilot/PREREGISTRATION.md`, arm-a caps for this case: 11 commits, 12 CI
runs. Verified with `gh run list --branch pilot/grassland-seedlings/arm-a`
before this session's push: **2 commits (Sessions 1–2) and 4 CI runs** (2
workflows × 2 pushes, all successful). This session adds 1 commit and 2 CI
runs (Reproduction + ARENA handoff), bringing cumulative totals to
**3/11 commits and 6/12 CI runs**.

## Artifacts

- `scripts/01_analysis.py`, `scripts/02_supplementary.py` — Session 1 (verified).
- `scripts/03_adversarial.py` — Session 2 critique (verified; one count error
  and one inherited sign-flip documented above).
- `scripts/04_session3_reconciliation.py` — Session 3 verification suite
  (T0–T11), deterministic, fixed seed.
- `outputs/session3_reconciliation.txt` — captured stdout of T0–T11.
- `outputs/session3_per_species_logOR_corrected.csv` — per-species effects
  with correctly oriented logOR.
- `session-1-draft.md`, `session-2-critique.md` — prior session artifacts
  (preserved unmodified; corrections recorded here).
