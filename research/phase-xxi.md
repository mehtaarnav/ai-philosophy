# Phase XXI — Investigating C13 through actual scientific discovery: reconstructing the empty-stadium home-advantage literature from raw match data

**Status: completed investigation. Concrete empirical findings established; no foundational breakthrough in the philosophy of intelligence.** The findings are corrections and quantifications inside one empirical literature, not new facts about intelligence. The intelligence-relevant yield is the audit of *what the discovery process itself required* (Section 8), which is evidence, not theory.

---

## 1. Task

Per the standing directive, this phase was deliberately not another theoretical investigation. The method was:

1. Treat C15's scientific-data audit (Wang/Buehler HEA gate) as a calibration case for *which* failure modes to look for (provenance aliasing, matched-condition failure, missing variables) — explicitly not as evidence of my own originality.
2. Find a publicly reproducible study with raw data and a substantive, contested published conclusion.
3. Reconstruct its analysis from raw data without being told what failure to look for.
4. Ask whether the original question, variables, assumptions, or experimental distinctions are inadequate.
5. Test any consequential missing distinction against independent evidence or a discriminating prediction.
6. Adjudicate whether conventional statistical diagnostics, causal discovery, active learning, or model criticism, given their strongest reasonable implementations, would have found the same things.
7. Only then, examine implications for theories of intelligence.

## 2. Calibration from C15

C15's audit of the HEA discovery gate found three reusable lenses: (i) **provenance aliasing** — a data-point generator confounded with the condition of interest; (ii) **matched-condition failure** — a pooled gate passes while the matched comparison fails; (iii) **missing variables** — a variable (Paris-rate scale) that changes the interpretation of every coefficient. Phase XXI asks whether the same lenses, applied blind to a different field's flagship result, find anything — and whether finding it requires anything the C15 process did not use.

## 3. Target selection

**Chosen: the "empty stadium" home-advantage (HA) literature.** Justification:

- Peer-reviewed and contested. Systematic reviews (Leitner et al. 2023; Wang & Qin 2023; Fernández-Cortés et al. 2024) report that "the majority of studies find that ghost games reduced HA significantly"; Benz & Lopez (2023) found "very mixed" results across 17 leagues; a 2024 Bundesliga study (arXiv 2411.12509) found HA *recovered* in 2020/21 with empty stadiums, contradicting the decline narrative. The validity of the consensus remains genuinely uncertain.
- Raw, publicly reproducible data at scale (238,858 matches, 38 divisions, 2000–2026, with shots, fouls, cards, Elo).
- The treatment (crowd absence) varies *within* league-seasons (2019-20 restarts, 2021-22 lockdowns) as well as *between* seasons — which makes the design distinction testable rather than merely arguable.
- Heterogeneity across leagues is already published, so a pure replication adds nothing; the open question is whether the *designs* themselves, not just the leagues, disagree.

## 4. Data and reconstruction

Data: `xgabora/Club-Football-Match-Data` `Matches.csv`. Sample: 11 top/near-top European divisions (England 1-2, Germany, Spain, Italy, France, Netherlands, Portugal, Turkey, Scotland, Belgium), seasons 2015-16..2024-25, 36,247 matches in the primary regression sample (30,958 attended / 3,912 empty / 1,377 limited).

Integrity: known-score spot checks (e.g. Aston Villa–Sheffield United 0-0, 2020-06-17, the documented ghost-game fixture) passed; zero duplicated fixtures; exact season-completeness counts (380/552/306). Two data issues were found and fixed during reconstruction: July-2020 restart matches were assigned to 2020-21 by naive season labeling, and integer/float parsing gaps. Crowd regimes were classified from verified policy dates (see [experiments/empty_stadium/README.md](../experiments/empty_stadium/README.md)); unverifiable regional regimes ("mixed", e.g. Spain 2021-22) were excluded rather than guessed. The Eredivisie 2021-22 rules were corrected mid-investigation after source verification (empty from 2021-11-13; ⅓ capacity from 2022-01-25; full from 2022-02-25).

A methodological self-correction worth recording: my first per-window z-scores used full-season league SD as the noise yardstick, which is the wrong scale for 60–110-match windows and overstated per-window significance. The authoritative inference is the regression + permutation analysis below. This error is exactly the kind the investigation is hunting in the literature, found first in my own work.

## 5. Designs and results

