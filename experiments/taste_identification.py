"""Exact identification analysis of dual-presentation (both-orders) accuracy.

Case: Taste-Bench (arXiv 2609.25804v2). Each question is presented twice
(seed order, exact reverse); the headline metric counts a question correct
only when both presentations are answered correctly. This script derives,
without behavioral assumptions, what the released aggregates do and do not
identify about per-presentation accuracy p_bar at each construction x domain
x horizon stratum, and checks the non-negative dependence condition A1
(b >= p1*p2) in every cell where joint outcomes are released.

Inputs (provenance in raw/2026-11-28-taste-identification.md):
  - data/taste-bench-released-joints.json: per-cell joint two-order outcomes
    for all 14 released models, extracted programmatically from
    github.com/wbopan/tastebench results/<model>/summary.json (commit b636e86).
  - Pooled per-horizon-level both-orders accuracy per model: paper
    tables/seh_by_model.tex (transcribed in B_LEVEL below).
  - Horizon question counts per cell: paper tab:horizon-cells (NLVL below).

Output: data/taste-identification-bounds.json
"""
import json
import numpy as np
from scipy.optimize import linprog

CELLS = ["parallel_engineering", "parallel_research", "detour_engineering", "detour_research"]
NLVL = {
    "parallel_engineering": [72, 45, 4, 3],
    "parallel_research": [11, 13, 3, 21],
    "detour_engineering": [69, 128, 36, 33],
    "detour_research": [6, 33, 13, 12],
}
POOLED_N = [158, 219, 56, 69]
LEVEL_NAMES = ["in_prefix", "inferable", "next_step", "more_work"]

B_LEVEL = {
    "gpt-5.5": [75.9, 57.1, 48.2, 23.2],
    "gpt-5.6-sol": [79.7, 57.5, 44.6, 21.7],
    "grok-4.5": [67.1, 53.9, 32.1, 36.2],
    "claude-opus-5": [67.1, 47.0, 50.0, 24.6],
    "gpt-5.6-terra": [73.4, 48.9, 41.1, 20.3],
    "glm-5.2": [69.0, 49.8, 32.1, 26.1],
    "claude-sonnet-5": [63.9, 45.7, 35.7, 26.1],
    "gpt-5.6-luna": [67.7, 43.8, 32.1, 14.5],
    "minimax-m3": [64.6, 41.1, 25.0, 26.1],
    "deepseek-v4-flash": [61.4, 35.6, 30.4, 17.4],
    "mistral-medium-3.5": [54.4, 42.5, 14.3, 18.8],
    "gpt-5.4-nano": [49.4, 31.1, 25.0, 15.9],
    "gpt-5.4-mini": [46.2, 30.1, 16.1, 18.8],
    "grok-4.20-reasoning": [32.3, 16.4, 14.3, 4.3],
}

JOINT = json.load(open("data/taste-bench-released-joints.json"))


def cell_stats(cd):
    n = cd["n"]
    cc, cw, wc = cd["CC"], cd["CW"], cd["WC"]
    p1 = (cc + cw) / n
    p2 = (cc + wc) / n
    b = cc / n
    return {"n": n, "p1": p1, "p2": p2, "b": b, "pbar": (p1 + p2) / 2,
            "flip": (cw + wc) / n, "A1_margin": b - p1 * p2,
            "P_C2_given_C1": b / p1 if p1 > 0 else None}


def check_a1():
    per_model = {}
    allm = []
    for m in JOINT:
        per_model[m] = {c: cell_stats(JOINT[m]["per_cell"][c]) for c in CELLS}
        allm += [s["A1_margin"] for s in per_model[m].values()]
    return {"n_cells": len(allm), "violations": int(sum(1 for x in allm if x < -1e-12)),
            "min_margin": round(min(allm), 4), "per_model_cell": per_model}


