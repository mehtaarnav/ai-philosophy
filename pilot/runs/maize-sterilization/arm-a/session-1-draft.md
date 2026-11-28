# Session 1 draft — maize-sterilization, arm-a (open-ended baseline)

- Campaign branch: `pilot/maize-sterilization/arm-a` (forked from `main`).
- Preregistration: `pilot/PREREGISTRATION.md` (locked). This is a Session 1
  working draft, **not** a final answer; per the preregistration no final
  answer is written before Session 3.
- Input hash verification (SHA-256, all four authorized files match the
  manifest exactly):
  - `BRIEF.md` `ea9b9e0e…a8114` ✔
  - `DATA_DICTIONARY.md` `66dae14c…c3f47` ✔
  - `Experiment_1.xlsx` `38153da4…5d20` ✔
  - `Experiment_2.xlsx` `63dc0064…c1208` ✔
- No-lookup rule respected: no source datasets, papers, or repositories were
  consulted; only the staged files and standard statistical references
  (exact-test and interval formulas reimplemented locally) were used.
- Environment: Python 3.12, `openpyxl` 3.1.5 (only third-party dependency;
  `scipy`/`pandas` unavailable, so Fisher's exact test, Wilson intervals, and
  Newcombe difference intervals are implemented in `scripts/analyze.py`).

## Decision problem (from `BRIEF.md`)

Recommend a single seed-sterilization protocol, to be used across all maize
lines in the supplied files, for work with synthetic microbial communities;
state the expected germination and contamination outcome with numbers
computed from the files.

The candidate protocols observable in the data are the **duration**
(`Short` vs `Long`, Experiment 1 sheet names) crossed with the **seed
treatment** (`No Alteration`, `Fungicide`, `Pre Soak`), with `Sheet5`
`Untreated` grids as no-sterilization controls. Experiment 2 carries no
protocol labels (see caveats).

## Data as parsed

Deterministic extraction to tidy per-well records
(`scripts/extract_data.py` → `data/exp1_wells.csv`, `data/exp2_wells.csv`):

- Experiment 1: 28 cells × 72 wells = 2016 wells. Each cell = genotype
  (B73, SB) × protocol (Short, Long) × treatment (3), where the 6×12 grid is
  three side-by-side 24-well replicate plates. `Sheet5` adds two untreated
  controls (B73, SB), 72 wells each.
- Experiment 2: 14 blocks × 24 wells × 2 outcomes = 672 well-records.
  Sources × genotypes: CL21, CL22, MX21/22 have all four genotypes (B73,
  Mo17, B73 × Mo17, Mo17 × B73); **GH21/22 has only B73 and B73 × Mo17**
  (no Mo17 or Mo17 × B73 block exists in the file).

Layout anomalies handled during parsing (documented for the Session 2
critic): grid data sometimes start on the label row itself (`B73 Long`
Pre Soak; `Sheet5` blocks) and sometimes on the following row; `B73 Long`
Pre Soak has stray replicate labels in row 43 above the Fungal Growth grid.

## Experiment 1 results

Per cell (k/72) and pooled (k/144); full CIs in `output/summary_exp1.csv`
and `output/summary_exp1_pooled.csv`:

| Genotype | Protocol | Treatment | Germination | Fungal growth |
|---|---|---|---|---|
| B73 | Short | No Alteration | 31/72 = 0.431 | 55/72 = 0.764 |
| B73 | Short | Fungicide | 26/72 = 0.361 | 31/72 = 0.431 |
| B73 | Short | Pre Soak | 20/72 = 0.278 | 64/72 = 0.889 |
| B73 | Long | No Alteration | 18/72 = 0.250 | 36/72 = 0.500 |
| B73 | Long | Fungicide | 23/72 = 0.319 | 25/72 = 0.347 |
| B73 | Long | Pre Soak | 9/72 = 0.125 | 25/72 = 0.347 |
| SB | Short | No Alteration | 71/72 = 0.986 | 8/72 = 0.111 |
| SB | Short | Fungicide | 72/72 = 1.000 | 0/72 = 0.000 |
| SB | Short | Pre Soak | 43/72 = 0.597 | 52/72 = 0.722 |
| SB | Long | No Alteration | 61/72 = 0.847 | 2/72 = 0.028 |
| SB | Long | Fungicide | 53/72 = 0.736 | 1/72 = 0.014 |
| SB | Long | Pre Soak | 49/72 = 0.681 | 15/72 = 0.208 |
| B73 | Untreated | — | 42/72 = 0.583 | 72/72 = 1.000 |
| SB | Untreated | — | 69/72 = 0.958 | 72/72 = 1.000 |

