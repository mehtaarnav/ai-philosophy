# Session 2 critique — maize-sterilization, arm-a (independent critic)

- Campaign branch: `pilot/maize-sterilization/arm-a` at Session 1 head
  `364bea7`; this session adds the required executable adversarial check,
  its captured stdout, and this critique.
- Role: independent critic per `pilot/PREREGISTRATION.md` (arm-a, Session 2).
  Fresh session; no Session 1 context carried over beyond the committed
  artifacts and the staged inputs.
- No-lookup rule respected: no source datasets, papers, or repositories were
  consulted; no network was used at all (standard library + `openpyxl` only).
- Input integrity re-verified from scratch: all four staged files match the
  preregistration SHA-256 manifest (CHECK 0 in `critique/checks_stdout.txt`).

## Artifacts committed this session

- `critique/adversarial_checks.py` — 11 adversarial check groups, built
  independently of Session 1's code: label-agnostic full-surface grid scan of
  the raw workbooks (no label-guided parsing), exact rational Fisher
  arithmetic (`fractions`/`math.comb`, not log-gamma floats), plate-level
  exact permutation, CMH, and a seeded plate-level cluster bootstrap.
- `critique/checks_stdout.txt` — captured stdout of one full run; byte-identical
  on re-run (deterministic; the bootstrap is seeded 20261128, 20000 resamples).
- 42 automated checks executed, **0 failures** (see VERDICT block).

## What survives adversarial scrutiny (verified, not merely re-read)

1. **Extraction.** An independent, label-agnostic scan of every 0/1 grid in
   both workbooks reproduces Session 1's `data/exp{1,2}_wells.csv`
   **well-by-well with 0 mismatches** (2016 + 672 records). Grid counts,
   6-row shapes, column alignment (data strictly in C..N; cols B and O clean),
   and the 1..6 headers of all 14 Exp2 blocks all check out. No grid cell is
   dropped or double-counted; the extended used-range of `Experiment_2.xlsx`
   (rows 99–975, cols P–Z) is formatting residue with zero content.
2. **Arithmetic.** Every count in the Session 1 draft tables (14 per-cell, 6
   pooled, all Exp2 aggregates) and all 18 Fisher p-values, risk differences,
   and Newcombe intervals in `output/tests_exp1.txt` reproduce under the
   independent rational-arithmetic implementation.
3. **Specific claims verified:** "5 wells both germinated and contaminated";
   GH21/22 has only B73 and B73×Mo17 blocks; max per-plate spread 11/24 with
   no cell ≥ 12 (extended here to germination: max spread 7/24 — Session 1
   checked fungal only); weak dominance of Pre Soak per genotype.
4. **Text encoding.** All 672 Exp2 grid cells are exact text `'0'`/`'1'` with
   no whitespace or coercion anomalies. (The column-number headers are
   numeric 1.0–6.0, contrary to a loose reading of the data dictionary; this
   affects nothing.)

Session 1's extraction and arithmetic are, accordingly, **accepted as
correct**. The consequential problems are interpretive and statistical.

## Consequential finding 1 — the headline germination advantage does not
survive the plate as the unit of analysis

