# Empty-stadium home-advantage investigation (Phase XXI)

Reproduces and stress-tests the published "empty stadiums reduced home advantage" result from raw
match data, without being told in advance which failure to look for. Companion document:
[research/phase-xxi.md](../../research/phase-xxi.md). Raw outputs:
[raw/2026-11-28-empty-stadium-outputs.md](../../raw/2026-11-28-empty-stadium-outputs.md).

## Data

- Source: https://github.com/xgabora/Club-Football-Match-Data, file `data/Matches.csv`
  (~239k matches, 38 divisions, 2000-2026, with shots/fouls/cards/Elo).
- Clone locally, then either `export MATCHES=/path/to/Matches.csv` or edit `SRC` in `load.py`.
- Integrity spot-checks used to trust the file: known score verification (e.g. Aston Villa
  Sheffield United 0-0, 2020-06-17, the documented ghost-game fixture), zero duplicated
  (division, date, home, away) fixtures, exact season completeness counts (E0 380, E1 552, D1 306...).

## Crowd-regime classification

`load.py` maps (division, date) to `attended / empty / limited / mixed` via a hand-built rule list
with verified policy dates (2019-20 restarts behind closed doors; national 2020-21 and 2021-22
window policies; full attendance from 2022-07). `mixed` (unverifiable regional regimes, e.g. Spain
2021-22) is excluded from primary analyses. Substitution-rule facts used: all leagues used 5
substitutions at the 2019-20 restarts; only England reverted to 3 for 2020-21 (E0, E1); 5 became
permanent from 2021-22.

## Analyses (in execution order)

| file | design |
|---|---|
| `analyze1.py` | per-league-season attended home-advantage table (baseline reconstruction) |
| `analyze2.py` | D-A: 2019-20 within-season team-paired attended-vs-empty restart, unadjusted and phase-matched; D-B: 2020-21 empty vs 2015-19; D-C: Eredivisie 2021-22 lockdown vs same-season attended |
| `analyze3.py` | E0 per-regime table; mechanism gaps (home-minus-away fouls/cards/shots); ordinary year-over-year volatility benchmark |
| `analyze4.py` | window-level deficits vs league attended mean (27 regimes), pooled by crowd level (descriptive; see raw-file caveat on z-scores) |
| `analyze5.py` | R1: within-league-season FE regression (league-season + home + away FE), R2: cross-season FE regression (league + season + home + away FE); permutation inference (shuffle crowd labels within league-season); placebo fake 56-day empty windows in 2015-19; substitution-rule contrast |
| `analyze6.py` | N1 lockdown final numbers; 2021-22 deficits; mechanism table by regime (attended→empty→limited); 2020-21 month table; 10/10 sign test; volatility benchmark recomputation |
| `analyze7.py` | month-aligned 2020-21 deficits vs same-calendar-month attended baseline; early vs late season split |

## Headline results

- Cross-season designs (league+season+team FE): empty-beta −0.040 points-share (perm p=0.045);
  margin −0.17 goals (p=0.020). The literature's central design.
- Within-league-season design (same FE set + crowd labels identified within league-season):
  −0.024 (perm p=0.14); restart-only subset −0.013 (p=0.50).
- Ordinary year-over-year SD of league home share (complete seasons, n=90): 0.029, max |change| 0.059;
  E0 2020-21 (−0.087) exceeds all 90, but many published league estimates (−0.03 to −0.05) lie
  within ordinary drift.
- 2020-21 season deficits negative in 10/10 leagues (sign test p=0.001) — a common shift, yet
  within-2020-21 empty-vs-limited gradients are league-inconsistent.
- Zero-crowd episodes are radically heterogeneous: E0 restart +0.006 vs D1 restart −0.137;
  D1 2020-21 −0.012 vs N1 lockdown −0.121/-0.156.
- Referee channel (home-minus-away foul/card gaps) responds toward "no home favoritism" in every
  zero-crowd episode (7/7 restart leagues) including those with no outcome effect.

## Reproduction

```bash
git clone https://github.com/xgabora/Club-Football-Match-Data
cd empty_stadium  # this directory
for a in analyze1 analyze2 analyze3 analyze4 analyze6 analyze7; do python3 $a.py; done
python3 analyze5.py   # slowest (~10 min; permutation inference)
```

Python 3.12, numpy (only for `analyze5.py`'s linear algebra and permutations).