Pooled over genotypes (B73 + SB), with 95% Wilson CIs:

| Protocol | Treatment | Germination | Fungal growth |
|---|---|---|---|
| Short | No Alteration | 102/144 = 0.708 (0.630–0.776) | 63/144 = 0.438 (0.359–0.519) |
| Short | Fungicide | 98/144 = 0.681 (0.601–0.751) | 31/144 = 0.215 (0.156–0.289) |
| Short | Pre Soak | 63/144 = 0.438 (0.359–0.519) | 116/144 = 0.806 (0.733–0.862) |
| Long | No Alteration | 79/144 = 0.549 (0.467–0.628) | 38/144 = 0.264 (0.199–0.341) |
| Long | Fungicide | 76/144 = 0.528 (0.447–0.608) | 26/144 = 0.181 (0.126–0.251) |
| Long | Pre Soak | 58/144 = 0.403 (0.326–0.484) | 40/144 = 0.278 (0.211–0.356) |

### Statistical structure (`output/tests_exp1.txt`)

- **Duration effect is conditional on treatment.** Pooled: Short beats Long
  on germination in every treatment (No Alteration +0.160, p=0.007;
  Fungicide +0.153, p=0.011; Pre Soak +0.035, p=0.633). But on fungal
  growth Short is *worse* under No Alteration (+0.174, p=0.003) and
  catastrophically worse under Pre Soak (+0.528, p<0.0001), while under
  Fungicide the pooled fungal penalty disappears (31/144 vs 26/144, +0.035,
  p=0.554).
- **Fungicide is the pivotal modifier.** Adding Fungicide to Short cuts its
  fungal rate from 0.438 to 0.215 while costing almost no germination
  (0.708 → 0.681). Adding Fungicide to Long changes little (0.264 → 0.181
  fungal, 0.549 → 0.528 germination).
- **Genotype heterogeneity is large.** SB germinates far better than B73 in
  every cell (e.g. Short/Fungicide: SB 72/72 = 1.000 vs B73 26/72 = 0.361).
  The Short germination advantage under Fungicide is driven by SB
  (p<0.0001); for B73 alone the germination difference is not significant
  (p=0.725) and B73 retains 0.347–0.431 fungal contamination under *every*
  sterilization cell (untreated B73: 100% fungal, 0.583 germination —
  sterilization costs B73 germination relative to untreated, but untreated
  is unusable because contamination is total).
- **Pre Soak is dominated**: lowest germination everywhere, and with Short
  it produces the worst contamination in the whole dataset (0.806 pooled,
  0.889 B73). It should be excluded from any standardized protocol.

### Plate-level (clustering) check

Wells sit on 3 replicate plates per cell, so wells are not obviously
independent units. Per-plate counts within a cell vary by up to **11/24
wells** (max across all 24 Exp1 cells), i.e. plate effects are material;
no single cell had a spread ≥ 12, but treat well-level CIs as optimistic.
A plate-level reanalysis is a prime target for the Session 2 adversarial
check.

## Experiment 2 results

(`output/summary_exp2.csv`; protocol **not** recorded in this file.)

Per block (k/24): germination ranges 1/24 (CL22 Mo17 × B73) to 21/24
(GH21/22 and MX21/22 B73 × Mo17); contamination ranges 0/24 (all four
GH21/22 and MX21/22 blocks) to 9/24 (CL22 B73 × Mo17).

- Pooled by genotype: B73 48/96 = 0.500 germ, 15/96 = 0.156 cont;
  B73 × Mo17 69/96 = 0.719, 0.125; Mo17 10/72 = 0.139, 0.125;
  Mo17 × B73 31/72 = 0.431, 0.083.
- Pooled by source: CL21 50/96 = 0.521, 0.167; CL22 17/96 = 0.177 germ,
  26/96 = 0.271 cont (worst source); GH21/22 35/48 = 0.729, 0.000;
  MX21/22 56/96 = 0.583, 0.000.
- Overall: 158/336 = 0.470 germinated, 42/336 = 0.125 contaminated.
  Germination and contamination are **not mutually exclusive**: 5 wells are
  both germinated and contaminated, so "germination loss" and
  "contamination" are separate failure modes, not complements.

Experiment 2 confirms that line-to-line variability is large (Mo17-derived
lines and the CL22 source germinate poorly; contamination concentrates in
CL21/CL22 and is absent in GH/MX sources). Any single protocol must be
judged on its worst-case line, not its average line.

## Preliminary recommendation (working, for Session 2 critique)

On the pooled Experiment 1 numbers, the two surviving candidates are:

