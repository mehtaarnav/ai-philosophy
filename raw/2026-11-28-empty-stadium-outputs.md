# 2026-11-28 — Empty-stadium home-advantage investigation: analysis outputs (raw evidence)

Provenance: produced by `experiments/empty_stadium/analyze*.py` on 2026-11-28, run in one session
against `xgabora/Club-Football-Match-Data` `data/Matches.csv` (clone at `/workspace/club-football`),
divisions E0,E1,D1,SP1,I1,F1,N1,P1,T1,SC0,B1, seasons 2015-16..2024-25 (some tables 2012-13..2025-26).
Crowd-regime classification: `experiments/empty_stadium/load.py` rule list `R`; policy dates verified
against contemporaneous reporting (see [research/phase-xxi.md](../research/phase-xxi.md) source list).
Known limitation of the outputs below: `analyze4` window z-scores use full-season league SD as yardstick,
which is the wrong noise scale for 60-110-match windows; the regression + permutation results in
`analyze5` are the authoritative inference. Earlier `analyze5`/`analyze6` drafts with pre-fix Eredivisie
2021-22 rules were superseded; the outputs below are the final runs.


## analyze1.py
```
=== Home points share (attended matches only) ===
league season n hw_rate share margin
B1 2017-18 240 0.425 0.517 +0.254
B1 2018-19 240 0.454 0.536 +0.258
B1 2019-20 232 0.483 0.556 +0.444
B1 2022-23 306 0.441 0.515 +0.265
B1 2023-24 312 0.446 0.532 +0.362
B1 2024-25 312 0.439 0.535 +0.429
B1 2025-26 160 0.406 0.502 +0.263
D1 2017-18 306 0.454 0.545 +0.408
D1 2018-19 306 0.451 0.531 +0.402
D1 2019-20 221 0.430 0.502 +0.231
D1 2021-22 226 0.465 0.543 +0.412
D1 2022-23 306 0.474 0.556 +0.539
D1 2023-24 306 0.438 0.526 +0.395
D1 2024-25 306 0.386 0.471 +0.134
D1 2025-26 135 0.444 0.519 +0.252
E0 2017-18 380 0.455 0.542 +0.384
E0 2018-19 380 0.476 0.539 +0.316
E0 2019-20 285 0.442 0.526 +0.260
E0 2021-22 380 0.429 0.506 +0.208
E0 2022-23 380 0.484 0.561 +0.416
E0 2023-24 380 0.461 0.532 +0.321
E0 2024-25 380 0.408 0.489 +0.092
E0 2025-26 186 0.468 0.543 +0.355
E1 2017-18 552 0.431 0.521 +0.270
E1 2018-19 552 0.435 0.533 +0.361
E1 2019-20 443 0.424 0.517 +0.208
E1 2021-22 552 0.446 0.530 +0.321
E1 2022-23 552 0.411 0.501 +0.217
E1 2023-24 552 0.446 0.524 +0.283
E1 2024-25 550 0.458 0.553 +0.422
E1 2025-26 286 0.434 0.524 +0.213
F1 2017-18 380 0.455 0.539 +0.339
F1 2018-19 380 0.432 0.528 +0.384
F1 2019-20 276 0.478 0.562 +0.449
F1 2021-22 90 0.467 0.544 +0.400
F1 2022-23 380 0.429 0.510 +0.171
F1 2023-24 306 0.392 0.480 +0.196
F1 2024-25 305 0.469 0.537 +0.246
F1 2025-26 144 0.514 0.586 +0.576
G1 2017-18 240 0.454 0.554 +0.417
G1 2018-19 239 0.485 0.562 +0.452
G1 2019-20 182 0.484 0.571 +0.582
G1 2021-22 240 0.425 0.508 +0.242
G1 2024-25 156 0.442 0.504 +0.186
G1 2025-26 104 0.433 0.510 +0.308
I1 2017-18 380 0.432 0.504 +0.234
I1 2018-19 380 0.437 0.532 +0.287
I1 2019-20 250 0.400 0.476 +0.152
I1 2021-22 85 0.400 0.471 +0.035
I1 2022-23 380 0.424 0.511 +0.263
I1 2023-24 380 0.418 0.517 +0.258
I1 2024-25 380 0.397 0.492 +0.118
I1 2025-26 166 0.392 0.486 +0.169
N1 2017-18 306 0.448 0.527 +0.307
N1 2018-19 306 0.503 0.569 +0.546
N1 2019-20 228 0.513 0.585 +0.658
N1 2021-22 100 0.440 0.510 +0.350
N1 2022-23 306 0.448 0.527 +0.402
N1 2023-24 306 0.431 0.514 +0.294
N1 2024-25 306 0.454 0.538 +0.405
N1 2025-26 152 0.467 0.546 +0.322
P1 2017-18 306 0.516 0.583 +0.438
P1 2018-19 306 0.467 0.535 +0.346
P1 2019-20 211 0.398 0.483 +0.137
P1 2022-23 306 0.490 0.550 +0.337
P1 2023-24 306 0.435 0.516 +0.304
P1 2024-25 306 0.431 0.517 +0.235
P1 2025-26 142 0.366 0.458 +0.148
SC0 2017-18 228 0.408 0.490 +0.193
SC0 2018-19 228 0.456 0.525 +0.404
SC0 2019-20 177 0.441 0.527 +0.373
SC0 2021-22 222 0.428 0.520 +0.324
SC0 2022-23 228 0.518 0.576 +0.465
SC0 2023-24 228 0.430 0.519 +0.276
SC0 2024-25 200 0.465 0.538 +0.430
SC0 2025-26 116 0.405 0.511 +0.319
SP1 2017-18 380 0.471 0.546 +0.400
SP1 2018-19 380 0.442 0.539 +0.318
SP1 2019-20 264 0.481 0.574 +0.500
SP1 2022-23 380 0.479 0.557 +0.397
SP1 2023-24 380 0.439 0.533 +0.324
SP1 2024-25 380 0.445 0.530 +0.287
SP1 2025-26 171 0.474 0.558 +0.392
T1 2017-18 306 0.500 0.575 +0.412
T1 2018-19 306 0.448 0.545 +0.399
T1 2019-20 219 0.420 0.511 +0.370
T1 2022-23 342 0.450 0.521 +0.284
T1 2023-24 380 0.455 0.543 +0.358
T1 2024-25 314 0.478 0.558 +0.382
T1 2025-26 153 0.366 0.468 +0.013

=== Empty-stadium comparison (match-level means) ===
league regime n hw_rate share margin
E0 attended 3511 0.452 0.531 +0.301
E0 empty 395 0.392 0.462 +0.063
E1 attended 5143 0.437 0.527 +0.303
E1 empty 573 0.391 0.475 +0.138
D1 attended 2724 0.448 0.529 +0.360
D1 empty 335 0.406 0.489 +0.179
SP1 attended 3095 0.464 0.549 +0.384
SP1 empty 480 0.417 0.511 +0.225
I1 attended 3161 0.430 0.515 +0.249
I1 empty 451 0.424 0.503 +0.237
F1 attended 3021 0.449 0.533 +0.342
F1 empty 370 0.381 0.464 +0.049
N1 attended 2622 0.461 0.539 +0.400
N1 empty 272 0.404 0.489 +0.165
P1 attended 2495 0.449 0.527 +0.309
P1 empty 356 0.427 0.509 +0.154
T1 attended 2632 0.455 0.538 +0.342
T1 empty 72 0.458 0.537 +0.250
SC0 attended 2083 0.438 0.519 +0.309
SC0 empty 228 0.386 0.469 +0.114
B1 attended 2282 0.453 0.537 +0.359
B1 empty 306 0.402 0.478 +0.098
```