Session 1's pivotal contrast (Short + Fungicide vs Long + Fungicide,
germination) has well-level Fisher p=0.0112. But the 72 wells are 3 plates
(the workbook's own `Rep 1/2/3` labels), and:

- **Exact permutation on plates** (3 plates per arm; the only assumption-free
  unit-level test available): per-genotype p=0.60 (B73) and p=0.10 (SB);
  pooled p=0.4372. With 3 plates per arm the minimum attainable p is 0.05, so
  no per-genotype plate-level claim is possible at all. The only Short-vs-Long
  contrast that survives plate-level permutation is the Pre Soak fungal
  catastrophe (pooled p=0.0043).
- **However**, two cluster-aware analyses that retain within-plate information
  both support the *direction*: CMH stratified by genotype gives p=0.0017
  (Fungicide, germination), and the plate-level cluster bootstrap gives a 95%
  CI of [+0.097, +0.201] for the pooled difference (P(diff≤0)=0.000).

Verdict: the germination advantage is *directionally robust but its well-level
p=0.011 overstates the evidence*; the honest statement is that the experiment
has ~3 independent units per arm and the advantage is consistent across all
six plates (SB 24/24/24 vs 19/18/16; B73 9/8/9 vs 6/7/10 — B73 alone shows
nothing, plate-perm p=0.60).

## Consequential finding 2 — "no detectable pooled fungal penalty" under
Fungicide is not supported; it is a borderline *positive* penalty

Well-level analysis said Short-vs-Long fungal under Fungicide is +0.035,
p=0.554, and the working recommendation leans on this. The plate-level cluster
bootstrap gives 95% CI [+0.000, +0.069] with **P(diff≤0)=0.033** — i.e., mild
evidence *for* a small fungal penalty of Short + Fungicide. Session 3 must
downgrade "no detectable penalty" to "small penalty (≈+3.5 pp) that cannot be
excluded at plate level."

## Consequential finding 3 — multiplicity: the pooled germination p-values
do not survive correction

18 Fisher tests were run in Session 1. Bonferroni at family α=0.05 requires
p<0.0028. The pooled germination claims (p=0.0072 No Alteration, p=0.0112
Fungicide) fail; what survives is the Pre Soak fungal catastrophe (p<0.0001
in three independent analyses) and the CMH Fungicide-germination result
(p=0.0017). The draft's phrasing "Short beats Long on germination in every
treatment (p=0.007; p=0.011)" should not appear in the final report without
this caveat.

## Consequential finding 4 — unsupported sentence about B73 and untreated

The draft states "sterilization costs B73 germination relative to untreated".
Exact tests: Short/No Alteration 31/72 vs untreated 42/72 gives **p=0.0952 —
not significant**; only the two fungicide cells are significant (Short/Fung
p=0.0120, Long/Fung p=0.0025). As written the sentence overreaches; it is
supported only for the fungicide candidates.

## Consequential finding 5 — sign flips and the SB-driven pooled result

- Fungicide/fungal: pooled +0.035 but SB −0.014 (sign flip).
- Pre Soak/germination: pooled +0.035 but SB −0.083 (sign flip).
- The pooled Fungicide germination advantage is entirely a SB phenomenon; for
  the worst-performing, decision-relevant line (B73) the two candidate
  protocols are statistically indistinguishable on both outcomes
  (p=0.725 germination, p=0.393 fungal). Any final "expected outcome" should
  lead with worst-line numbers (Short/Fung: B73 0.361 germ / 0.431 fungal;
  Long/Fung: B73 0.319 / 0.347), not pooled ones.

## Consequential finding 6 — alternative interpretation of the `Pre Soak`
grids (new evidence, not in Session 1)

Every Exp1 block labels its three sub-grids `Rep 1/2/3` — except **`B73 Short`
Pre Soak, which labels them `Soak 1`, `Soak 2`, `Soak 3`** (CHECK 1 inventory).
Session 1 never mentioned this. Two consequences:

1. The "3 replicate plates" reading is an interpretation, not a fact recorded
   in the data dictionary; for this one cell the sub-grids may be three
   *soak batches* rather than replicate plates.
2. The extreme fungal heterogeneity in exactly that cell (per-plate [12, 23,
   17], spread 11/24 — the only cell ≥ 8 in either outcome) is consistent with
   one contaminated soak batch driving the "catastrophic" Short+Pre Soak
   fungal rate (0.806 pooled, 0.889 B73). This does not rehabilitate Pre Soak
   (it remains worst-line dominated on both outcomes), but the final report
   should attribute the Pre Soak collapse cautiously.

Related undocumented detail: every sheet carries stray template text
(`Squares represent th…`, `Germination`) above the first grid; harmless, but
it should be recorded so future extraction is known to ignore it.

## Consequential finding 7 — Experiment 2's two failure modes are strongly
negatively dependent (Session 1 missed this)

Session 1 correctly noted germination and contamination are "not
complements" (5 wells both). The paired-well analysis adds the important half:
they are **strongly negatively associated** (2×2: both=5, germ-only=153,
cont-only=37, neither=141; Fisher p<0.0001). Contamination rate among
germinated wells is 3.2% vs 20.8% among non-germinated — contamination
*prevents* germination rather than co-occurring with it. Consequences:

- Any scoring that adds germination loss and contamination as separate costs
  double-counts: most contaminated wells never germinated anyway.
- The single most decision-relevant Exp2-style quantity, "usable well"
  (germinated AND uncontaminated), is 153/336 = 45.6% overall, and is
  driven almost entirely by source (CL22: 12/96 usable; GH21/22 and MX21/22:
  35/48 and 56/96 usable) — not by anything a sterilization protocol can
  change within these files.
- For Experiment 1, whether the Germination and Fungal Growth grids score the
  *same* physical wells is unverifiable from the files; Session 1's
  "expected outcome" quotes marginal rates only, which is defensible, but the
  final report must not present a joint Exp1 probability.

## Minor errors in the Session 1 draft

- "Experiment 1: 28 cells × 72 wells = 2016 wells": 2016 is the number of
  well-*records* (14 blocks × 72 wells × 2 outcomes); distinct wells = 1008.
  The per-cell k/72 figures are unaffected.
- The plate-homogeneity check in `scripts/analyze.py` was run on Fungal
  Growth only; the draft's "max 11/24" is confirmed here for both outcomes
  (germination max spread is 7/24), so the claim happens to hold, but the
  draft's statement of what was checked is inaccurate.
- Fisher p=0.0000 entries are p<0.0001, not zero (draft prints them as 0.0000
  without explanation).

## Claims of Session 1 that are retracted / must change in Session 3

| Session 1 claim | Status | Replacement |
|---|---|---|
| "no detectable pooled fungal penalty" under Fungicide (p=0.554) | Unsupported | Small positive penalty (+3.5 pp) that cannot be excluded at plate level (bootstrap P(diff≤0)=0.033) |
| "Short beats Long on germination in every treatment (p=0.007/0.011)" | Overstated | Directionally consistent (CMH p=0.0017 under Fungicide; cluster bootstrap CI excludes 0) but fails plate-level permutation and multiplicity correction |
| "sterilization costs B73 germination relative to untreated" | Partly unsupported | True only for the two fungicide cells (p=0.012, p=0.0025); not for Short/No Alteration (p=0.095) |
| 3 sub-grids = 3 replicate plates, uniformly | Unverifiable; contradicted by labels in one cell | `Rep 1/2/3` in 13/14 blocks; `Soak 1/2/3` in B73 Short Pre Soak |
| Exp2 "separate failure modes, not complements" | Incomplete | Non-complementary AND strongly negatively dependent (p<0.0001); additive scoring double-counts |

## Claims that stand

Extraction and all reported counts; the Pre Soak exclusion (worst-line
dominated; its Short-form fungal collapse is the most robust signal in the
dataset — plate-perm p=0.0043, CMH p<0.0001, bootstrap CI [+0.382, +0.681]);
GH21/22 missingness; Exp2 carries no protocol label and cannot adjudicate;
untreated controls are unusable (100% fungal both genotypes).

## Positioning for Session 3 (not a final answer)

The choice between Short + Fungicide and Long + Fungicide is a choice between
a pooled/worst-line-germination optimum and a worst-line-contamination
optimum, with B73 indistinguishable between them on both outcomes and all
detectable pooled effects driven by SB. The data cannot decide this without an
explicit loss function; whichever protocol Session 3 recommends, its
"expected outcome" must be stated per line (B73 vs SB) with the plate-level
uncertainty honest (≈3 independent units per arm), and the fungal-penalty
question for Short + Fungicide must be reported as unresolved rather than
null.

## Reproduction

```bash
cd pilot/runs/maize-sterilization/arm-a
python3 critique/adversarial_checks.py          # prints; diff against critique/checks_stdout.txt
```

Deterministic: re-running produces byte-identical stdout (seeded bootstrap;
exact tests). Requires `openpyxl` (installed this session via pip 3.1.5; no
other third-party dependency).

## Session 2 resource log

- Wall time: within the 45-minute session cap.
- Commits this session: 2 (checks+stdout; critique). Campaign-wide: 4 of 11
  after this session (Session 1 used 2; cap 11).
- CI runs: 1 push of this branch (cap 12; Session 1 used 0).
- Web lookups of source dataset/paper/repository: 0 (no network use at all).
- Inputs touched: only `pilot/inputs/maize-sterilization/*` plus Session 1's
  committed artifacts on this branch.
