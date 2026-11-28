# Session 1 draft — grassland-seedlings, arm-a (open-ended baseline)

Session 1 of 3. Open-ended investigation of the staged raw inputs only.
All six input files verified against the locked SHA-256 manifest before any
analysis (`scripts/01_analysis.py` re-verifies them on every run).

## Question

From `BRIEF.md`: should the restoration team hand-apply insecticide to
seedlings at planting to improve first-season establishment?

## Design as reconstructed from the data

- 288 plots = 2 successional stages (E, M) x 3 treatments (C, I, IF) x 48 plots.
- Each plot is sown with exactly one of 16 species (3-6 plants per plot;
  1,509 plants total), censused at 7 dates (`date` 1-7). Every plant has all
  7 census rows, so the data are a complete 7-wave panel with no dropout.
- Codes: C = control, I = insecticide, IF = insecticide + fungicide.
- Species x treatment allocation of plants is exactly balanced (36/36/36 for
  most species; minor deficits only where fewer plants exist per plot).
- The experimental unit is the plot (treatment applied per plot); plants and
  census rows are nested within plots. Inference below therefore uses
  plot-level aggregation or plot-clustered SEs.

## Primary endpoint

First-season establishment = survival at the final census (`date == 7`).

| Treatment | alive/total | final survival |
|---|---|---|
| C  | 270/503 | 53.7% |
| I  | 327/502 | 65.1% |
| IF | 322/504 | 63.9% |

Raw gap I - C = +11.4 pp.

## Primary analysis (plot-level, adjusted)

Plot-level binomial GLM (`alive/n ~ treatment + stage + species + moisture +
light + awMPD + richness + height`), HC1 robust SE (species fixed effects
absorb the one-species-per-plot design):

- **I vs C: log OR +0.461 (95% CI +0.118 to +0.804), OR = 1.59 [1.12, 2.23],
  p = 0.0085; risk difference +8.9 pp (se 3.2, p = 0.0051).**
- IF vs C: OR = 1.53 [1.09, 2.15], p = 0.013; RD +7.6 pp (p = 0.014).
- I vs IF: OR = 1.04 [0.74, 1.45], p = 0.84 (no detectable fungicide benefit).
- Sensitivity, plant-level GEE with plot exchangeable correlation:
  I vs C OR = 1.94, p < 0.0001; IF vs C OR = 1.80, p = 0.0002. Same direction,
  slightly larger, as expected when within-plot correlation is modeled
  exchangeably rather than via plot aggregation.

## Timing of the effect

The gap opens partly at the first census (date 1: C 74.2% vs I 77.7%) and
widens mainly through reduced attrition between dates 2-7: conditional
retention from date 1 to date 7 is 0.724 (C) vs 0.838 (I) vs 0.828 (IF). The
insecticide effect is therefore mostly a reduction in post-establishment
mortality over the season, not a one-time transplant-shock effect.

## Heterogeneity

- Treatment x functional-group interaction: null (I x grass: -0.04, p = 0.91;
  IF x grass: -0.26, p = 0.47). Forb and grass seedlings benefit similarly
  (E stage: +11.0 pp / +10.3 pp; M stage: +12.0 pp / +10.1 pp, both p < 0.05).
- Per-species I-C deltas: positive for 12/16 species (median +0.14); sign-test
  p = 0.077. Largest benefits: Rudbeckia hirta +0.31, Panicum virgatum +0.28,
  Aster azureus is the main negative outlier (-0.14), with Schizachyrium
  scoparium slightly negative (-0.08).
- No treatment x plot-richness interaction (p = 0.86 for I).

## Exploratory mechanism probes (session 1, not confirmatory)

- The raw plot-level correlation of awMPD (community phylogenetic distance)
  with survival is strong (rho = -0.45, p ~ 1e-15), but within-species
  (species-residualized) it vanishes (rho = +0.07, p = 0.22); 88.6% of awMPD
  variance is between species. So the apparent "community diversity" effect is
  a species-composition effect, not an independent diversity benefit.
- Species-level insecticide benefit correlates negatively with leaf N
  (Spearman rho = -0.55, p = 0.028) and SLA (rho = -0.48, p = 0.057). This is
  the opposite of the naive herbivore-preference prediction (high-N, high-SLA
  tissue should attract more herbivores and thus gain more from insecticide).
  Baseline (control) survival does not significantly predict leaf N
  (rho = -0.22, p = 0.42), so it is not simple headroom. With 16 species and
  many correlated traits, this is hypothesis-generating only.

## Confound checks

- Balance: moisture is imbalanced across treatments (F = 4.49, p = 0.012;
  I plots wetter: 6.19 vs 5.84); light, awMPD, richness, initial height are
  balanced. Moisture is weakly related to survival (rho = +0.04, p = 0.45),
  and the treatment effect persists with moisture in the model (OR 1.59,
  p = 0.0085), so the imbalance is unlikely to explain the effect. A
  within-species sensitivity analysis is the obvious Session 2 check.
- No evidence in the staged files of how treatments were randomized; the
  exact balance on species x treatment (exact 36/36/36 cells) indicates a
  designed, blocked allocation rather than haphazard assignment.

## Working recommendation (Session 1; not final)

Adopt hand-applied insecticide at planting. On the adjusted plot-level
analysis, insecticide alone raises first-season establishment from 53.7% to
~65% (OR 1.59 [1.12, 2.23]; +8.9 pp), consistently across both successional
stages and both functional groups and in 12/16 species. Adding fungicide
(IF) shows no detectable benefit over insecticide alone (OR 1.04, p = 0.84),
so the cheaper insecticide-only treatment is the better-supported option.
The effect is biologically meaningful for establishment (a ~21% relative
increase in surviving seedlings) and the evidence is replicated across
censuses, species, and stages.

Caveats carried forward: (i) moisture imbalance, only partially addressed;
(ii) the 16-species trait correlation is exploratory; (iii) no cost/effort
data exist in the staged files, so "worth adopting" is judged on
effectiveness only; (iv) one site system, one season.

## What evidence would change my mind

1. A within-species (fixed-effects or matching) analysis showing the I-C gap
   concentrated in the wetter plots, i.e., driven by the moisture imbalance.
2. Evidence that the `survived` column at date 1 encodes something other than
   post-planting viability (e.g., planting quality), which would reinterpret
   part of the gap as an artifact of differential planting.
3. Any indication that treatment assignment was correlated with unmeasured
   plot quality (e.g., systematic position of treatment plots within blocks).
4. Per-plot spatial data showing clustering of deaths in control plots at
   plot edges (differential herbivore exposure rather than treatment effect).
5. Cost data showing the insecticide treatment costs more than the value of
   the ~9 pp establishment gain.

## Artifacts

- `scripts/01_analysis.py` — hash verification, data loading, primary GLM,
  GEE sensitivity, heterogeneity, traits, community covariates.
- `scripts/02_supplementary.py` — timing decomposition, awMPD decomposition,
  TOST-style I vs IF equivalence test, balance tests, richness interaction,
  headroom check.
- `outputs/` — machine-readable outputs of both scripts.