## analyze2.py
```
=== D-A: 2019-20 within-season, attended(before 2020-03-08) vs empty restart, per-team paired ===
league n_teams mean_diff(share) sd t signs+
E0 19 -0.0135 0.1883 t=-0.31 10/19
E1 23 -0.0720 0.2725 t=-1.27 8/23
D1 16 -0.1577 0.2094 t=-3.01 4/16
SP1 19 -0.0482 0.1789 t=-1.17 7/19
I1 18 -0.0248 0.1520 t=-0.69 6/18
P1 16 -0.0309 0.1169 t=-1.06 7/16
T1 16 -0.0234 0.2312 t=-0.40 8/16

=== D-A phase-controlled: only baseline matchdays in the restart's matchday range ===
E0 17 -0.0049 0.2178 t=-0.09 10/17
E1 21 -0.1368 0.2880 t=-2.18 8/21
D1 16 -0.1847 0.2643 t=-2.80 4/16
SP1 19 -0.0590 0.2140 t=-1.20 7/19
I1 18 -0.0202 0.2068 t=-0.41 9/18
P1 16 -0.0419 0.1335 t=-1.26 6/16
T1 16 -0.0428 0.2321 t=-0.74 7/16

=== D-B: 2020-21 empty window vs 2015-19 baseline, per-team paired ===
E0 18 -0.1044 0.1438 t=-3.08 4/18
E1 19 -0.0734 0.1301 t=-2.46 5/19
D1 16 -0.0521 0.1417 t=-1.47 5/16
SP1 18 -0.0145 0.1312 t=-0.47 8/18
I1 19 -0.0364 0.1235 t=-1.29 6/19
F1 18 -0.0981 0.1309 t=-3.18 3/18
N1 17 -0.0658 0.1114 t=-2.43 4/17
P1 15 -0.0286 0.1181 t=-0.94 5/15
SC0 12 -0.0259 0.1458 t=-0.62 3/12
B1 17 -0.0776 0.1049 t=-3.05 3/17

=== D-C: Eredivisie 2021-22 lockdown window vs same-season attended (within-season) ===
N1 18 -0.1207 0.2780 t=-1.84 9/18
```