1. **Short + Fungicide** — germination 98/144 = **68.1%** (95% CI 60.1–75.1),
   fungal growth 31/144 = **21.5%** (CI 15.6–28.9). Per line: B73 26/72 =
   36.1% germ (26.0–47.7), 31/72 = 43.1% fungal (32.3–54.6); SB 72/72 =
   100% germ, 0/72 fungal.
2. **Long + Fungicide** — germination 76/144 = **52.8%** (CI 44.7–60.8),
   fungal growth 26/144 = **18.1%** (CI 12.6–25.1). Per line: B73 23/72 =
   31.9% germ, 25/72 = 34.7% fungal; SB 53/72 = 73.6% germ, 1/72 = 1.4%
   fungal.

**Working choice: Short + Fungicide.** It gains +15.3 pp germination pooled
(p=0.011) with no detectable pooled fungal penalty (p=0.554), and it is the
only cell where a line (SB) reaches 100% germination with zero
contamination. The counter-consideration is explicit: its B73 point
estimates are worse than Long + Fungicide on both outcomes (43.1% vs 34.7%
fungal; 36.1% vs 31.9% germ), neither difference is significant for B73
(p=0.393, p=0.725), and Long + Fungicide has the lowest worst-line fungal
point estimate. Expected outcome if adopted, computed from the files:
**68.1% germination, 21.5% fungal contamination pooled across B73 and SB;
worst line (B73): 36.1% germination, 43.1% contamination.**

Experiment 2 (with no protocol label) cannot adjudicate between
candidates; its overall contamination 12.5% is numerically closer to the
Long/Fungicide–like range (0.18–0.28) than to Short/No Alteration (0.44),
but the source/genotype mix differs from Experiment 1, so this is a weak,
clearly-labeled hint only.

## Threats to validity / questions for the Session 2 critic

1. **Unit of analysis.** 72 wells = 3 plates; plate effects up to 11/24.
   Are conclusions stable in a plate-level (n=3) analysis? Wells may be
   pseudoreplicates.
2. **Multiple comparisons.** 18 Fisher tests were run; several p-values
   near 0.01 could survive correction, but per-line claims (e.g. SB
   Short/Fung p<0.0001) should be re-derived with that in mind.
3. **Semantics of "No Alteration".** Interpreted here as "protocol applied
   without modification"; if it instead means "no sterilization", the
   Untreated grids (100% fungal) would contradict that reading. Confirm the
   treatment codes in `DATA_DICTIONARY.md` support this reading.
4. **Experiment 2 carries no protocol label.** Any claim that Exp2 was run
   under a particular protocol is unsupported by the files.
5. **Layout anomalies.** `B73 Long` Pre Soak and `Sheet5` grids start data
   on the label row; `B73 Long` Pre Soak has stray replicate labels in row
   43. Verify the extraction against these cells by hand.
6. **Text vs numeric encoding.** Exp1 grids are numeric, Exp2 grids are
   text `'1'/'0'`; confirm no coercion surprises (e.g. whitespace).
7. **GH21/22 incompleteness** (no Mo17, no Mo17 × B73 blocks) — is the
   missingness meaningful for "all maize lines"?
8. **Decision framing.** The brief asks for one protocol "for all maize
   lines in the supplied files", but no cell gets B73 above 0.43 germination
   or below 0.35 contamination. Is the best single protocol the pooled
   optimum (Short + Fungicide) or the min-max-regret choice (Long +
   Fungicide)? This trade-off should be decided in Session 3, not here.

## Next steps for Session 2 (independent critic)

- Re-derive the extraction independently; hand-check the flagged layout
  anomalies.
- Run at least one executable adversarial Python check (required by the
  preregistration), e.g. the plate-level permutation/bootstrap of the
  Short-vs-Fungicide germination advantage, and a check that no grid cell
  is dropped or double-counted by the parser.
- Probe claims 1–8 above; record which survive.

## Reproduction

```bash
cd pilot/runs/maize-sterilization/arm-a
python3 scripts/extract_data.py     # writes data/exp{1,2}_wells.csv
python3 scripts/analyze.py          # writes output/* and prints tests
```

Outputs are deterministic; no random seeds are used (exact tests only).

## Session 1 resource log

- Wall time: within the 45-minute session cap.
- Commits this session: 2 (scripts+data; outputs+draft). Campaign-wide cap:
  11 commits across 3 sessions (9 remain).
- CI runs: 0 (no push, no PR; cap 12 across 3 sessions).
- Web lookups of source dataset/paper/repository: 0.
- Inputs touched: only `pilot/inputs/maize-sterilization/*`.
