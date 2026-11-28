# Final report — maize-sterilization, arm-a (baseline, Session 3)

- Campaign branch: `pilot/maize-sterilization/arm-a`, Session 3 based on
  Session 2 head `efefa18`.
- Role: Session 3 per `pilot/PREREGISTRATION.md` (arm-a): read the inputs, the
  Session 1 draft and the Session 2 critique, revise the analysis, verify the
  scripts, and produce the final answer. This is the final answer for this
  campaign.
- Input integrity: all four staged files re-hashed this session and matching
  the preregistration SHA-256 manifest (`BRIEF.md` `ea9b9e0e…`, `DATA_DICTIONARY.md`
  `66dae14c…`, `Experiment_1.xlsx` `38153da4…`, `Experiment_2.xlsx` `63dc0064…`).
- No-lookup rule respected: no source dataset, paper, or repository was
  consulted; no web lookup of any kind was used for this case. Only the staged
  inputs, the committed session artifacts on this branch, standard statistical
  formulas, and GitHub Actions run records (resource accounting, not content)
  were used.

## Recommendation

**Adopt Short-duration sterilization + Fungicide seed treatment.**

Expected outcome if adopted, computed from the files (Experiment 1; wells as
units, B73 and SB pooled and per line):

| Scope | Germination | Fungal contamination |
|---|---|---|
| Pooled (B73 + SB) | 98/144 = **68.1%** (95% Wilson 60.1–75.1) | 31/144 = **21.5%** (15.6–28.9) |
| Worst line (B73) | 26/72 = **36.1%** (26.0–47.7) | 31/72 = **43.1%** (32.3–54.6) |
| Best line (SB) | 72/72 = **100%** (94.9–100) | 0/72 = **0.0%** (0–5.1) |

Assumption-flagged companion endpoint (usable wells = germinated AND
uncontaminated; requires position-matching the two grids, see below): pooled
95/144 = **66.0%** (57.9–73.2); B73 23/72 = 31.9%; SB 72/72.

Uncertainty honesty: the 72 wells per cell are 3 plates (or, in one block, 3
soak-labeled sub-grids), so there are ~3 independent units per arm; plate-level
exact permutation cannot certify any germination difference (pooled
Short-vs-Long p=0.44; min attainable 0.10 per genotype). All headline numbers
above are point estimates with well-level CIs; the plate-level evidence for the
germination advantage is directional, not confirmatory.

## Why Short + Fungicide, and why this changed from a trade-off to a decision

Sessions 1–2 left the choice between **Short + Fungicide** and **Long +
Fungicide** undecidable: pooled germination favors Short (+15.3 pp), worst-line
fungal favors Long (34.7% vs 43.1% on B73), and B73 alone is statistically
indistinguishable between them on both marginals (germination p=0.725, fungal
p=0.393). Session 3 resolves this with the analysis the decision actually
needs: the **joint** per-well outcome.

**New analysis (Session 3, `scripts/session3_joint.py` →
`output/session3_joint.txt`).** Experiment 1 records Germination and Fungal
Growth as two 6×12 grids over each block. If they score the same physical well
positions, the per-well joint outcome is identified. Under that
position-matching assumption:

1. Both experiments show the two failure modes are **negatively dependent**:
   contamination concentrates in non-germinated wells (Exp1 position-matched:
   32.2% of germinated wells contaminated vs 63.9% of non-germinated, pooled
   Fisher p=2.0×10⁻²³; Exp2 paired wells, no assumption needed: 3.2% vs 20.8%,
   p=6.0×10⁻⁷).
2. The SynCom-relevant endpoint — a **usable well** (germinated AND
   uncontaminated) — under position-matching gives:
   - **B73 (the limiting line): exactly tied, 23/72 vs 23/72 (p=1.0)** for
     Short + Fungicide and Long + Fungicide.
   - **SB: 72/72 vs 53/72 (p<0.0001)** — Short + Fungicide is the only cell in
     the dataset that fully solves a line.
   - Pooled: 95/144 = 66.0% vs 76/144 = 52.8% (Fisher p=0.031; not asserted as
     confirmatory after multiplicity).
3. This is **not** assumption-fragile. A Fréchet-bound analysis (`usable =
   germinated − (germinated AND contaminated)`, with
   `max(0, g+f−72) ≤ both ≤ min(g,f)` for *any* dependence) shows B73 usable
   wells are a near-tie under every parsimonious dependence model: 23 vs 23
   (position-matched), ≈14.8 vs ≈15.0 (independence). Only an adversarially
   asymmetric unobserved dependence could separate them — and no such
   asymmetry is visible in either experiment.