## analyze3.py
```
=== E0 home points share per regime ===
E0 2015-16 attended 380 0.507 +0.284
E0 2016-17 attended 380 0.566 +0.395
E0 2017-18 attended 380 0.542 +0.384
E0 2018-19 attended 380 0.539 +0.316
E0 2019-20 attended 285 0.526 +0.260
E0 2019-20 empty 92 0.540 +0.370
E0 2020-21 empty 303 0.438 -0.030
E0 2020-21 limited 77 0.506 +0.169
E0 2021-22 attended 380 0.506 +0.208
E0 2022-23 attended 380 0.561 +0.416
E0 2023-24 attended 380 0.532 +0.321
E0 2024-25 attended 380 0.489 +0.092
E0 2025-26 attended 186 0.543 +0.355

=== 2019-20 E0: home share by matchday (attended vs restart) ===
MD1-9 attended 30 0.422
MD10-19 attended 39 0.607
MD20-29 attended 39 0.530
MD30-38 attended 32 0.490

=== Baseline: home share by matchday range, attended 2015-19 ===
MD1-9 29 0.322
MD10-19 40 0.533
MD20-29 40 0.458
MD30-38 39 0.513

=== Mechanism: home-minus-away gaps, E0+D1+SP1 (2015-19 attended vs 2020-21 empty) ===
E0 nA=1520 nE=303 hcard: -0.15 -> +0.05 hfoul: -0.60 -> +0.74 hshot: +2.81 -> +1.38
E1 nA=2208 nE=465 hcard: -0.35 -> +0.04 hfoul: -0.61 -> +0.31 hshot: +2.58 -> +0.94
D1 nA=1224 nE=253 hcard: -0.30 -> -0.12 hfoul: -0.72 -> -0.16 hshot: +2.42 -> +1.11
SP1 nA=1520 nE=370 hcard: -0.26 -> -0.15 hfoul: +0.05 -> +0.04 hshot: +3.10 -> +1.44
I1 nA=1520 nE=327 hcard: -0.30 -> -0.02 hfoul: -0.15 -> -0.08 hshot: +2.41 -> +1.20

=== 2019-20 mechanism (within-season): E0+D1 ===
E0 nA=285 nE=92 hcard: -0.24 -> +0.03 hfoul: -0.64 -> -0.10 hshot: +2.28 -> +0.55
D1 nA=221 nE=82 hcard: -0.41 -> +0.17 hfoul: -0.65 -> +0.27 hshot: +2.31 -> +1.57
SP1 nA=264 nE=110 hcard: -0.20 -> +0.35 hfoul: -0.38 -> +0.41 hshot: +2.84 -> +0.95
I1 nA=250 nE=124 hcard: -0.39 -> +0.11 hfoul: -0.43 -> +0.66 hshot: +2.23 -> +0.79

=== Ordinary-season volatility benchmark: SD of year-over-year change in league home share ===
n=110 mean=-0.0010 sd=0.0322

=== Sub-rule contrast 2020-21 (paired diffs from D-B, restated) ===
3-sub leagues (E0, E1): -0.104, -0.073
5-sub leagues (D1, SP1, I1, F1): -0.052, -0.015, -0.036, -0.098
```