def lp_bounds(model, target_cell, target_level, sense):
    """Tight assumption-free bound on per-presentation mean accuracy p_bar at a
    (cell, horizon) stratum, using: exact per-cell joint counts (three equality
    families per cell), pooled per-level both-orders counts (+/- 0.6-question
    rounding tolerance), and plain joint-table validity per stratum."""
    cells = JOINT[model]["per_cell"]
    idx, v = {}, 0
    for c in CELLS:
        for l in range(4):
            idx[(c, l)] = (v, v + 1, v + 2)
            v += 3
    nvar = v
    A_eq, b_eq = [], []
    for c in CELLS:
        cd = cells[c]
        for arr, total in [(0, cd["CC"]), (1, cd["CW"]), (2, cd["WC"])]:
            row = np.zeros(nvar)
            for l in range(4):
                row[idx[(c, l)][arr]] = NLVL[c][l]
            A_eq.append(row)
            b_eq.append(total)
    A_ub, b_ub = [], []
    for l in range(4):
        row = np.zeros(nvar)
        for c in CELLS:
            row[idx[(c, l)][0]] = NLVL[c][l]
        tgt = B_LEVEL[model][l] / 100 * POOLED_N[l]
        A_ub.append(row.copy())
        b_ub.append(tgt + 0.6)
        A_ub.append(-row.copy())
        b_ub.append(-(tgt - 0.6))
    for c in CELLS:
        for l in range(4):
            i, j, k = idx[(c, l)]
            row = np.zeros(nvar)
            row[i] = row[j] = row[k] = 1
            A_ub.append(row)
            b_ub.append(1.0)
    i, j, k = idx[(target_cell, target_level)]
    obj = np.zeros(nvar)
    obj[i], obj[j], obj[k] = 1.0, 0.5, 0.5
    c_vec = obj if sense == "min" else -obj
    res = linprog(c_vec, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=np.array(A_eq), b_eq=np.array(b_eq),
                  bounds=[(0, 1)] * nvar, method="highs")
    if not res.success:
        return None
    x = res.x
    assert np.all(np.abs(np.array(A_eq) @ x - np.array(b_eq)) < 1e-6)
    assert np.all(np.array(A_ub) @ x <= np.array(b_ub) + 1e-9)
    return round(float(res.fun if sense == "min" else -res.fun), 4)


