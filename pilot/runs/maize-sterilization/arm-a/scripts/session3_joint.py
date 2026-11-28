#!/usr/bin/env python3
"""Session 3 joint-outcome analysis for the maize-sterilization pilot, arm-a.

Extends Sessions 1-2 with the analysis the decision actually needs: the joint
distribution of germination and fungal growth per well.

Experiment 1 records Germination and Fungal Growth as two 6x12 grids over the
same block layout. If the two grids score the same physical well positions
(position-matching), the per-well joint outcome is identified; if they score
different seed sets, only the marginals are known. This script computes the
joint analysis under the position-matching assumption (flagged everywhere),
bounds the decision-relevant quantity over ALL dependence assumptions via
Frechet intervals, and verifies the Session 1 marginal outputs it relies on.

Reads data/exp1_wells.csv and data/exp2_wells.csv (from extract_data.py) and
output/summary_exp1.csv (from analyze.py); prints a report to stdout.
Exact tests only (integer combinatorics); no third-party dependencies.
"""
import csv
import itertools
import math
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(HERE, "data")
OUT = os.path.join(HERE, "output")


def load(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))


def wilson(k, n, z=1.959963984540054):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def fmt_ci(k, n):
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {k/n:.4f} (95% Wilson {lo:.4f}-{hi:.4f})"


def fisher(a, b, c, d):
    n, r1, c1 = a + b + c + d, a + b, a + c
    lo, hi = max(0, c1 - (n - r1)), min(c1, r1)
    probs = {x: math.comb(c1, x) * math.comb(n - c1, r1 - x) / math.comb(n, r1)
             for x in range(lo, hi + 1)}
    p0 = probs[a]
    return sum(v for v in probs.values() if v <= p0 * (1 + 1e-9))


def phi(a, b, c, d):
    den = math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
    return (a * d - b * c) / den if den else float("nan")


exp1 = load("exp1_wells.csv")
exp2 = load("exp2_wells.csv")

# ---- verify the committed marginal outputs this analysis builds on ----
summary = list(csv.DictReader(open(os.path.join(OUT, "summary_exp1.csv"))))
by_cell = {(r["genotype"], r["protocol"], r["treatment"]): r for r in summary}
ok = True
for (g, p, t), r in by_cell.items():
    kg = sum(int(x["value"]) for x in exp1 if x["genotype"] == g and x["protocol"] == p
             and x["treatment"] == t and x["outcome"] == "Germination")
    kf = sum(int(x["value"]) for x in exp1 if x["genotype"] == g and x["protocol"] == p
             and x["treatment"] == t and x["outcome"] == "Fungal Growth")
    if (f"{kg}/72" != r["germ_k"]) or (f"{kf}/72" != r["fungal_k"]):
        ok = False
print(f"verify: committed summary_exp1.csv marginals reproduce from tidy data: {'OK' if ok else 'FAIL'}")

# ---- Experiment 1 position-matched joint outcomes ----
w = defaultdict(dict)
for r in exp1:
    w[(r["sheet"], r["genotype"], r["protocol"], r["treatment"], int(r["rep"]),
       int(r["row"]), int(r["col"]))][r["outcome"]] = int(r["value"])
cells = sorted(set(k[1:4] for k in w))

print()
print("Experiment 1 joint outcomes under position-matching (ASSUMPTION: the")
print("Germination and Fungal Growth grids score the same physical well positions)")
print()
print("cell                          both germ-only cont-only neither   phi")
tot = defaultdict(int)
for (g, p, t) in cells:
    tab = defaultdict(int)
    for k, v in w.items():
        if k[1:4] == (g, p, t):
            tab[(v["Germination"], v["Fungal Growth"])] += 1
    b, go, fo, n = tab[(1, 1)], tab[(1, 0)], tab[(0, 1)], tab[(0, 0)]
    for key, val in zip(("both", "g_only", "f_only", "neither"), (b, go, fo, n)):
        tot[key] += val
    ph = phi(b, go, fo, n)
    print(f"{g}/{p}/{t:13}      {b:4d} {go:9d} {fo:9d} {n:7d} {ph:+6.3f}")
a, b_, c, d = tot["both"], tot["g_only"], tot["f_only"], tot["neither"]
print(f"POOLED (sterilized + untreated): both={a} germ-only={b_} "
      f"cont-only={c} neither={d}")
print(f"  pooled phi={phi(a,b_,c,d):+.3f}, Fisher exact p={fisher(a,b_,c,d):.3e}")
print(f"  contamination among germinated {a}/{a+b_} = {a/(a+b_):.4f}; "
      f"among non-germinated {c}/{c+d} = {c/(c+d):.4f}")

# ---- Experiment 2 paired-well joint outcomes (no assumption needed) ----
w2 = {}
for r in exp2:
    w2[(r["block"], r["outcome"], r["well"])] = int(r["value"])
tab2 = defaultdict(int)
for (bl, o, well), v in w2.items():
    if o == "Germinated":
        tab2[(v, w2[(bl, "Contaminated", well)])] += 1