## analyze4.py
```
=== Window-level deficits vs league attended mean (share) ===
window n deficit share z sd_league
E0 2019-20 restart (0 fans)              n=  92 deficit=+0.006 z=+0.22
E1 2019-20 restart (0 fans)              n= 108 deficit=-0.069 z=-3.56
D1 2019-20 restart (0 fans)              n=  82 deficit=-0.137 z=-4.25
SP1 2019-20 restart (0 fans)             n= 110 deficit=-0.046 z=-3.69
I1 2019-20 restart (0 fans)              n= 124 deficit=-0.006 z=-0.27
P1 2019-20 restart (0 fans)              n=  90 deficit=-0.006 z=-0.26
T1 2019-20 restart (0 fans)              n=  72 deficit=-0.009 z=-0.45
E0 2020-21 empty (0 fans)                n= 303 deficit=-0.096 z=-3.50
E1 2020-21 empty (0 fans)                n= 465 deficit=-0.050 z=-2.61
D1 2020-21 empty (0 fans)                n= 253 deficit=-0.012 z=-0.37
SP1 2020-21 empty (0 fans)               n= 370 deficit=-0.032 z=-2.53
I1 2020-21 empty (0 fans)                n= 327 deficit=-0.024 z=-1.06
F1 2020-21 empty (0 fans)                n= 370 deficit=-0.063 z=-2.21
N1 2020-21 empty (0 fans)                n= 272 deficit=-0.045 z=-2.67
P1 2020-21 empty (0 fans)                n= 266 deficit=-0.033 z=-1.38
SC0 2020-21 empty (0 fans)               n= 228 deficit=-0.049 z=-1.51
B1 2020-21 empty (0 fans)                n= 306 deficit=-0.060 z=-2.57
D1 2020-21 Sep-Oct (~10% caps)           n=  53 deficit=-0.066 z=-2.04
E0 2020-21 Dec (2k home fans ~5%)        n=  77 deficit=-0.027 z=-0.99
E1 2020-21 Dec (2k home fans ~5%)        n=  86 deficit=+0.053 z=+2.75
I1 2020-21 late (~25-50%)                n=  53 deficit=-0.063 z=-2.83
F1 2020-21 May (35%/5k)                  n=  10 deficit=-0.327 z=-11.48
SP1 2020-21 final (~few %)               n=  10 deficit=-0.146 z=-11.70
E0 2020-21 May (10k/25% home-only)       n=  20 deficit=+0.033 z=+1.20
N1 2021-22 lockdown (0 fans)             n=  74 deficit=-0.129 z=-7.57
D1 2021-22 Dec (2G+ ~50%)                n=  71 deficit=+0.014 z=+0.42

=== Pooled: zero-crowd restart windows (2019-20) ===
n=678 weighted deficit=-0.0369; league values: ['E0:+0.006', 'E1:-0.069', 'D1:-0.137', 'SP1:-0.046', 'I1:-0.006', 'P1:-0.006', 'T1:-0.009']

=== Pooled: zero-crowd 2020-21 windows ===
n=3160 weighted deficit=-0.0471; league values: ['E0:-0.096', 'E1:-0.050', 'D1:-0.012', 'SP1:-0.032', 'I1:-0.024', 'F1:-0.063', 'N1:-0.045', 'P1:-0.033', 'SC0:-0.049', 'B1:-0.060']

=== Pooled: partial-crowd windows ===
n=380 weighted deficit=-0.0196; league values: ['D1:-0.066', 'E0:-0.027', 'E1:+0.053', 'I1:-0.063', 'F1:-0.327', 'SP1:-0.146', 'E0:+0.033', 'D1:+0.014']
```