All numbers are home **points share** (0, ⅓, 1) unless stated; t = team-paired t; perm p = permutation p (crowd labels shuffled within league-season). Full outputs: [raw evidence](../raw/2026-11-28-empty-stadium-outputs.md); machine-readable: [data/empty-stadium-results.json](../data/empty-stadium-results.json).

### D-A — 2019-20 within-season (each team's attended matches vs its empty restart matches)

| league | unadjusted | phase-matched |
|---|---|---|
| E0 | −0.014 (t=−0.31) | −0.005 (t=−0.09) |
| E1 | −0.072 (t=−1.27) | −0.137 (t=−2.18) |
| D1 | −0.158 (t=−3.01) | −0.185 (t=−2.80) |
| SP1 | −0.048 (t=−1.17) | −0.059 (t=−1.20) |
| I1 | −0.025 (t=−0.69) | −0.020 (t=−0.41) |
| P1 | −0.031 (t=−1.06) | −0.042 (t=−1.26) |
| T1 | −0.023 (t=−0.40) | −0.043 (t=−0.74) |

**The flagship ghost-game episode shows no outcome effect in 5 of 7 leagues.** In E0 the home win share actually rose in the restart (0.467 vs 0.442 attended, same season). Only the Bundesliga shows a large, significant drop.

### D-B — 2020-21 empty season vs 2015-19 baseline (team-paired)

Significant deficits: E0 −0.104 (t=−3.08), F1 −0.098 (t=−3.18), B1 −0.078 (t=−3.05), E1 −0.073, N1 −0.066. Not significant: D1 −0.052, SP1 −0.015, I1 −0.036, P1 −0.029, SC0 −0.026.

Season-level (unpaired) version: deficits negative in **10/10 leagues** (sign test p=0.001) — 2020-21 saw a common negative shift everywhere, largest in E0 (−0.087) and F1 (−0.082).

### D-C — Eredivisie 2021-22 lockdown (the cleanest within-season episode)

- Lockdown (empty, 2021-11-13..2022-01-24, n=74) vs attended matches from **the same season after reopening** (n≈120): −0.121 (t=−1.84, 18 teams).
- vs 2015-19 baseline: −0.156 (t=−3.13).
- **⅓-capacity window (n=60) vs baseline: +0.022 (t=0.61) — no deficit at all.**

### R1/R2 — the design distinction, quantified

