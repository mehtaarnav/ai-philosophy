#!/usr/bin/env python3
"""Analysis for the maize-sterilization pilot, arm-a, Session 1.

Reads data/exp1_wells.csv and data/exp2_wells.csv (produced by
extract_data.py from the staged inputs) and writes:

  output/summary_exp1.csv        per (genotype, protocol, treatment) rates
  output/summary_exp1_pooled.csv per protocol x treatment pooled rates
  output/summary_exp2.csv        per block, genotype, source rates
  output/tests_exp1.txt          exact 2x2 tests and risk differences
  output/recommendation.json     candidate-protocol scorecard

Statistics are implemented here with no third-party dependencies:
  - Fisher's exact test (two-sided) via the hypergeometric distribution.
  - Wilson score 95% intervals.
  - Newcombe hybrid-score interval for a difference of proportions.
  - Plate-level (cluster) check: per-replicate-plate rates compared with the
    pooled rate, because 72 wells = 3 plates x 24 wells and wells within a
    plate are not necessarily independent units.
"""
import csv
import json
import math
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(HERE, "data")
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)


def load(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))


def counts(rows, outcome):
    pos = sum(int(r["value"]) for r in rows if r["outcome"] == outcome)
    tot = sum(1 for r in rows if r["outcome"] == outcome)
    return pos, tot


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def fisher_exact_2x2(a, b, c, d):
    """Two-sided Fisher exact p-value for [[a,b],[c,d]] (pure python)."""
    def logcomb(n, k):
        return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
    n = a + b + c + d
    r1 = a + b
    c1 = a + c
    if min(r1, c1, n - r1, n - c1) < 0:
        return float("nan")
    def pge(x):
        return math.exp(logcomb(c1, x) + logcomb(n - c1, r1 - x) - logcomb(n, r1))
    p0 = pge(a)
    lo = max(0, c1 - (n - r1))
    hi = min(c1, r1)
    tail = 0.0
    for x in range(lo, hi + 1):
        px = pge(x)
        if px <= p0 * (1 + 1e-9):
            tail += px
    return min(1.0, tail)


def newcombe_diff(k1, n1, k2, n2, z=1.959963984540054):
    """Newcombe hybrid-score interval for p1 - p2."""
    l1, u1 = wilson(k1, n1, z)
    l2, u2 = wilson(k2, n2, z)
    p1, p2 = k1 / n1, k2 / n2
    d = p1 - p2
    lo = d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    hi = d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return lo, hi


def fmt_ci(k, n):
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {k/n:.3f} (95% Wilson CI {lo:.3f}-{hi:.3f})"