## analyze5.py
```
sample: 36247 matches, statuses: {'attended': 30958, 'empty': 3912, 'limited': 1377}

R1 within-league-season design: 19 mixed league-seasons, n=6814
R1 3-wayFE [share] n=6814 empty_beta=-0.0242 (perm p=0.136) limited_beta=-0.0063 (perm p=0.794)
R1 3-wayFE [margin] n=6814 empty_beta=-0.1147 (perm p=0.086) limited_beta=+0.0043 (perm p=0.960)
R1 lsFE-only [share] n=6814 empty_beta=-0.0241 (perm p=0.186) limited_beta=-0.0043 (perm p=0.864)

R1 restricted to 2019-20 restart seasons: n=3484
R1 restart [share] n=3484 empty_beta=-0.0131 (perm p=0.503) limited_beta=+0.0000 (perm p=1.000)

R1 restricted to 2020-21: n=2989
R1 2020-21 [share] n=2989 empty_beta=-0.0093 (perm p=0.421) limited_beta=+0.0093 (perm p=0.421)

R2 cross-season design: n=36247
R2 4-wayFE [share] n=36247 empty_beta=-0.0404 (perm p=0.045) limited_beta=-0.0141 (perm p=0.358)
R2 4-wayFE [margin] n=36247 empty_beta=-0.1687 (perm p=0.020) limited_beta=-0.0046 (perm p=0.915)

Placebo: random fake empty windows (56 days) in 2015-19 attended matches
placebo beta: mean=-0.0002 sd=0.0080 q95=+0.0130 q99=+0.0181 min=-0.0248 max=+0.0183

D-C: N1 2021-22 lockdown (empty) vs 2015-19 attended baseline, team-paired
N1 lockdown n=61 vs n=1224: teams=17 mean_diff=-0.1104 t=-1.84

Substitution-rule contrast: 2020-21 season deficits vs own 2015-19 baseline (team-paired)
  E0 3-sub: -0.1044 (teams=18)
  E1 3-sub: -0.0734 (teams=19)
  D1 5-sub: -0.0521 (teams=16)
  SP1 5-sub: -0.0145 (teams=18)
  I1 5-sub: -0.0364 (teams=19)
  F1 5-sub: -0.0981 (teams=18)
  N1 5-sub: -0.0658 (teams=17)
  P1 5-sub: -0.0286 (teams=15)
  SC0 5-sub: -0.0259 (teams=12)
  B1 5-sub: -0.0776 (teams=17)
3-sub mean -0.0889  5-sub mean -0.0499

Within-England contrast (both empty):
  E0 2019-20 restart (5-sub, empty): -0.0135
  E0 2020-21 (3-sub, empty): -0.1044
```

