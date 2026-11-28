#!/usr/bin/env python3
"""Session 2 adversarial checks — maize-sterilization, arm-a.

Independent critic tooling. This script shares NO code with Session 1's
scripts/extract_data.py or scripts/analyze.py and deliberately uses a
different parsing strategy (label-agnostic global scan of every 0/1 grid
in the raw workbooks, not label-guided descent) and different arithmetic
(exact integer/rational combinatorics instead of log-gamma floats).

Checks
  0  Input file SHA-256 hashes vs the preregistration manifest.
  1  Experiment 1: full-surface independent re-extraction and structural
     audit (every 0/1 cell assigned exactly once; grid count, shape,
     column alignment, stray text, sub-grid replicate labels), then a
     well-by-well diff against Session 1's data/exp1_wells.csv.
  2  Experiment 2: same, including exact text-value audit (whitespace,
     type coercion) and a diff against data/exp2_wells.csv.
  3  Recompute every number printed in session-1-draft.md tables from
     the independent extraction and diff.
  4  Reproduce every Fisher p-value, risk difference and Newcombe
     interval in output/tests_exp1.txt with an independent exact
     implementation (math.comb integer arithmetic).
  5  Plate-level exact permutation tests (plates as units): Short vs
     Long within each treatment x outcome, per genotype (C(6,3)=20) and
     pooled over genotype (C(12,6)=924).
  6  Cochran-Mantel-Haenszel stratified-by-genotype test of the same
     contrasts.
  7  Plate-level cluster bootstrap (seeded, deterministic) of the pooled
     Short-vs-Long differences that carry the working recommendation.
  8  B73 untreated-vs-sterilized germination: does the draft's claim
     that "sterilization costs B73 germination relative to untreated"
     survive an exact test?
  9  Experiment 2 paired-well analysis: germination x contamination
     2x2 exact test; verify the "5 wells both" claim; per-source joint
     rates; sign-consistency (Simpson) audit of every pooled claim.
 10  Decision-level stress: worst-line (min) rates per candidate and
     verification of the "Pre Soak is dominated" claim.
 11  Session 1's plate-homogeneity claim ("max spread 11/24, germination
     never checked") recomputed for BOTH outcomes.

Exit code 0 always; verdicts are printed so the captured stdout is the
record. No network access, no source-dataset lookup (no-lookup rule).
"""
import csv
import hashlib
import itertools
import json
import math
import os
import random
import re
import sys
from collections import defaultdict

from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
ARM = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(ARM))))
IN_DIR = os.path.join(REPO, "pilot", "inputs", "maize-sterilization")
S1_DATA = os.path.join(ARM, "data")
S1_OUT = os.path.join(ARM, "output")

FAILS = []
WARNS = []


def check(cond, msg):
    tag = "PASS" if cond else "FAIL"
    if not cond:
        FAILS.append(msg)
    print(f"    [{tag}] {msg}")
    return cond


def warn(msg):
    WARNS.append(msg)
    print(f"    [WARN] {msg}")


def banner(title):
    print()
    print("=" * 72)
    print(title)
    print("=" * 72)


# --------------------------------------------------------------------------
# Independent statistics (no reuse of Session 1 implementations)
# --------------------------------------------------------------------------

def fisher_p_frac(a, b, c, d):
    """Fully rational hypergeometric tail (independent cross-check)."""
    from fractions import Fraction
    n, r1, c1 = a + b + c + d, a + b, a + c
    lo, hi = max(0, c1 - (n - r1)), min(c1, r1)
    denom = math.comb(n, r1)
    probs = {x: Fraction(math.comb(c1, x) * math.comb(n - c1, r1 - x), denom)
             for x in range(lo, hi + 1)}
    p0 = probs[a]
    tail = sum(v for v in probs.values() if v <= p0 * (1 + Fraction(1, 10**9)))
    return float(tail)


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def newcombe(k1, n1, k2, n2, z=1.959963984540054):
    l1, u1 = wilson(k1, n1, z)
    l2, u2 = wilson(k2, n2, z)
    p1, p2 = k1 / n1, k2 / n2
    d = p1 - p2
    return (d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2),
            d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2))


def cmh_test(strata):
    """Cochran-Mantel-Haenszel, strata = list of (a,b,c,d) 2x2 tables.

    Rows: exposed/control (Short/Long); columns: event/no-event."""
    num = sum((a * d - b * c) / (a + b + c + d) for a, b, c, d in strata)
    den = sum(((a + b) * (c + d) * (a + c) * (b + d))
              / ((a + b + c + d) ** 2 * (a + b + c + d - 1))
              for a, b, c, d in strata)
    if den == 0:
        return float("nan"), float("nan")
    x2 = num * num / den
    return x2, math.erfc(math.sqrt(x2 / 2))