- **R1 (within-league-season):** league-season FE + home-team FE + away-team FE, crowd effects identified only from matches inside the same league-season under different regimes (19 mixed league-seasons, n=6,814): empty −0.024 (perm p=0.14); margin −0.11 goals (p=0.09). Restricted to 2019-20 restarts (n=3,484): −0.013 (perm p=0.50).
- **R2 (cross-season, the literature's standard):** league + season + home + away FE, full sample (n=36,247): empty −0.040 (perm p=0.045); margin −0.17 goals (p=0.020).
- **Placebo:** fake 56-day "empty" windows placed at random in 2015-19 attended seasons, same R1 design, 200 reps: β mean −0.0002, sd 0.008, 95th pct |β| 0.013. R2's −0.040 is ~5 placebo-SD; R1's −0.024 is ~3.

**The cross-season estimate is ~1.7× the within-season estimate.** R2 is significant; R1 is not. The gap is the cross-season component: ordinary season-to-season drift, season-phase composition, and squad turnover absorbed into the crowd coefficient.

### The volatility benchmark

Across 90 complete-season year-over-year transitions (11 leagues): mean change −0.002, **SD 0.029, max |change| 0.059**. E0 2020-21 (−0.087) exceeds all 90 transitions — 2020-21 was genuinely anomalous in every league. But every *individual league* estimate in the range −0.03 to −0.05 — the bulk of published league-level findings — lies within one ordinary SD, i.e. within the drift a league routinely exhibits with no intervention at all.

### Mechanisms: referee favoritism responds everywhere; outcomes respond somewhere

Home-minus-away gaps, attended → empty:

- **Foul gap** (referee/behavior favoritism): E0 −0.64→−0.10, E1 −1.20→+0.12, D1 −0.65→+0.27, SP1 −0.38→+0.41, I1 −0.43→+0.66, P1 −0.21→+0.53, T1 +0.21→+0.33. **7/7 restart leagues** move toward "no home favoritism" (the Turkish gap was already positive).
- **Shot gap** roughly halves everywhere (E0 +2.28→+0.55; SP1 +2.84→+0.95; ...).
- The Eredivisie 2021-22 sequence is the cleanest natural dose-response: foul gap −0.99 (attended) → +0.28 (empty) → −1.38 (⅓ capacity), shot gap +3.44 → +1.49 → +3.31, and outcomes −0.121 (empty) → +0.022 (⅓). Mechanism and outcome both track the crowd.
- But in England 2020-21, the referee gap stays flipped through the season (foul +0.74 vs attended-era −0.60) with no recovery in the 2,000-fan December window (limited foul +0.40, card −0.30) — while outcomes only partially recover (December −0.059 vs empty-month mean ≈ −0.08).

### Missing distinctions tested with discriminating tests

1. **Within-season vs cross-season identification.** The distinction changes the answer: −0.024 (ns) vs −0.040 (p=0.045), with a placebo distribution showing why. Tested, not assumed.
2. **Ordinary volatility as the null yardstick.** Tested on 90 independent transitions; many published league estimates fall inside ordinary drift.
3. **Episode specificity.** At identical crowd condition (zero attendance), effects range from +0.006 (E0 restart) to −0.137 (D1 restart) and from −0.012 (D1 2020-21) to −0.121 (N1 lockdown) — *within the same leagues across adjacent windows*. Tested against independent episodes (N1 lockdown, D1 2021-22, 2021-22 recovery season): the German restart effect does not replicate in Germany's own second zero-crowd season (−0.012) or in the Dutch lockdown (which shows its own effect), i.e. the largest within-season effect is episode-specific, not a stable treatment effect.
4. **Dose-response is country-inconsistent.** Netherlands: 0 fans −0.13/−0.16, ⅓ capacity +0.02 (full recovery). England: 2,000 fans ≈ no recovery (−0.059 vs −0.085); 10,000 (n=20) +0.033. Italy/Spain small-crowd windows look *worse* than empty (confounded by end-of-season timing, tiny n).
5. **Substitution-rule confound (5 subs everywhere at restarts; England alone reverted to 3 in 2020-21).** 3-sub leagues mean deficit −0.089 (n=2) vs 5-sub −0.050 (n=8), but F1 (−0.098) is a 5-sub league; the within-England contrast (restart 5-sub −0.014 vs 2020-21 3-sub −0.104) is confounded with episode length. **Inconclusive** — reported as a caveat on any cross-league pooling, not as a finding.
6. **Month-alignment.** 2020-21 deficits persist across all months (pooled monthly z between −1.0 and −3.1; E0 negative in 9/9 months); the deficit is not a start-of-season artifact, and the December partial-crowd window does not visibly separate from empty neighbors in England.

## 6. What was actually discovered

Previously known (with sources): crowd absence reduces referee favoritism toward home teams (Pettersson-Lidbom & Priks 2010; Leitner & Richlan 2021; many others); home shot/foul advantages shrink in ghost games; league heterogeneity exists (Fischer & Haucap 2021 found only Bundesliga significant; Bryson et al. 2021 no robust outcome effect; Hill & Van Yperen 2021: Spain/Italy/England maintain, Germany flips; Benz & Lopez 2023 "very mixed"); a 2024 study found German 2020-21 HA recovered (arXiv 2411.12509, whose review notes the 2019/20 effect dies under match fixed effects).

Found in this investigation (and, after targeted searching, not found stated elsewhere):

1. **The within-season vs cross-season gap, quantified across 7 restart leagues:** the standard cross-season design returns ≈2× the within-season estimate (−0.040 vs −0.024 pooled; −0.013 restart-only), with the gap demonstrated rather than conjectured (placebo distribution, permutation inference, same FE structure, same data).
2. **The volatility benchmark:** the ordinary year-over-year SD of league home share is ±0.029 with max observed |change| 0.059 (n=90 complete-season transitions) — so the modal published league-level "decline" is within ordinary drift, while 2020-21 as a *season* (10/10 negative, E0 beyond all 90 transitions) is genuinely anomalous. The two statements together reframe the literature: what needs explanation is the common 2020-21 shift plus a few large episodes, not a uniform "consistent decline".
3. **The mechanism–outcome dissociation:** the referee/behavior favoritism channel responds to crowd absence in 7/7 leagues and persists through 2020-21, including episodes with zero outcome effect (E0 restart: favoritism collapses while home share rises). Crowd absence reliably removes one *component* of home advantage while outcome-level HA sometimes persists.
4. **Country-inconsistent dose-response:** full recovery at ⅓ capacity (Netherlands) vs no recovery at ~5% capacity (England) in adjacent seasons.

What would invalidate each: (1) an error in the regime classification or FE construction (mitigated: verified policy dates, permutation inference, results robust to lsFE-only variant); a selective mixed-exclusion (mitigated: exclusions are conservative and logged); (2) the benchmark itself being contaminated by COVID seasons (mitigated: complete-season filter, COVID transitions excluded by construction — they are the treated units); (3) foul/card gaps reflecting player behavior rather than refereeing (cannot be separated without referee identities; the dissociation claim is about the *channel aggregate*); (4) small-window noise (the NL/EN contrast rests on n=60 and n=77 windows; it is suggestive, not definitive).

Originality status: claims 1–2 appear to be new syntheses; 3 and 4 are new observations built from components that are individually known. None rises above the level of a solid empirical note in a sports-statistics venue. This is stated plainly: **the published phenomena were mostly already known qualitatively; the contribution is the quantified design diagnosis.**

## 7. Adjudication — would standard methodology have found it?

- **Conventional DiD / FE regression (strongest implementation = R2 itself):** returns −0.040, p=0.045 — significant, publishable, and *inflated*. The artifact is invisible inside the paradigm that produces it, because the missing distinction is between identification sources, not between specifications.
- **Model criticism / placebo testing:** a practitioner who ran the ordinary-volatility benchmark or season-permutation placebos *would* have found most of this — the tools are standard. The reviews claiming "consistent decline" did not run them. This is the sharpest adjudication result: the discovery required no new statistics, only the discipline of benchmarking the estimated effect size against the quantity's own ordinary variation.
- **Causal discovery:** crowd absence is collinear with the 2020-21 season within league; on cross-season observational data no CI-based algorithm can separate "crowds cause HA" from "2020-21 was different". Identification exists only in within-league-season variation (restarts, lockdowns, partial openings) — exploiting that *is* the design insight. Causal discovery adds nothing beyond R1 here.
- **Active learning:** the maximal-information experiments are precisely the ones time provided — second zero-crowd episodes (N1 2021-22, D1 2021-22) and partial-crowd windows. They arrived only in 2021-22. An agent running in mid-2020 could not have bought this information; the binding constraint was data availability plus the design insight, not inference budget.
- **Verdict for C13:** in this instance, the discovery gap was not computational or statistical. It was (a) choosing the comparison that gives the treatment within-unit variation, (b) benchmarking against the response's own natural variability, and (c) requiring mechanism–outcome coherence. None of these is implemented by current "stronger model criticism" tooling by default.

## 8. Implications for theories of intelligence (post-investigation only)

Stated at the strength the evidence supports:

1. The decisive moves in this discovery were **representational choices**: the unit of analysis (league-season rather than league), the null yardstick (the quantity's own ordinary drift), and the coherence demand (mechanism and outcome must move together). These are epistemic practices, not algorithms; C13's "missing distinction" was found by construction of a comparison, not by search over hypotheses.
2. A field-level failure mode was reproduced under controlled conditions: the literature converged on a cross-season design because it maximizes sample size, and the design itself inflates the effect ~2× while remaining internally significant. Nothing in the standard toolkit flags this; only the design distinction does. This is a concrete instance of C13's premise — a consequential distinction not supplied by the task.
3. No claim is made that these observations constitute progress on a theory of intelligence. They are one documented case study of discovery and non-discovery, usable as a calibration target for any future formal or computational account of what the discovery step required.

## 9. Failure statement

**No foundational breakthrough in the philosophy of AI was achieved in this phase.** The investigation produced: verified quantitative corrections to one empirical literature (Section 6, items 1–2, apparently new; 3–4, new syntheses of known parts); a documented demonstration that standard diagnostics reproduce the artifact while the design distinction removes it (Section 7); and a case-study calibration for C13. The C13 research gate (current-state.md) remains unmet: no result yet shows a capability that is impossible or provably costlier for strong existing methods.

## 10. Sources

See [wiki/sources.md](../wiki/sources.md) S23–S31. Crowd-policy dates verified against contemporaneous reporting (government announcements and stadium-business press); the Dutch and Italian 2021-22 dates were re-verified and corrected mid-investigation (documented in the raw evidence file). The dataset's stat columns (fouls/cards/shots) have partial coverage before 2010 and for some divisions; all mechanism tables use 2019-20+ windows where coverage is complete.