## analyze6.py
```
=== D-C final: N1 2021-22 lockdown (empty Nov13-Jan24) vs (a) attended Feb25+ same season, (b) 2015-19 ===
lockdown n=74, attended-2022 n=1170, baseline n=1224
vs same season: (18, -0.1251867477565214, -2.4141530137168936)
vs 2015-19:     (17, -0.15617070357554785, -3.1338039531014044)
limited (1/3 cap) vs 2015-19: (16, 0.02152777777777778, 0.6075942301948511) n_limited=60

=== 2021-22 season deficits vs 2015-19 (team-paired, home share) — partial/limited-crowd season ===
  E0 n=380 {'attended': 380} deficit=-0.0340 t=-1.13
  E1 n=552 {'attended': 552} deficit=-0.0162 t=-0.63
  D1 n=297 {'attended': 226, 'limited': 71} deficit=-0.0096 t=-0.35
  SP1 n=335 {'limited': 335} deficit=-0.0058 t=-0.22
  I1 n=380 {'limited': 295, 'attended': 85} deficit=-0.0568 t=-1.53
  F1 n=377 {'limited': 287, 'attended': 90} deficit=-0.0132 t=-0.40
  N1 n=200 {'empty': 74, 'limited': 26, 'attended': 100} deficit=-0.0671 t=-1.88
  SC0 n=222 {'attended': 222} deficit=+0.0164 t=+0.47

=== Mechanism recovery test: home-foul / home-card / home-shot gaps by regime, within league-seasons having >1 regime ===
league-season          n_att n_emp n_lim |             foul A->E->L |           card A->E->L |           shot A->E->L
D1 2019-20             221    82     0 |         -0.65/+0.27/+nan |       -0.41/+0.17/+nan |       +2.31/+1.57/+nan
D1 2020-21               0   253    53 |         +nan/-0.16/-1.40 |       +nan/-0.12/-0.15 |       +nan/+1.11/+2.08
E0 2019-20             285    92     0 |         -0.64/-0.10/+nan |       -0.24/+0.03/+nan |       +2.28/+0.55/+nan
E0 2020-21               0   303    77 |         +nan/+0.74/+0.40 |       +nan/+0.05/-0.30 |       +nan/+1.38/+1.75
E1 2019-20             443   108     0 |         -1.20/+0.12/+nan |       -0.43/-0.05/+nan |       +2.07/+1.56/+nan
E1 2020-21               0   465    86 |         +nan/+0.31/+1.05 |       +nan/+0.04/-0.16 |       +nan/+0.94/+1.40
F1 2020-21               0   370    10 |         +nan/+0.46/+2.40 |       +nan/+0.02/+0.00 |       +nan/+1.93/+0.30
I1 2019-20             250   124     0 |         -0.43/+0.66/+nan |       -0.39/+0.11/+nan |       +2.23/+0.79/+nan
I1 2020-21               0   327    53 |         +nan/-0.08/-0.53 |       +nan/-0.02/-0.04 |       +nan/+1.20/+1.98
N1 2020-21               0   272    34 |         +nan/+0.48/-1.24 |       +nan/+0.01/-0.15 |       +nan/+1.18/+3.76
N1 2021-22             100    74    26 |        -0.99/+0.28/-1.38 |      -0.27/-0.03/-0.15 |      +3.44/+1.49/+3.31
P1 2019-20             211    90     0 |         -0.21/+0.53/+nan |       -0.37/+0.44/+nan |       +2.20/+0.93/+nan
P1 2020-21               0   266    40 |         +nan/+0.40/+0.33 |       +nan/-0.03/+0.53 |       +nan/+1.66/+1.18
SP1 2019-20             264   110     0 |         -0.38/+0.41/+nan |       -0.20/+0.35/+nan |       +2.84/+0.95/+nan
SP1 2020-21               0   370    10 |         +nan/+0.04/+2.00 |       +nan/-0.15/+0.00 |       +nan/+1.44/+3.10
T1 2019-20             219    72     0 |         +0.21/+0.33/+nan |       -0.24/+0.22/+nan |       +2.56/+0.90/+nan

=== E0 2020-21 month-by-month home share (phase check for the -0.096) ===
  2020-09: n= 28 share=0.345
  2020-10: n= 34 share=0.461
  2020-11: n= 36 share=0.472
  2020-12: n= 57 share=0.485
  2021-01: n= 50 share=0.440
  2021-02: n= 52 share=0.462
  2021-03: n= 33 share=0.444
  2021-04: n= 39 share=0.453
  2021-05: n= 51 share=0.458

=== Sign test: 2020-21 home-share deficit vs 2015-19, all 10 leagues (season-level means, unpaired) ===
  E0: 2020-21 0.452 vs 2015-19 0.538 diff -0.0866
  E1: 2020-21 0.494 vs 2015-19 0.530 diff -0.0361
  D1: 2020-21 0.510 vs 2015-19 0.541 diff -0.0313
  SP1: 2020-21 0.511 vs 2015-19 0.550 diff -0.0390
  I1: 2020-21 0.493 vs 2015-19 0.534 diff -0.0406
  F1: 2020-21 0.457 vs 2015-19 0.539 diff -0.0818
  N1: 2020-21 0.497 vs 2015-19 0.540 diff -0.0436
  P1: 2020-21 0.499 vs 2015-19 0.542 diff -0.0428
  SC0: 2020-21 0.469 vs 2015-19 0.499 diff -0.0296
  B1: 2020-21 0.478 vs 2015-19 0.548 diff -0.0701
  sign test: 10/10 negative, p(one-sided) = 0.0010

=== Ordinary volatility benchmark recomputed with fixed loader ===
n=136 league-season transitions, mean=-0.0030, sd=0.0314
transitions with |change| >= 0.096 (E0 2020-21 size): 0/136
```