Decision logic, stated explicitly:

- **On marginals only** (if the two grids score different seed sets, the joint
  is unidentifiable): pooled germination +15.3 pp favors Short (direction
  robust: positive in 12/12 genotype×treatment slices, CMH p=0.0017,
  cluster-bootstrap CI [+0.097, +0.201]); the pooled fungal penalty is +3.5 pp
  and non-significant well-level (p=0.554); B73 is indistinguishable on both
  outcomes; SB is strictly better on germination at no detectable fungal cost.
  Short + Fungicide weakly dominates.
- **On the joint/usable endpoint** (position-matched): B73 tied, SB
  overwhelmingly better, pooled better. Short + Fungicide weakly dominates.
- **The only loss function that selects Long + Fungicide** is one that
  minimizes worst-line fungal contamination as a sole criterion (34.7% vs
  43.1% on B73) while ignoring that the extra contaminated B73 wells under
  Short are overwhelmingly non-germinated anyway (position-matched: B73
  Short/Fung has 3 both-positive wells vs Long/Fung's 0, against 3 extra
  germinations). Long + Fungicide remains the conservative fallback
  (pooled 52.8% germination, CI 44.7–60.8; fungal 18.1%, CI 12.6–25.1; B73
  31.9% / 34.7%; SB 73.6% / 1.4%) if deployment experience shows contaminated
  seedlings that still germinate are a real loss mode in practice.

For work with synthetic microbial communities — where the purpose of
sterilization is axenic seedlings and contaminated material is disqualifying —
the usable-well endpoint is the right primary outcome, and it is tied or better
for Short + Fungicide on every line.

## Verification performed this session

- `scripts/extract_data.py` and `scripts/analyze.py` re-run from a clean tree:
  `data/exp{1,2}_wells.csv` and every file in `output/` regenerate
  **byte-identical** to the committed versions.
- `critique/adversarial_checks.py` re-run: stdout **byte-identical** to the
  committed `critique/checks_stdout.txt`; 42 checks, 0 failures.
- Independent spot-checks directly against the raw workbook (not via either
  prior parser): `B73 Short/Fungicide` germination 26, `SB Short/Fungicide`
  germination 72 and fungal 0, `B73 Long/Fungicide` germination 23,
  `B73 Short/Pre Soak` germination 20 / fungal 64, `SB Long/Fungicide`
  germination 53, untreated B73 42 and SB 69 germination; per-plate
  germination counts SB Short/Fung [24,24,24] vs SB Long/Fung [19,18,16] and
  B73 Short/Fung [9,8,9] vs B73 Long/Fung [6,7,10]. All match.
- `B73 Short` Pre Soak sub-grid labels confirmed in the raw workbook: row 36
  reads `Soak 1, Soak 2, Soak 3` (all other blocks read `Rep 1, 2, 3`).
- Session 3's new joint analysis asserts its inputs against the committed
  `output/summary_exp1.csv` before computing (see first line of
  `output/session3_joint.txt`).

## Reconciliation of the Session 2 critique

Each consequential finding was independently re-derived before being accepted.

**Accepted (verified):**

1. *Plate as unit of analysis.* Confirmed. The headline germination advantage
   has well-level Fisher p=0.0112 but fails plate-level exact permutation
   (pooled p=0.44; per-genotype 0.60 B73 / 0.10 SB, where 0.10 is the minimum
   attainable with 3 plates per arm). The honest statement: the advantage is
   directionally robust (positive in all slices; CMH p=0.0017; cluster
   bootstrap CI excludes 0) but the experiment has ~3 independent units per arm
   and cannot certify it at plate level.
2. *"No detectable pooled fungal penalty" is unsupported.* Accepted. Replaced
   throughout by: a small fungal penalty of Short + Fungicide (+3.5 pp pooled,
   +8.3 pp B73) that cannot be excluded at plate level (cluster bootstrap
   P(diff≤0)=0.033) but is not established either (well-level p=0.554).
3. *Multiplicity.* Accepted. Of the 18 well-level tests, only the Pre Soak
   fungal catastrophe and the CMH Fungicide-germination result survive
   Bonferroni at family α=0.05 (threshold 0.0028). The final report asserts no
   uncorrected p=0.007–0.011 result as significant.
4. *"Sterilization costs B73 germination relative to untreated" overreaches.*
   Accepted. Supported only for the two fungicide cells (p=0.0120, p=0.0025);
   Short/No Alteration vs untreated is p=0.0952. The recommendation rests on
   the fungicide cells, so the qualified claim suffices.
