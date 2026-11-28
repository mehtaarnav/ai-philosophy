"""Replay the original Materials Cloud workbook; requires openpyxl.

Pass the unmodified workbook path as argv[1]; prints a JSON audit.
No extrapolation, Paris-region labeling, causal inference, or material advice.
"""

from bisect import bisect_left
from collections import defaultdict
from hashlib import sha256
import json
from math import exp, log
from pathlib import Path
import re
from statistics import median
import sys

from openpyxl import load_workbook


WORKBOOK_SHA256 = "90d646790092af5981caed540ac97c65aae4f0f490f79ccc631db15dfa59d1f8"


def interpolate(curve, q, component):
    xs, bands = curve
    assert xs[0] <= q <= xs[-1]
    j = bisect_left(xs, q)
    if xs[j] == q:
        return bands[j][component]
    fraction = log(q / xs[j - 1]) / log(xs[j] / xs[j - 1])
    return bands[j - 1][component] * (1 - fraction) + bands[j][component] * fraction


def compare(curves, a, b):
    ca, cb = curves[a], curves[b]
    lo, hi = max(ca[0][0], cb[0][0]), min(ca[0][-1], cb[0][-1])
    assert lo < hi
    knots = sorted({lo, hi, *(x for x in ca[0] + cb[0] if lo <= x <= hi)})
    # Min and max of log-linear segments occur at the union of knots.
    # lower = B min / A max, upper = B max / A min.
    lower = [exp(interpolate(cb, q, 0) - interpolate(ca, q, 1)) for q in knots]
    upper = [exp(interpolate(cb, q, 1) - interpolate(ca, q, 0)) for q in knots]
    small = min(range(len(knots)), key=upper.__getitem__)
    large = max(range(len(knots)), key=lower.__getitem__)
    return {
        "fcc_id": a, "mixed_id": b, "common_observed_K": [lo, hi],
        "knots": len(knots), "all_interpolated_ratios": [min(lower), max(upper)],
        "witness_low": {"K": knots[small], "max_ratio": upper[small]},
        "witness_high": {"K": knots[large], "min_ratio": lower[large]},
        "robust_crossing": upper[small] < 1 < lower[large],
        "mixed_slower_throughout_overlap": max(upper) < 1,
    }


def audit(path):
    digest = sha256(Path(path).read_bytes()).hexdigest()
    assert digest == WORKBOOK_SHA256, digest
    wb = load_workbook(path, data_only=True)
    summary = wb["FCGR summary"]
    sheet = wb["FCGR individual dataset"]
    rows = {r[0]: r for r in summary.values if isinstance(r[0], int)}
    curves, locations = {}, {}
    for col in range(1, sheet.max_column + 1):
        match = re.fullmatch(r"ID\s*=\s*(\d+)", str(sheet.cell(1, col).value))
        if not match:
            continue
        ident = int(match[1])
        values = defaultdict(list)
        for row in range(2, sheet.max_row + 1):
            x, y = (sheet.cell(row, col + offset).value for offset in (1, 2))
            if isinstance(x, (int, float)) and isinstance(y, (int, float)) and x > 0 and y > 0:
                values[x].append(log(y))
        xs = sorted(values)
        curves[ident] = (xs, [(min(values[x]), max(values[x])) for x in xs])
        locations[ident] = {
            "workbook_summary_row": ident + 1,
            "workbook_curve_columns": [sheet.cell(1, col + k).column_letter for k in (1, 2)],
            "positive_pairs": sum(map(len, values.values())), "unique_stresses": len(xs),
            "composition": rows[ident][1], "phase_label": rows[ident][3],
            "T_K": rows[ident][9], "stress_ratio": rows[ident][10],
            "frequency": rows[ident][11], "test_type": rows[ident][12],
            "geometry": rows[ident][13],
        }
    assert set(rows) == set(curves) == set(range(1, 29))
    complete = [r for r in rows.values() if all(isinstance(r[k], (int, float)) for k in (15, 16))]
    mixed_label = "FCC + BCC + undefined phase"
    medians = {}
    for label in ("FCC", mixed_label):
        subset = [r for r in complete if r[3] == label]
        medians[label] = {"n": len(subset), "threshold": median(r[15] for r in subset),
                          "slope": median(r[16] for r in subset)}
    assert len(complete) == 15
    assert (medians["FCC"]["threshold"], medians[mixed_label]["threshold"]) == (4.8, 7)
    fcc = [r[0] for r in complete if r[3] == "FCC" and r[9] == 293]
    mixed = [r[0] for r in complete if r[3] == mixed_label and r[9] == 293]
    results = []
    for a in fcc:
        for b in mixed:
            if rows[a][10] == rows[b][10]:
                results.append(compare(curves, a, b))
    assert [(p["fcc_id"], p["mixed_id"]) for p in results] == [(4, 13), (4, 16), (10, 15), (10, 18)]
    assert [p["robust_crossing"] for p in results] == [False, True, True, True]
    assert results[0]["mixed_slower_throughout_overlap"]
    return {
        "workbook_sha256": digest, "summary_records": len(rows), "curves": len(curves),
        "complete_threshold_and_slope": len(complete), "summary_group_medians": medians,
        "metadata": {i: locations[i] for i in [4, 10, 13, 15, 16, 18]},
        "matched_T_R_pairs": results,
    }


if __name__ == "__main__":
    print(json.dumps(audit(sys.argv[1]), indent=2, ensure_ascii=False))