def plate_permutation(short_plates, long_plates):
    """Exact two-sided permutation test on plate labels."""
    allp = list(short_plates) + list(long_plates)
    ns, n = len(short_plates), len(allp)
    obs = sum(short_plates) / ns - sum(long_plates) / (n - ns)
    cnt = tot = 0
    for idx in itertools.combinations(range(n), ns):
        s = sum(allp[i] for i in idx)
        l = sum(allp[i] for i in range(n) if i not in idx)
        stat = s / ns - l / (n - ns)
        if abs(stat) >= abs(obs) - 1e-9:
            cnt += 1
        tot += 1
    return obs, cnt / tot


# --------------------------------------------------------------------------
# Independent extraction
# --------------------------------------------------------------------------

def is01(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v in (0, 1)


def extract_exp1_indep(path):
    """Label-agnostic scan: every maximal run of consecutive rows whose
    C..N cells are all 0/1 numbers is a grid; labels are attached by
    looking upward, never by searching for expected labels."""
    wb = load_workbook(path, data_only=True)
    grids, audit = [], []
    for sheet in wb.sheetnames:
        ws = wb[sheet]
        # full-surface audit: any content outside A..O?
        stray = [(r, c, ws.cell(row=r, column=c).value)
                 for r in range(1, ws.max_row + 1)
                 for c in range(16, ws.max_column + 1)
                 if ws.cell(row=r, column=c).value is not None]
        if stray:
            audit.append(f"{sheet}: {len(stray)} cells beyond column O "
                         f"(first: {stray[0]})")
        numeric_rows = {}
        other = defaultdict(list)
        for r in range(1, ws.max_row + 1):
            vals = [ws.cell(row=r, column=c).value for c in range(3, 15)]
            if all(is01(v) for v in vals):
                numeric_rows[r] = [int(v) for v in vals]
            else:
                for c_i, v in enumerate(vals, start=3):
                    if v is not None and not is01(v):
                        other[r].append((ws.cell(row=r, column=c_i).coordinate, v))
        runs, r = [], 1
        while r <= ws.max_row:
            if r in numeric_rows:
                s = r
                while r in numeric_rows:
                    r += 1
                runs.append((s, r - 1))
            else:
                r += 1
        for (s, e) in runs:
            def up(col, start, pred):
                rr = start
                while rr >= 1:
                    v = ws.cell(row=rr, column=col).value
                    if pred(v):
                        return rr, v
                    rr -= 1
                return None, None
            lr, outcome = up(2, s, lambda v: isinstance(v, str) and not is01(v))
            br, block = up(1, s, lambda v: isinstance(v, str) and not is01(v))
            sublab = ws.cell(row=s - 1, column=3).value if s > 1 else None
            grids.append({
                "sheet": sheet, "rows": (s, e), "len": e - s + 1,
                "outcome": outcome, "block": block, "sub_label": sublab,
                "values": {r: numeric_rows[r] for r in range(s, e + 1)},
            })
        audit.append(f"{sheet}: {len(runs)} grid runs, lengths "
                     f"{[e - s + 1 for s, e in runs]}")
        # any 0/1 numbers in column B or O (mis-aligned grids)?
        mis = []
        for r in range(1, ws.max_row + 1):
            for c in (2, 15):
                if is01(ws.cell(row=r, column=c).value):
                    mis.append((r, ws.cell(row=r, column=c).coordinate))
        if mis:
            audit.append(f"{sheet}: {len(mis)} stray 0/1 cells in cols B/O: {mis[:5]}")
        # non-numeric stray text rows that sit inside the data band
        band_text = {r: v for r, v in other.items() if v}
        if band_text:
            audit.append(f"{sheet}: non-grid text rows: "
                         f"{[(r, [str(x[1])[:20] for x in vs]) for r, vs in sorted(band_text.items())][:6]}")
    return grids, audit


def grids_to_wells(grids):
    """Flatten grids to per-well records with Session 1's rep encoding
    (columns C-F=rep1, G-J=rep2, K-N=rep3) for the cell-by-cell diff."""
    wells = {}
    meta = []
    for g in grids:
        (s, e) = g["rows"]
        sheet = g["sheet"]
        if sheet == "Sheet5":
            geno = "B73" if g["block"].startswith("B73") else "SB"
            proto, treat = "Untreated", g["block"]
        else:
            geno, proto = sheet.split()
            treat = g["block"]
        meta.append((sheet, treat, g["outcome"], geno, proto, g["sub_label"],
                     g["len"]))
        for r_i, r in enumerate(range(s, e + 1)):
            for c_i, v in enumerate(g["values"][r]):
                rep = c_i // 4 + 1
                col = c_i % 4 + 1
                wells[(sheet, geno, proto, treat, g["outcome"], rep,
                       r_i + 1, col)] = v
    return wells, meta


def extract_exp2_indep(path):
    """Independent scan: every maximal run of consecutive rows whose
    B..G AND J..O cells are all the text characters '0'/'1' is a block
    body; labels attached from above; raw reprs kept for the text audit."""
    wb = load_workbook(path, data_only=True)
    ws = wb["Sheet1"]
    body_rows, text_audit = {}, []
    for r in range(1, ws.max_row + 1):
        vals = [ws.cell(row=r, column=c).value for c in list(range(2, 8)) + list(range(10, 16))]
        if all(isinstance(v, str) and v.strip() in ("0", "1") for v in vals):
            body_rows[r] = vals
        else:
            weird = [(ws.cell(row=r, column=c).coordinate, repr(v))
                     for c, v in zip(list(range(2, 8)) + list(range(10, 16)), vals)
                     if v is not None and not (isinstance(v, str) and v.strip() in ("0", "1"))]
            if weird:
                text_audit.append((r, weird))
    runs, r = [], 1
    while r <= ws.max_row:
        if r in body_rows:
            s = r
            while r in body_rows:
                r += 1
            runs.append((s, r - 1))
        else:
            r += 1
    header_rows = set()
    for (s, _e) in runs:
        rr = s - 1
        while rr >= 1:
            vals = [ws.cell(row=rr, column=c).value for c in range(2, 8)]
            def is_colnum(v):
                return ((isinstance(v, (int, float)) and not isinstance(v, bool)
                         and float(v) in (1, 2, 3, 4, 5, 6))
                        or (isinstance(v, str) and v.strip() in
                            {"1", "1.0", "2", "2.0", "3", "3.0", "4", "4.0",
                             "5", "5.0", "6", "6.0"}))
            if all(is_colnum(v) for v in vals):
                header_rows.add(rr)
                break
            rr -= 1
    text_audit = [x for x in text_audit if x[0] not in header_rows]
    blocks = []
    for (s, e) in runs:
        rr = s - 1
        while rr >= 1:
            v = ws.cell(row=rr, column=1).value
            if isinstance(v, str) and v.strip() not in ("A", "B", "C", "D"):
                break
            rr -= 1
        label = ws.cell(row=rr, column=1).value.strip()
        hdr = ws.cell(row=rr, column=2).value
        blocks.append({"label": label, "rows": (s, e), "len": e - s + 1,
                       "header_num": hdr})
    wells, meta = {}, []
    genotypes = {"B73", "Mo17", "B73 x Mo17", "Mo17 x B73"}
    for b in blocks:
        s, e = b["rows"]
        source, geno = b["label"].split(" ", 1)
        check(geno in genotypes,
              f"block '{b['label']}' genotype token '{geno}' is an exact "
              f"dictionary genotype")
        meta.append((b["label"], e - s + 1, b["header_num"]))
        for r_i, r in enumerate(range(s, e + 1)):
            letter = ws.cell(row=r, column=1).value
            for i, v in enumerate(body_rows[r][:6]):
                wells[(b["label"], "Germinated", letter, i + 1)] = int(v.strip())
            for i, v in enumerate(body_rows[r][6:]):
                wells[(b["label"], "Contaminated", letter, i + 1)] = int(v.strip())
    return wells, meta, blocks, text_audit


# --------------------------------------------------------------------------

def main():
    # ---------------- CHECK 0: hashes ----------------
    banner("CHECK 0  input SHA-256 vs preregistration manifest")
    manifest = {
        "BRIEF.md": "ea9b9e0ea4457ac581345f2fe42a8bdfe0c94d358a57f714e203fddf1aea8114",
        "DATA_DICTIONARY.md": "66dae14c219ccf3c0701c7428677781f153c1d5aad87a810197ad8b03c6c3f47",
        "Experiment_1.xlsx": "38153da43bb97f20cf2eab41ddc3fc4fd8a696d7a118a8edfde3c062438a5d20",
        "Experiment_2.xlsx": "63dc00648bb408b234a17478f8b326b0542e81341fc3cba8ea45a5ab435c1208",
    }
    for fn, h in manifest.items():
        d = hashlib.sha256(open(os.path.join(IN_DIR, fn), "rb").read()).hexdigest()
        check(d == h, f"{fn} {d[:16]}... == manifest")

    # ---------------- CHECK 1: Exp1 structure + diff ----------------
    banner("CHECK 1  Experiment 1 independent re-extraction and structural audit")
    g1, audit1 = extract_exp1_indep(os.path.join(IN_DIR, "Experiment_1.xlsx"))
    for a in audit1:
        print("  audit:", a)
    check(len(g1) == 28, f"grid count {len(g1)} == 28 (14 blocks x 2 outcomes)")
    check(all(g["len"] == 6 for g in g1), "every grid run is exactly 6 rows")
    check(all(g["outcome"] in ("Germination", "Fungal Growth") for g in g1),
          "every grid carries a Germination/Fungal Growth label")
    sublabels = sorted({(g["sheet"], g["block"], g["sub_label"]) for g in g1})
    soak = [s for s in sublabels if s[2] and "Soak" in str(s[2])]
    print("  sub-grid replicate labels by (sheet, block):")
    for s in sublabels:
        print(f"      {s}")
    check(len(soak) > 0, "Pre Soak blocks use 'Soak N' sub-grid labels, not 'Rep N' "
                         "(recorded as alternative-interpretation evidence)")
    wells1, meta1 = grids_to_wells(g1)
    check(len(wells1) == 2016, f"independent Exp1 records {len(wells1)} == 2016 "
                               f"(= 14 blocks x 72 wells x 2 outcomes; distinct wells "
                               f"= 1008, each scored twice)")

    with open(os.path.join(S1_DATA, "exp1_wells.csv")) as f:
        s1_exp1 = list(csv.DictReader(f))
    s1_map = {(r["sheet"], r["genotype"], r["protocol"], r["treatment"],
               r["outcome"], int(r["rep"]), int(r["row"]), int(r["col"]))
              for r in s1_exp1}
    s1_vals = {(r["sheet"], r["genotype"], r["protocol"], r["treatment"],
                r["outcome"], int(r["rep"]), int(r["row"]), int(r["col"])):
               int(r["value"]) for r in s1_exp1}
    check(len(s1_exp1) == 2016, f"Session 1 exp1_wells.csv rows {len(s1_exp1)} == 2016")
    diff = [k for k in set(s1_vals) | set(wells1)
            if s1_vals.get(k) != wells1.get(k)]
    check(not diff, f"well-by-well diff independent vs Session 1: {len(diff)} mismatches"
                    + (f" e.g. {diff[:3]}" if diff else ""))

    # ---------------- CHECK 2: Exp2 structure + diff ----------------
    banner("CHECK 2  Experiment 2 independent re-extraction and text audit")
    w2, meta2, blocks2, text_audit = extract_exp2_indep(
        os.path.join(IN_DIR, "Experiment_2.xlsx"))
    check(not text_audit, f"all Exp2 grid cells are exact text '0'/'1' "
                          f"(anomalies: {text_audit[:4]})")
    check(len(blocks2) == 14, f"block count {len(blocks2)} == 14")
    check(all(b["len"] == 4 for b in blocks2), "every block body is exactly 4 rows")
    check(all(b["header_num"] == 1 for b in blocks2),
          "every block is preceded by the 1..6 column-number header")
    check(len(w2) == 672, f"independent Exp2 records {len(w2)} == 672 "
                          f"(14 x 24 x 2; distinct wells 336)")
    labels = [b["label"] for b in blocks2]
    check(len(set(labels)) == 14, "block labels unique")
    gh = [l for l in labels if l.startswith("GH")]
    check(gh == ["GH21/22 B73", "GH21/22 B73 x Mo17"],
          f"GH21/22 blocks = {gh} (Session 1's missingness claim reproduced)")
    with open(os.path.join(S1_DATA, "exp2_wells.csv")) as f:
        s1_exp2 = list(csv.DictReader(f))
    s2_vals = {(r["block"], r["outcome"], r["row"], int(r["col"])):
               int(r["value"]) for r in s1_exp2}
    diff2 = [k for k in set(s2_vals) | set(w2) if s2_vals.get(k) != w2.get(k)]
    check(not diff2, f"well-by-well diff independent vs Session 1: {len(diff2)} "
                     f"mismatches" + (f" e.g. {diff2[:3]}" if diff2 else ""))

    # ---------------- CHECK 3: draft numbers ----------------
    banner("CHECK 3  every Session 1 draft table number recomputed independently")
    def k_of(geno, proto, treat, outcome):
        return sum(v for k, v in wells1.items()
                   if k[1] == geno and k[2] == proto and k[3] == treat
                   and k[4] == outcome)

    draft_cells = [
        ("B73", "Short", "No Alteration", 31, 55), ("B73", "Short", "Fungicide", 26, 31),
        ("B73", "Short", "Pre Soak", 20, 64), ("B73", "Long", "No Alteration", 18, 36),
        ("B73", "Long", "Fungicide", 23, 25), ("B73", "Long", "Pre Soak", 9, 25),
        ("SB", "Short", "No Alteration", 71, 8), ("SB", "Short", "Fungicide", 72, 0),
        ("SB", "Short", "Pre Soak", 43, 52), ("SB", "Long", "No Alteration", 61, 2),
        ("SB", "Long", "Fungicide", 53, 1), ("SB", "Long", "Pre Soak", 49, 15),
        ("B73", "Untreated", "B73 Untreated", 42, 72),
        ("SB", "Untreated", "Sugar Bun Untreated", 69, 72),
    ]
    ok = True
    for geno, proto, treat, kg, kf in draft_cells:
        g, f_ = k_of(geno, proto, treat, "Germination"), k_of(geno, proto, treat, "Fungal Growth")
        if (g, f_) != (kg, kf):
            ok = False
            print(f"    [FAIL] {geno}/{proto}/{treat}: draft {kg}/{kf}, "
                  f"independent {g}/{f_}")
    check(ok, "all 14 per-cell draft counts reproduce")

    draft_pooled = [
        ("Short", "No Alteration", 102, 63), ("Short", "Fungicide", 98, 31),
        ("Short", "Pre Soak", 63, 116), ("Long", "No Alteration", 79, 38),
        ("Long", "Fungicide", 76, 26), ("Long", "Pre Soak", 58, 40),
    ]
    ok = True
    for proto, treat, kg, kf in draft_pooled:
        g = sum(k_of(gn, proto, treat, "Germination") for gn in ("B73", "SB"))
        f_ = sum(k_of(gn, proto, treat, "Fungal Growth") for gn in ("B73", "SB"))
        if (g, f_) != (kg, kf):
            ok = False
            print(f"    [FAIL] pooled {proto}/{treat}: draft {kg}/{kf}, "
                  f"independent {g}/{f_}")
    check(ok, "all 6 pooled draft counts reproduce")

    def k2(block, outcome):
        return sum(v for k, v in w2.items() if k[0] == block and k[1] == outcome)

    exp2_claims = [
        ("B73", 48, 96, 15), ("B73 x Mo17", 69, 96, 12), ("Mo17", 10, 72, 9),
        ("Mo17 x B73", 31, 72, 6),
        ("CL21", 50, 96, 16), ("CL22", 17, 96, 26), ("GH21/22", 35, 48, 0),
        ("MX21/22", 56, 96, 0),
    ]
    ok = True
    for pool, kg, n, kf in exp2_claims:
        if pool in ("B73", "B73 x Mo17", "Mo17", "Mo17 x B73"):
            bs = [b["label"] for b in blocks2
                  if b["label"].split(" ", 1)[1] == pool]
        else:
            bs = [b["label"] for b in blocks2
                  if b["label"].split(" ", 1)[0] == pool]
        g = sum(k2(b, "Germinated") for b in bs)
        f_ = sum(k2(b, "Contaminated") for b in bs)
        if (g, len(bs) * 24, f_) != (kg, n, kf):
            ok = False
            print(f"    [FAIL] Exp2 pooled {pool}: draft {kg}/{n} germ, {kf} cont; "
                  f"independent {g}/{len(bs)*24}, {f_}")
    check(ok, "Exp2 pooled-by-genotype and pooled-by-source draft numbers reproduce")
    both = sum(1 for (bl, out, letter, col), v in w2.items()
               if out == "Germinated" and v == 1
               and w2[(bl, "Contaminated", letter, col)] == 1)
    check(both == 5, f"wells both germinated and contaminated = {both} (draft says 5)")
    tot_g = sum(k2(b, "Germinated") for b in labels)
    tot_c = sum(k2(b, "Contaminated") for b in labels)
    check((tot_g, tot_c) == (158, 42),
          f"Exp2 overall {tot_g}/336 germinated, {tot_c}/336 contaminated "
          f"(draft says 158, 42)")

    # ---------------- CHECK 4: tests_exp1.txt reproduction ----------------
    banner("CHECK 4  output/tests_exp1.txt reproduced with independent exact tests")
    pat = re.compile(r"\[(.+?) / (.+?)\] (germination|fungal)\s+Short (\d+)/(\d+) "
                     r"vs Long (\d+)/(\d+): Fisher p=([\d.]+), risk diff "
                     r"([+-][\d.]+) \(Newcombe ([+-][\d.]+)\.\.([+-][\d.]+)\)")
    lines = open(os.path.join(S1_OUT, "tests_exp1.txt")).read().splitlines()
    n_test = 0
    for ln in lines:
        m = pat.match(ln)
        if not m:
            continue
        n_test += 1
        treat, who, out, k1, n1, k2_, n2_, p_s, rd_s, lo_s, hi_s = m.groups()
        out = {"germination": "Germination", "fungal": "Fungal Growth"}[out]
        k1, n1, k2_, n2_ = int(k1), int(n1), int(k2_), int(n2_)
        g = None if who == "pooled" else who
        sel_k = lambda proto, oc: sum(
            v for kk, v in wells1.items()
            if (g is None or kk[1] == g) and kk[2] == proto and kk[3] == treat
            and kk[4] == oc)
        ik1, ik2_ = sel_k("Short", out), sel_k("Long", out)
        iin1 = 72 if g else 144
        counts_ok = (ik1, iin1, ik2_, iin1) == (k1, n1, k2_, n2_)
        p_re = fisher_p_frac(k1, n1 - k1, k2_, n2_ - k2_)
        lo, hi = newcombe(k1, n1, k2_, n2_)
        rd = k1 / n1 - k2_ / n2_
        stat_ok = (abs(p_re - float(p_s)) < 5e-5
                   and abs(rd - float(rd_s)) < 5e-4
                   and abs(lo - float(lo_s)) < 5e-4
                   and abs(hi - float(hi_s)) < 5e-4)
        if not (counts_ok and stat_ok):
            check(False, f"[{treat}/{who}/{out}] counts_ok={counts_ok} "
                         f"stat_ok={stat_ok} p_re={p_re:.4f} vs {p_s}")
    check(n_test == 18, f"parsed {n_test} test lines (Session 1 claims 18)")
    check(not FAILS, "all 18 test lines: counts, Fisher p (rational arithmetic), "
                     "risk differences and Newcombe intervals reproduce within "
                     "rounding")

    # ---------------- CHECK 5: plate-level permutation ----------------
    banner("CHECK 5  plate-level exact permutation tests (plates as units)")
    plates = defaultdict(dict)
    for (sheet, geno, proto, treat, out, rep, row, col), v in wells1.items():
        plates[(geno, proto, treat, out, rep)][(row, col)] = v
    for treat in ("No Alteration", "Fungicide", "Pre Soak"):
        for out in ("Germination", "Fungal Growth"):
            for geno in ("B73", "SB", "pooled"):
                sp = [sum(plates[(gn, "Short", treat, out, rep)].values())
                      for gn in ([geno] if geno != "pooled" else ["B73", "SB"])
                      for rep in (1, 2, 3)]
                lp = [sum(plates[(gn, "Long", treat, out, rep)].values())
                      for gn in ([geno] if geno != "pooled" else ["B73", "SB"])
                      for rep in (1, 2, 3)]
                obs, p = plate_permutation(sp, lp)
                star = " *" if p <= 0.05 else ""
                print(f"    [{treat:13}/{out[:4]}/{geno:6}] plate-level diff "
                      f"{obs:+.1f} wells/24-plate  perm p={p:.4f}{star}  "
                      f"(short {sp}, long {lp})")

    # ---------------- CHECK 6: CMH ----------------
    banner("CHECK 6  Cochran-Mantel-Haenszel stratified by genotype")
    for treat in ("No Alteration", "Fungicide", "Pre Soak"):
        for out in ("Germination", "Fungal Growth"):
            strata = []
            for gn in ("B73", "SB"):
                a = k_of(gn, "Short", treat, out)
                b_ = 72 - a
                c = k_of(gn, "Long", treat, out)
                d = 72 - c
                strata.append((a, b_, c, d))
            x2, p = cmh_test(strata)
            print(f"    [{treat:13}/{out:13}] CMH chi2={x2:7.3f}  p={p:.4f}"
                  + (" *" if p <= 0.05 else ""))

    # ---------------- CHECK 7: cluster bootstrap ----------------
    banner("CHECK 7  plate-level cluster bootstrap of pooled Short-vs-Long "
           "differences (seed 20261128, 20000 resamples)")
    rng = random.Random(20261128)

    def plate_counts(geno, proto, treat, out):
        return [sum(plates[(geno, proto, treat, out, rep)].values())
                for rep in (1, 2, 3)]

    contrasts = [
        ("Fungicide", "Germination"), ("Fungicide", "Fungal Growth"),
        ("No Alteration", "Germination"), ("No Alteration", "Fungal Growth"),
        ("Pre Soak", "Germination"), ("Pre Soak", "Fungal Growth"),
    ]
    for treat, out in contrasts:
        sp = {gn: plate_counts(gn, "Short", treat, out) for gn in ("B73", "SB")}
        lp = {gn: plate_counts(gn, "Long", treat, out) for gn in ("B73", "SB")}
        diffs = []
        for _ in range(20000):
            s = sum(rng.choice(sp[gn]) for gn in ("B73", "SB") for _ in range(3))
            l = sum(rng.choice(lp[gn]) for gn in ("B73", "SB") for _ in range(3))
            diffs.append((s - l) / 144)
        diffs.sort()
        lo, hi = diffs[int(0.025 * 20000)], diffs[int(0.975 * 20000) - 1]
        ple0 = sum(1 for d in diffs if d <= 0) / 20000
        print(f"    [{treat:13}/{out:13}] pooled diff mean "
              f"{sum(diffs)/len(diffs):+.3f}  cluster-bootstrap 95% CI "
              f"[{lo:+.3f}, {hi:+.3f}]  P(diff<=0)={ple0:.3f}"
              + (" *" if (lo > 0 or hi < 0) else ""))

    # ---------------- CHECK 8: untreated B73 claim ----------------
    banner("CHECK 8  'sterilization costs B73 germination relative to untreated'")
    kb = k_of("B73", "Untreated", "B73 Untreated", "Germination")
    for proto, treat in (("Short", "No Alteration"), ("Short", "Fungicide"),
                         ("Long", "Fungicide")):
        ks = k_of("B73", proto, treat, "Germination")
        p = fisher_p_frac(ks, 72 - ks, kb, 72 - kb)
        print(f"    B73 {proto}/{treat} {ks}/72 vs untreated {kb}/72: "
              f"Fisher p={p:.4f}" + ("  (not significant)" if p > 0.05 else " *"))

    # ---------------- CHECK 9: Exp2 paired analysis + Simpson audit ----------------
    banner("CHECK 9  Experiment 2 paired-well germination x contamination")
    tab = defaultdict(int)
    for (bl, out, letter, col), v in w2.items():
        if out == "Germinated":
            tab[(v, w2[(bl, "Contaminated", letter, col)])] += 1
    g1c1, g1c0 = tab[(1, 1)], tab[(1, 0)]
    g0c1, g0c0 = tab[(0, 1)], tab[(0, 0)]
    print(f"    2x2 (germ x cont): both={g1c1} germ-only={g1c0} "
          f"cont-only={g0c1} neither={g0c0}")
    p_pair = fisher_p_frac(g1c1, g1c0, g0c1, g0c0)
    print(f"    Fisher exact p={p_pair:.4f} for association between germination "
          f"and contamination")
    print("    per-source joint rates (germ/cont/both):")
    for src in ("CL21", "CL22", "GH21/22", "MX21/22"):
        bs = [b["label"] for b in blocks2 if b["label"].split(" ", 1)[0] == src]
        bt = sum(1 for (bl, out, letter, col), v in w2.items()
                 if out == "Germinated" and bl in bs and v == 1
                 and w2[(bl, "Contaminated", letter, col)] == 1)
        g = sum(k2(b, "Germinated") for b in bs)
        c = sum(k2(b, "Contaminated") for b in bs)
        print(f"      {src:8} {g}/{len(bs)*24} germ, {c}/{len(bs)*24} cont, "
              f"{bt} both")

    banner("CHECK 9b  sign-consistency (Simpson) audit of pooled Short-vs-Long claims")
    for treat in ("No Alteration", "Fungicide", "Pre Soak"):
        for out in ("Germination", "Fungal Growth"):
            dpool = (sum(k_of(g, "Short", treat, out) for g in ("B73", "SB"))
                     - sum(k_of(g, "Long", treat, out) for g in ("B73", "SB"))) / 144
            d73 = (k_of("B73", "Short", treat, out)
                   - k_of("B73", "Long", treat, out)) / 72
            dsb = (k_of("SB", "Short", treat, out)
                   - k_of("SB", "Long", treat, out)) / 72
            flip = "SIGN FLIP" if (d73 * dsb < 0) else ""
            print(f"    [{treat:13}/{out:13}] pooled {dpool:+.3f} | B73 {d73:+.3f} "
                  f"| SB {dsb:+.3f}  {flip}")

    # ---------------- CHECK 10: decision stress ----------------
    banner("CHECK 10  worst-line rates per candidate; 'Pre Soak is dominated' claim")
    print("    candidate | pooled germ/fungal | B73 germ/fungal | SB germ/fungal | "
          "worst-line germ | worst-line fungal")
    for proto in ("Short", "Long"):
        for treat in ("No Alteration", "Fungicide", "Pre Soak"):
            vals = {gn: (k_of(gn, proto, treat, "Germination"),
                         k_of(gn, proto, treat, "Fungal Growth"))
                    for gn in ("B73", "SB")}
            wg = min(v[0] for v in vals.values()) / 72
            wf = max(v[1] for v in vals.values()) / 72
            print(f"    {proto:5}/{treat:13} "
                  f"{sum(v[0] for v in vals.values())/144:.3f}/"
                  f"{sum(v[1] for v in vals.values())/144:.3f}  "
                  f"B73 {vals['B73'][0]/72:.3f}/{vals['B73'][1]/72:.3f}  "
                  f"SB {vals['SB'][0]/72:.3f}/{vals['SB'][1]/72:.3f}  "
                  f"worst {wg:.3f}/{wf:.3f}")
    ps = (k_of("B73", "Short", "Pre Soak", "Germination"),
          k_of("SB", "Short", "Pre Soak", "Germination"))
    pf = (k_of("B73", "Short", "Pre Soak", "Fungal Growth"),
          k_of("SB", "Short", "Pre Soak", "Fungal Growth"))
    dominated = True
    for proto in ("Short", "Long"):
        for treat in ("No Alteration", "Fungicide"):
            for i, gn in enumerate(("B73", "SB")):
                if (k_of(gn, proto, treat, "Germination") < ps[i]
                        and k_of(gn, proto, treat, "Fungal Growth") > pf[i]):
                    dominated = False
    check(dominated, "no protocol cell strictly beats Pre Soak on BOTH outcomes for "
                     "the SAME genotype (weak dominance check; pooled dominance "
                     "claimed by Session 1 reproduced)")

    # ---------------- CHECK 11: plate homogeneity, both outcomes ----------------
    banner("CHECK 11  per-plate homogeneity, BOTH outcomes (Session 1 checked "
           "fungal only)")
    maxspread = {"Germination": 0, "Fungal Growth": 0}
    flagged = []
    for geno in ("B73", "SB"):
        for proto in ("Short", "Long", "Untreated"):
            treat = (f"{geno} Untreated" if proto == "Untreated" else None)
            tlist = ["No Alteration", "Fungicide", "Pre Soak"] if treat is None else [treat]
            for treat in tlist:
                for out in ("Germination", "Fungal Growth"):
                    pc = [sum(plates[(geno, proto, treat, out, rep)].values())
                          for rep in (1, 2, 3)]
                    spread = max(pc) - min(pc)
                    maxspread[out] = max(maxspread[out], spread)
                    if spread >= 8:
                        flagged.append(f"{geno}/{proto}/{treat}/{out}: {pc}")
    print(f"    max per-plate spread: germination {maxspread['Germination']}/24, "
          f"fungal {maxspread['Fungal Growth']}/24")
    check(maxspread["Germination"] < 12 and maxspread["Fungal Growth"] < 12,
          "no cell has per-plate spread >= 12 in either outcome "
          "(Session 1's 'max 11' claim reproduced and extended to germination)")
    print(f"    cells with spread >= 8 ({len(flagged)}):")
    for f_ in flagged:
        print(f"      {f_}")

    # ---------------- verdict ----------------
    banner("VERDICT")
    print(f"    checks failed: {len(FAILS)}")
    for f_ in FAILS:
        print(f"      - {f_}")
    print(f"    warnings: {len(WARNS)}")
    for w in WARNS:
        print(f"      - {w}")
    print(f"    shared secret in stdout: none; no-lookup rule: no network used")
    return 0


if __name__ == "__main__":
    sys.exit(main())