## analyze7.py
```
=== Month-aligned 2020-21 deficits (home share, vs attended baseline same calendar month) ===
lg        Sep     Oct     Nov     Dec     Jan     Feb     Mar     Apr     May
E0     -0.167   -0.077   -0.055   -0.059   -0.077   -0.081   -0.123   -0.083   -0.107 
E1     -0.055   -0.067   +0.034   +0.020   -0.082   -0.012   -0.068   -0.075   -0.017 
D1     -0.098   -0.027   -0.188   -0.158   +0.065   -0.061   +0.028   +0.089   +0.044 
SP1    -0.062   -0.079   -0.078   -0.015   -0.102   -0.038   +0.095   -0.065   -0.027 
I1     -0.091   -0.030   -0.158   -0.077   +0.068   +0.054   -0.029   +0.037   -0.072 
F1     +0.090   -0.010   -0.142   -0.153   -0.039   -0.106   -0.044   -0.076   -0.113 
N1     +0.027   -0.062   +0.003   -0.115   -0.052   +0.004   -0.052   -0.111   +0.043 
P1     -0.147   -0.079   +0.138   -0.057   +0.012   -0.018   -0.054   -0.031   -0.088 
T1        .        .        .        .        .        .        .        .        .   
SC0    -0.088   +0.002   -0.011   -0.114   -0.023   -0.034   +0.110   -0.028   -0.146 
B1     +0.074   +0.033   -0.178   -0.028   -0.032   -0.136   +0.009   -0.021      .   

early (Sep-Oct) deficits: mean=-0.0457 sd=0.0665 n=20 t=-3.07
late (Mar-May) deficits:  mean=-0.0337 sd=0.0673 n=29 t=-2.70

=== Pooled: is the 2020-21 deficit flat across the season? deficit by month (all leagues) ===
  month  9: n= 254 deficit=-0.0412 se=0.0285 z=-1.45
  month 10: n= 347 deficit=-0.0464 se=0.0232 z=-2.00
  month 11: n= 337 deficit=-0.0660 se=0.0237 z=-2.78
  month 12: n= 481 deficit=-0.0631 se=0.0201 z=-3.14
  month  1: n= 495 deficit=-0.0246 se=0.0200 z=-1.23
  month  2: n= 448 deficit=-0.0417 se=0.0209 z=-2.00
  month  3: n= 316 deficit=-0.0249 se=0.0248 z=-1.00
  month  4: n= 421 deficit=-0.0365 se=0.0219 z=-1.67
  month  5: n= 339 deficit=-0.0548 se=0.0243 z=-2.25
```