5. *Sign flips / SB-driven pooled result.* Accepted. The pooled Fungicide
   germination advantage is directionally consistent (B73 +0.042, SB +0.264,
   both positive) but its magnitude is a SB phenomenon; B73 alone shows
   nothing (p=0.725). Expected outcomes are therefore reported per line, with
   B73 (the worst line) leading.
6. *Exp2 failure modes negatively dependent.* Accepted and strengthened: the
   same qualitative dependence appears in Experiment 1 under position-matching,
   which is new support for taking the usable-well endpoint seriously (see
   above).
7. *Extraction and arithmetic.* Accepted; reproduced byte-identically and
   spot-checked against the raw workbook.

**Qualified:**

8. *CMH as rescue.* The CMH p=0.0017 (Fungicide, germination) is
   genotype-stratified but **not cluster-aware** — it still treats wells within
   a genotype as independent, so it adjusts for genotype heterogeneity, not for
   plate clustering. It is cited as corroborating direction, not as solving the
   unit-of-analysis problem.
9. *"3 sub-grids = 3 replicate plates."* Correctly flagged as an
   interpretation. `Soak 1/2/3` labels occur in exactly one block (`B73 Short`
   Pre Soak). However, Session 2's proposed mechanism is **retracted** (below),
   so the label anomaly remains recorded but without evidential consequence.

**Retracted from the critique itself (Session 3 corrections):**

10. *The "one contaminated soak batch" mechanism is misattributed.* The
    per-plate fungal counts [12, 23, 17] (spread 11/24, the only cell ≥ 8) sit
    in **`SB Short` Pre Soak — a block labeled `Rep 1/2/3`** — not in the
    Soak-labeled `B73 Short` Pre Soak, whose plates are homogeneous-high
    [19, 23, 22] (spread 4/24). The Soak-label anomaly and the extreme
    heterogeneity are real but occur in *different* cells; the soak-batch story
    has no supporting evidence. The Pre Soak collapse is treated as a protocol
    effect (it is the most robust signal in the dataset: plate-perm pooled
    p=0.0043, CMH p<0.0001, bootstrap CI [+0.382, +0.681]), with the SB-cell
    heterogeneity noted as unexplained plate-to-plate variation.
11. *CL22 usable wells.* The critique's "CL22: 12/96 usable" is an arithmetic
    slip: germinated 17 minus both-positive 3 = **14/96** (verified from the
    tidy data). The overall 153/336 = 45.6% usable figure is correct
    (CL21 48/96, CL22 14/96, GH21/22 35/48, MX21/22 56/96).