def prop4(out):
    """Consistency-stationarity bound (no order-symmetry assumption).

    A1 alone is vacuous beyond Proposition 1: with q1 = 0, q2 = 1-b the joint
    (b, 0, 1-b, 0) has p1 = b, p2 = 1 and satisfies A1 with equality, reaching
    pbar = (1+b)/2. The sqrt(b) bound therefore requires the additional order
    symmetry p1 = p2. A measured substitute that needs no symmetry: assume a
    stratum's conditional consistencies c1 = P(C2|C1) = b/p1 and
c2 = P(C1|C2) = b/p2 are at least an anchor c_min; then pbar <= b/c_min.
    Anchors are reported as a sensitivity ladder because each is an
    extrapolation from cell aggregates to strata."""
    cells_all, cells_clean = [], []
    for m in JOINT:
        for c in CELLS:
            s = cell_stats(JOINT[m]["per_cell"][c])
            if s["p1"] > 0 and s["p2"] > 0:
                pair = (s["b"] / s["p1"], s["b"] / s["p2"])
                cells_all += list(pair)
                if m != "grok-4.20-reasoning":
                    cells_clean += list(pair)
    cells_all.sort(); cells_clean.sort()
    anchors = {
        "all_models_min": cells_all[0],
        "n_ge_100_min": None,
        "clean_models_min": cells_clean[0],
        "clean_models_p10": cells_clean[len(cells_clean) // 10],
        "clean_models_median": cells_clean[len(cells_clean) // 2],
    }
    n_ge_100 = []
    for m in JOINT:
        for c in CELLS:
            s = cell_stats(JOINT[m]["per_cell"][c])
            if s["n"] >= 100 and s["p1"] > 0 and s["p2"] > 0:
                n_ge_100 += [s["b"] / s["p1"], s["b"] / s["p2"]]
    anchors["n_ge_100_min"] = min(n_ge_100)
    ladder = {}
    for name, cm in anchors.items():
        below = [m for m in JOINT
                 if out["pooled_level_bounds"][m]["more_work"]["pbar_assumption_free"][0] / cm < 0.5]
        ladder[name] = {"c_min": round(cm, 4),
                        "models_more_work_below_half": sorted(below),
                        "count": len(below)}
    out["prop4_consistency_sensitivity"] = {
        "bound": "pbar <= b / c_min",
        "anchor_ladder": ladder,
    }


def exact_cell_summary(out):
    """Exactly identified per-presentation accuracy in the two detour cells."""
    summ = {}
    for c in ("detour_engineering", "detour_research"):
        vals = {m: round(cell_stats(JOINT[m]["per_cell"][c])["pbar"], 4) for m in JOINT}
        v = sorted(vals.values())
        summ[c] = {"per_model": vals, "min": v[0], "max": v[-1],
                   "median": v[len(v)//2],
                   "n_at_or_below_0.55": sum(1 for x in v if x <= 0.55),
                   "n_at_or_below_0.5": sum(1 for x in v if x <= 0.5)}
    out["exact_detour_cell_pbar"] = summ


def main():
    out = {"a1_check_summary": None, "pooled_level_bounds": {}, "lp_stratum_bounds": {}}
    a1 = check_a1()
    out["a1_check_summary"] = {k: a1[k] for k in ("n_cells", "violations", "min_margin")}
    out["a1_per_model_cell"] = a1["per_model_cell"]
    for m in JOINT:
        entry = {}
        for l in range(4):
            b = B_LEVEL[m][l] / 100
            entry[LEVEL_NAMES[l]] = {
                "both_orders_b": b,
                "pbar_assumption_free": [round(b, 4), round((1 + b) / 2, 4)],
                "pbar_if_A1": [round(b, 4), round(min((1 + b) / 2, np.sqrt(b)), 4)],
            }
        out["pooled_level_bounds"][m] = entry
        lp = {}
        for c in CELLS:
            for l in range(4):
                lo = lp_bounds(m, c, l, "min")
                hi = lp_bounds(m, c, l, "max")
                if lo is not None and hi is not None:
                    lp[f"{c}:{LEVEL_NAMES[l]}"] = [lo, hi]
        out["lp_stratum_bounds"][m] = lp
    prop4(out)
    exact_cell_summary(out)
    b = 0.21
    out["sharpness_examples"] = {
        "note": "Joint tables (P(CC),P(CW),P(WC),P(WW)) attaining the endpoints of [b,(1+b)/2] and a zero-signal joint with b=0.21.",
        "lower_endpoint_pbar_equals_b": [b, 0.0, 0.0, 1 - b],
        "upper_endpoint_pbar_equals_(1+b)/2": [b, (1 - b) / 2, (1 - b) / 2, 0.0],
        "zero_signal_pbar_0.5_with_b_0.21": [0.21, 0.29, 0.29, 0.21],
    }
    with open("data/taste-identification-bounds.json", "w") as f:
        json.dump(out, f, indent=1)
    print("A1:", out["a1_check_summary"])
    mw = out["pooled_level_bounds"]["gpt-5.6-sol"]["more_work"]
    print("sol more-work: assumption-free", mw["pbar_assumption_free"], "under A1", mw["pbar_if_A1"])
    below = [m for m in JOINT if out["pooled_level_bounds"][m]["more_work"]["pbar_if_A1"][1] < 0.5]
    print(f"models whose more-work pbar upper bound under A1 is below 0.5: {len(below)}/14: {sorted(below)}")
    print("DE more-work LP bounds (sol):", out["lp_stratum_bounds"]["gpt-5.6-sol"]["detour_engineering:more_work"])
    p4 = out["prop4_consistency_sensitivity"]
    for name, r in p4["anchor_ladder"].items():
        print(f"Prop4 {name}: c_min={r['c_min']}, more-work below 1/2: {r['count']}/14")
    de = out["exact_detour_cell_pbar"]["detour_engineering"]
    print(f"Flagship detour_engineering exact pbar: min {de['min']}, median {de['median']}, max {de['max']}, <=0.5: {de['n_at_or_below_0.5']}/14")


if __name__ == "__main__":
    main()