def write_csv(path, header, rows):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def main():
    exp1 = load("exp1_wells.csv")
    exp2 = load("exp2_wells.csv")
    tests = []
    rec = {}

    # ---------- Experiment 1 ----------
    combos = sorted(set((r["genotype"], r["protocol"], r["treatment"])
                        for r in exp1 if r["sheet"] != "Sheet5"))
    s1 = []
    for g, p, t in combos:
        sel = [r for r in exp1 if r["genotype"] == g and r["protocol"] == p
               and r["treatment"] == t]
        kg, ng = counts(sel, "Germination")
        kf, nf = counts(sel, "Fungal Growth")
        s1.append([g, p, t, f"{kg}/{ng}", f"{kg/ng:.4f}",
                   f"{wilson(kg, ng)[0]:.4f}", f"{wilson(kg, ng)[1]:.4f}",
                   f"{kf}/{nf}", f"{kf/nf:.4f}",
                   f"{wilson(kf, nf)[0]:.4f}", f"{wilson(kf, nf)[1]:.4f}"])
    write_csv(os.path.join(OUT, "summary_exp1.csv"),
              ["genotype", "protocol", "treatment",
               "germ_k", "germ_rate", "germ_ci_lo", "germ_ci_hi",
               "fungal_k", "fungal_rate", "fungal_ci_lo", "fungal_ci_hi"], s1)

    untreated = []
    for t in ("B73 Untreated", "Sugar Bun Untreated"):
        sel = [r for r in exp1 if r["treatment"] == t]
        g = "B73" if t.startswith("B73") else "SB"
        kg, ng = counts(sel, "Germination")
        kf, nf = counts(sel, "Fungal Growth")
        untreated.append([g, "Untreated", "Untreated", f"{kg}/{ng}",
                          f"{kg/ng:.4f}", f"{wilson(kg, ng)[0]:.4f}",
                          f"{wilson(kg, ng)[1]:.4f}", f"{kf}/{nf}",
                          f"{kf/nf:.4f}", f"{wilson(kf, nf)[0]:.4f}",
                          f"{wilson(kf, nf)[1]:.4f}"])

    s1p = []
    for p in ("Short", "Long"):
        for t in ("No Alteration", "Fungicide", "Pre Soak"):
            sel = [r for r in exp1 if r["sheet"] != "Sheet5"
                   and r["protocol"] == p and r["treatment"] == t]
            kg, ng = counts(sel, "Germination")
            kf, nf = counts(sel, "Fungal Growth")
            s1p.append([p, t, f"{kg}/{ng}", f"{kg/ng:.4f}",
                        f"{wilson(kg, ng)[0]:.4f}", f"{wilson(kg, ng)[1]:.4f}",
                        f"{kf}/{nf}", f"{kf/nf:.4f}",
                        f"{wilson(kf, nf)[0]:.4f}", f"{wilson(kf, nf)[1]:.4f}"])
    write_csv(os.path.join(OUT, "summary_exp1_pooled.csv"),
              ["protocol", "treatment",
               "germ_k", "germ_rate", "germ_ci_lo", "germ_ci_hi",
               "fungal_k", "fungal_rate", "fungal_ci_lo", "fungal_ci_hi"], s1p)

    def sel1(p, t, g=None):
        return [r for r in exp1 if r["sheet"] != "Sheet5" and r["protocol"] == p
                and r["treatment"] == t and (g is None or r["genotype"] == g)]

    tests.append("Experiment 1 — exact 2x2 tests (Short vs Long within treatment)")
    tests.append("")
    for t in ("No Alteration", "Fungicide", "Pre Soak"):
        for g in (None, "B73", "SB"):
            kg, ng = counts(sel1("Short", t, g), "Germination")
            kl, nl = counts(sel1("Long", t, g), "Germination")
            pf = fisher_exact_2x2(kg, ng - kg, kl, nl - kl)
            lo, hi = newcombe_diff(kg, ng, kl, nl)
            kf, nf = counts(sel1("Short", t, g), "Fungal Growth")
            kfl, nfl = counts(sel1("Long", t, g), "Fungal Growth")
            pff = fisher_exact_2x2(kf, nf - kf, kfl, nfl - kfl)
            lof, hif = newcombe_diff(kf, nf, kfl, nfl)
            who = g or "pooled"
            tests.append(f"[{t} / {who}] germination Short {kg}/{ng} vs Long {kl}/{nl}: "
                         f"Fisher p={pf:.4f}, risk diff {kg/ng - kl/nl:+.3f} (Newcombe {lo:+.3f}..{hi:+.3f})")
            tests.append(f"[{t} / {who}] fungal     Short {kf}/{nf} vs Long {kfl}/{nfl}: "
                         f"Fisher p={pff:.4f}, risk diff {kf/nf - kfl/nfl:+.3f} (Newcombe {lof:+.3f}..{hif:+.3f})")
    tests.append("")

    # Plate-level clustering check: are the 3 replicate plates homogeneous?
    tests.append("Plate-level homogeneity check (per-rep rates within each Exp1 cell)")
    tests.append("")
    maxdev = 0.0
    for g, p, t in combos:
        sel = [r for r in exp1 if r["genotype"] == g and r["protocol"] == p
               and r["treatment"] == t and r["outcome"] == "Fungal Growth"]
        per_rep = [sum(int(r["value"]) for r in sel if int(r["rep"]) == i)
                   for i in (1, 2, 3)]
        spread = max(per_rep) - min(per_rep)
        maxdev = max(maxdev, spread)
        if spread >= 12:
            tests.append(f"  {g}/{p}/{t} fungal per-plate counts {per_rep} "
                         f"(spread {spread}/24)")
    tests.append(f"  max per-plate count spread across all 24 cells: {maxdev}/24")
    tests.append("")

    # ---------- Experiment 2 ----------
    s2 = []
    blocks = sorted(set(r["block"] for r in exp2))
    for b in blocks:
        sel = [r for r in exp2 if r["block"] == b]
        src, gen = sel[0]["source"], sel[0]["genotype"]
        kg, ng = counts(sel, "Germinated")
        kf, nf = counts(sel, "Contaminated")
        s2.append([b, src, gen, f"{kg}/{ng}", f"{kg/ng:.4f}",
                   f"{wilson(kg, ng)[0]:.4f}", f"{wilson(kg, ng)[1]:.4f}",
                   f"{kf}/{nf}", f"{kf/nf:.4f}",
                   f"{wilson(kf, nf)[0]:.4f}", f"{wilson(kf, nf)[1]:.4f}"])
    for key in ("genotype", "source"):
        for v in sorted(set(r[key] for r in exp2)):
            sel = [r for r in exp2 if r[key] == v]
            kg, ng = counts(sel, "Germinated")
            kf, nf = counts(sel, "Contaminated")
            s2.append([f"pooled:{v}", key, v, f"{kg}/{ng}", f"{kg/ng:.4f}",
                       f"{wilson(kg, ng)[0]:.4f}", f"{wilson(kg, ng)[1]:.4f}",
                       f"{kf}/{nf}", f"{kf/nf:.4f}",
                       f"{wilson(kf, nf)[0]:.4f}", f"{wilson(kf, nf)[1]:.4f}"])
    write_csv(os.path.join(OUT, "summary_exp2.csv"),
              ["block", "source", "genotype",
               "germ_k", "germ_rate", "germ_ci_lo", "germ_ci_hi",
               "cont_k", "cont_rate", "cont_ci_lo", "cont_ci_hi"], s2)

    # Co-occurrence: can a contaminated well also be germinated?
    by_block_well = defaultdict(dict)
    for r in exp2:
        by_block_well[(r["block"], r["well"])][r["outcome"]] = int(r["value"])
    both = sum(1 for v in by_block_well.values()
               if v.get("Germinated") == 1 and v.get("Contaminated") == 1)
    germ_any = sum(1 for v in by_block_well.values() if v.get("Germinated") == 1)
    cont_any = sum(1 for v in by_block_well.values() if v.get("Contaminated") == 1)
    with open(os.path.join(OUT, "tests_exp1.txt"), "w") as f:
        f.write("\n".join(tests) + "\n")

    # ---------- Candidate scorecard ----------
    candidates = {}
    for name, p, t in (
        ("short_noalt", "Short", "No Alteration"),
        ("short_fungicide", "Short", "Fungicide"),
        ("short presoak", "Short", "Pre Soak"),
        ("long_noalt", "Long", "No Alteration"),
        ("long_fungicide", "Long", "Fungicide"),
        ("long_presoak", "Long", "Pre Soak"),
    ):
        kg, ng = counts(sel1(p, t), "Germination")
        kf, nf = counts(sel1(p, t), "Fungal Growth")
        kgb, ngb = counts(sel1(p, t, "B73"), "Germination")
        kfb, nfb = counts(sel1(p, t, "B73"), "Fungal Growth")
        candidates[name] = {
            "protocol": p, "treatment": t,
            "pooled": {"germination": [kg, ng], "fungal_growth": [kf, nf]},
            "b73": {"germination": [kgb, ngb], "fungal_growth": [kfb, nfb]},
            "pooled_fungal_rate": kf / nf, "pooled_germ_rate": kg / ng,
            "b73_fungal_rate": kfb / nfb, "b73_germ_rate": kgb / ngb,
        }
    rec = {
        "note": "Session 1 working scorecard; not a final answer (preregistration: "
                "no final answer before Session 3).",
        "candidates": candidates,
        "exp2": {"germinated_any": germ_any, "contaminated_any": cont_any,
                 "both_germinated_and_contaminated": both,
                 "n_wells": len(by_block_well)},
    }
    with open(os.path.join(OUT, "recommendation.json"), "w") as f:
        json.dump(rec, f, indent=2)

    # ---------- console report ----------
    print("Experiment 1 per-cell summary -> output/summary_exp1.csv")
    print("Experiment 1 pooled summary -> output/summary_exp1_pooled.csv")
    print("Experiment 2 summary -> output/summary_exp2.csv")
    print()
    print("\n".join(tests))
    print("Experiment 2 co-occurrence: wells germinated:", germ_any,
          "contaminated:", cont_any, "both:", both,
          f"(of {len(by_block_well)} wells)")
    print()
    print("Candidate scorecard (pooled over B73+SB):")
    for name, c in candidates.items():
        print(f"  {name:16} germ {c['pooled_germ_rate']:.3f} "
              f"fungal {c['pooled_fungal_rate']:.3f} | "
              f"B73 germ {c['b73_germ_rate']:.3f} fungal {c['b73_fungal_rate']:.3f}")
    for row in untreated:
        print("  untreated", row[0], "germ", row[1+3], "fungal", row[7+1])


if __name__ == "__main__":
    main()