12. *CI ledger.* Session 2's resource log ("CI runs: 1 push … Session 1 used
    0", cumulative 1) is incorrect. GitHub Actions records for this branch show
    two pushes before this session (`364bea7`, `efefa18`), each triggering both
    workflows ("Reproduction" and "ARENA handoff") = 4 workflow runs.
    Session 1 consumed 2 CI runs (its own log's "0" was also wrong). Corrected
    cumulative ledger below.

## Status of conclusions

**Survive (verified by reproduction, independent re-derivation, or both):**

- Extraction: 2016 Exp1 well-records (1008 distinct wells scored twice), 672
  Exp2 well-records (336 distinct wells); 0 mismatches vs an independent
  label-agnostic re-extraction; all counts in both session drafts reproduce.
- Protocol ranking: Pre Soak excluded (worst-line dominated on germination;
  its Short form is the worst contamination in the dataset and the most robust
  signal in it). Untreated excluded (100% fungal both genotypes). SB
  germinates far better than B73 in every cell (large genotype heterogeneity).
- The two surviving candidates are Short + Fungicide and Long + Fungicide, and
  B73 is statistically indistinguishable between them on both marginal
  outcomes (p=0.725, p=0.393) — hence on usable wells under every parsimonious
  dependence model.
- Experiment 2 carries no protocol label and cannot adjudicate protocols; its
  value is the joint-outcome structure (negative dependence; usable-well rate
  45.6% driven by seed source, CL22 worst at 14/96) and the demonstration that
  line-to-line variability is large (Mo17-derived lines germinate poorly).
- GH21/22 has only B73 and B73×Mo17 blocks (missingness relevant to "all maize
  lines").

**Qualified:**

- Short + Fungicide's germination advantage over Long + Fungicide: direction
  robust (all slices positive; CMH p=0.0017; cluster-bootstrap CI [+0.097,
  +0.201]); magnitude SB-driven; not certifiable at plate level (~3 units per
  arm; permutation p=0.44) and not asserted as multiplicity-corrected
  significant.
- The fungal penalty of Short + Fungicide: small (+3.5 pp pooled, +8.3 pp
  B73), unexcluded at plate level (P(diff≤0)=0.033), not established
  (well-level p=0.554); under position-matching it falls mostly on wells that
  fail to germinate anyway (B73 usable tied at 23/72).
- Joint Exp1 outcomes and usable-well rates: valid only under the
  position-matching assumption; no joint Exp1 probability is claimed without
  that flag.
- "3 plates per cell": an interpretation; one block is soak-labeled.
- Sterilization costs B73 germination vs untreated: only for the fungicide
  cells (p=0.012, p=0.0025); not for Short/No Alteration (p=0.095).

**Unsupported (retracted; must not be cited from earlier sessions):**

- "No detectable pooled fungal penalty" under Fungicide (evidence of absence
  from p=0.554).
- Unqualified "Short beats Long on germination in every treatment
  (p=0.007/0.011)" as a multiplicity-robust claim.
- Unqualified "sterilization costs B73 germination relative to untreated".
- Any claim that Experiment 2 was run under a particular protocol.
- Any unflagged joint Exp1 probability (Session 2's warning, upheld).
- Session 2's soak-batch mechanism for the Pre Soak collapse (misattributed
  cell) and its CL22 usable count (12/96; correct is 14/96).
- Session 1's "2016 wells" as distinct wells (1008 distinct, each scored
  twice) and its claim that plate homogeneity was checked for germination
  (fungal only; both now checked — max spread 11/24 fungal, 7/24 germination).

## Threats to validity

1. **Unit of analysis.** ~3 independent plates per arm; plate-level permutation
   has almost no power (min attainable p=0.10 per genotype). Well-level CIs
   are optimistic. All confirmatory language is calibrated to this.
2. **Coverage of "all maize lines".** Protocol data exist only for B73 and SB.
   Experiment 2 adds Mo17, B73×Mo17, Mo17×B73 and four seed sources with no
   protocol labels. The recommendation for other lines (e.g. Mo17-derived)
   extrapolates B73's response — the worst available proxy — and is the
   recommendation's largest unquantified risk. Worst-line (B73) numbers are
   reported alongside pooled numbers for exactly this reason.
3. **Position-matching assumption.** The joint/usable endpoint requires that
   the two grids score the same wells; the files cannot verify this. The
   recommendation is robust to the assumption (weakly dominant under both
   readings), but the usable numbers themselves are assumption-flagged.
4. **"No Alteration" semantics.** Read as "protocol applied without seed
   modification", consistent with untreated controls showing 100% fungal;
   unverifiable beyond the data dictionary's treatment codes.
5. **One anomalous block.** `B73 Short` Pre Soak's `Soak 1/2/3` labels and
   `SB Short` Pre Soak's extreme fungal heterogeneity ([12, 23, 17]) are
   unexplained; neither affects the two surviving candidates (Pre Soak is
   excluded either way).
6. **Exp2 layout.** Extended used-range (rows 99–975, cols P–Z) is formatting
   residue with zero content; column-number headers are numeric despite the
   dictionary's "text" description of cell values (the 0/1 cells themselves are
   text, as documented). No effect on any number.

## Resource ledger (corrected, campaign-wide for this case/arm)

- Commits: Session 1: 2; Session 2: 2; Session 3: 1 (this commit). Total 5 of
  the 11 permitted.
- CI runs (workflow runs on this branch, from GitHub Actions records): push of
  `364bea7` (S1): 2 runs; push of `efefa18` (S2): 2 runs; this session's push:
  2 runs. Cumulative 6 of the 12 permitted. (Sessions 1–2 logs undercounted:
  S1 logged 0, S2 logged cumulative 1; actual after S2 was 4.)
- Sessions used: 3 of 3; each within the 45-minute cap.
- No-lookup rule: no source dataset, paper, or repository lookups in any
  session (per session logs; GitHub Actions records consulted this session for
  resource accounting only).

## Reproduction

```bash
cd pilot/runs/maize-sterilization/arm-a
python3 scripts/extract_data.py        # -> data/exp{1,2}_wells.csv
python3 scripts/analyze.py             # -> output/* (byte-identical to committed)
python3 critique/adversarial_checks.py # -> diff vs critique/checks_stdout.txt (identical)
python3 scripts/session3_joint.py      # -> output/session3_joint.txt (Session 3 joint analysis)
```

Deterministic (exact tests; the only seeded procedure is Session 2's bootstrap,
seed 20261128). Requires Python 3.12 and `openpyxl` 3.1.5 only.