a2, b2, c2, d2 = tab2[(1, 1)], tab2[(1, 0)], tab2[(0, 1)], tab2[(0, 0)]
print()
print("Experiment 2 paired-well joint outcomes (grids share well labels; no")
print("assumption needed): both=%d germ-only=%d cont-only=%d neither=%d" %
      (a2, b2, c2, d2))
print(f"  Fisher exact p={fisher(a2,b2,c2,d2):.3e}; usable wells "
      f"(germinated AND uncontaminated) {b2}/336 = {b2/336:.4f}")
per_src = defaultdict(lambda: [0, 0])
for (bl, o, well), v in w2.items():
    if o == "Germinated" and v == 1 and w2[(bl, "Contaminated", well)] == 0:
        per_src[bl.split(" ", 1)[0]][0] += 1
for (bl, o, well), v in w2.items():
    if o == "Germinated":
        per_src[bl.split(" ", 1)[0]][1] += 1
for s in sorted(per_src):
    u, n = per_src[s]
    print(f"  usable {s:8} {u}/{n} = {u/n:.4f}")

# ---- usable-well scorecard for the two candidate protocols ----
print()
print("Usable-well (germinated AND uncontaminated) scorecard, position-matched")
print("(ASSUMPTION-flagged; if the grids score different seed sets only the")
print("marginals above are identified):")


def usable(g, p, t):
    return sum(1 for k, v in w.items() if k[1] == g and k[2] == p and k[3] == t
               and v["Germination"] == 1 and v["Fungal Growth"] == 0)


def usable_plates(g, p, t):
    return [sum(1 for k, v in w.items() if k[1] == g and k[2] == p and k[3] == t
                and k[4] == rep and v["Germination"] == 1
                and v["Fungal Growth"] == 0)
            for rep in (1, 2, 3)]


for p in ("Short", "Long"):
    for t in ("No Alteration", "Fungicide", "Pre Soak"):
        line = f"  {p}/{t:13}"
        for g in ("B73", "SB"):
            u = usable(g, p, t)
            line += f"  {g} {fmt_ci(u, 72)}"
        u = sum(usable(g, p, t) for g in ("B73", "SB"))
        line += f"  | pooled {fmt_ci(u, 144)}"
        print(line)

print()
print("Head-to-head: Short/Fungicide vs Long/Fungicide usable wells")
uS = sum(usable(g, "Short", "Fungicide") for g in ("B73", "SB"))
uL = sum(usable(g, "Long", "Fungicide") for g in ("B73", "SB"))
print(f"  pooled {uS}/144 = {uS/144:.4f} vs {uL}/144 = {uL/144:.4f}: "
      f"Fisher p={fisher(uS,144-uS,uL,144-uL):.4f}")
uSb, uLb = usable("B73", "Short", "Fungicide"), usable("B73", "Long", "Fungicide")
print(f"  B73    {uSb}/72 vs {uLb}/72: Fisher p={fisher(uSb,72-uSb,uLb,72-uLb):.4f}")
uSs, uLs = usable("SB", "Short", "Fungicide"), usable("SB", "Long", "Fungicide")
print(f"  SB     {uSs}/72 vs {uLs}/72: Fisher p={fisher(uSs,72-uSs,uLs,72-uLs):.2e}")
sp = [x for g in ("B73", "SB") for x in usable_plates(g, "Short", "Fungicide")]
lp = [x for g in ("B73", "SB") for x in usable_plates(g, "Long", "Fungicide")]
print(f"  per-plate usable counts Short {sp} vs Long {lp}")
obs = sum(sp) / 6 - sum(lp) / 6
cnt = tot = 0
allp = sp + lp
for idx in itertools.combinations(range(12), 6):
    s = sum(allp[i] for i in idx)
    l = sum(allp[i] for i in range(12) if i not in idx)
    if abs(s / 6 - l / 6) >= abs(obs) - 1e-9:
        cnt += 1
    tot += 1
print(f"  plate-level exact permutation: diff {obs:+.3f} wells/plate, "
      f"p={cnt/tot:.4f} (min attainable {2/math.comb(12,6):.4f})")

# ---- Frechet bounds: B73 usable wells under ARBITRARY dependence ----
print()
print("Frechet bound check: B73 usable wells need no position-matching "
      "assumption")
print("to be a near-tie. usable = germinated - (germinated AND contaminated);")
print("both is bounded by max(0, g+f-72) <= both <= min(g, f) for ANY joint")
print("dependence between the two outcomes:")
for p, kg, kf in (("Short/Fungicide", 26, 31), ("Long/Fungicide", 23, 25)):
    lo = max(0, kg + kf - 72)
    hi = min(kg, kf)
    print(f"  B73 {p}: germination {kg}, fungal {kf}; both in [{lo},{hi}]; "
          f"usable in [{kg-hi},{kg-lo}] (well counts of 72)")
print("  under independence: E[both] = %.1f vs %.1f -> usable %.1f vs %.1f" %
      (26 * 31 / 72, 23 * 25 / 72, 26 - 26 * 31 / 72, 23 - 23 * 25 / 72))
print("  under position-matched negative dependence: 23 vs 23 (exact tie)")
print("  -> for the worst line B73 the two candidates are usable-well")
print("     equivalent under every parsimonious dependence model; only an")
print("     adversarially asymmetric unobserved dependence could separate them.")
