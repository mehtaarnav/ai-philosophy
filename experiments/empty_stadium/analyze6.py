import numpy as np, math, datetime, collections
from collections import defaultdict
from load import load, classify

rows = load()
for r in rows:
    r["status"] = classify(r["div"], r["date"])
    r["home_win"] = 1.0 if r["res"] == "H" else 0.0
    r["draw"] = 1.0 if r["res"] == "D" else 0.0
    r["share"] = (3.0 * r["home_win"] + r["draw"]) / 3.0
    r["margin"] = float(r["hg"] - r["ag"])
    for k, (h, a) in {"hcard": ("hy","ay"), "hfoul": ("hf","af"), "hshot": ("hs","as_")}.items():
        try: r[k] = float(r[h]) - float(r[a])
        except ValueError: r[k] = None

DIVS = ["E0","E1","D1","SP1","I1","F1","N1","P1","T1","SC0","B1"]
BASE = ("2015-16","2016-17","2017-18","2018-19")

def m(g, k):
    vals = [x[k] for x in g if x[k] is not None]
    return sum(vals)/len(vals) if vals else float("nan")

def paired(sel_a, sel_b, key="share", min_a=2, min_b=4):
    da, db = defaultdict(list), defaultdict(list)
    for i in sel_a: da[rows[i]["home"]].append(rows[i][key])
    for i in sel_b: db[rows[i]["home"]].append(rows[i][key])
    diffs = [sum(v)/len(v) - sum(db[t])/len(db[t]) for t, v in da.items()
             if t in db and len(v) >= min_a and len(db[t]) >= min_b]
    if len(diffs) < 4: return None
    n = len(diffs); mu = sum(diffs)/n
    sd = math.sqrt(sum((x-mu)**2 for x in diffs)/(n-1))
    return n, mu, mu/(sd/math.sqrt(n)) if sd > 0 else float("inf")

sel = lambda pred: [i for i, r in enumerate(rows) if pred(r)]

print("=== D-C final: N1 2021-22 lockdown (empty Nov13-Jan24) vs (a) attended Feb25+ same season, (b) 2015-19 ===")
a_lock = sel(lambda r: r["div"]=="N1" and r["status"]=="empty" and datetime.date(2021,11,13) <= r["date"] <= datetime.date(2022,1,24))
a_att  = sel(lambda r: r["div"]=="N1" and r["status"]=="attended" and r["date"] >= datetime.date(2022,2,25))
a_base = sel(lambda r: r["div"]=="N1" and r["status"]=="attended" and r["season"] in BASE)
print(f"lockdown n={len(a_lock)}, attended-2022 n={len(a_att)}, baseline n={len(a_base)}")
print("vs same season:", paired(a_lock, a_att))
print("vs 2015-19:    ", paired(a_lock, a_base))
a_lim = sel(lambda r: r["div"]=="N1" and r["status"]=="limited")
print("limited (1/3 cap) vs 2015-19:", paired(a_lim, a_base), f"n_limited={len(a_lim)}")

print("\n=== 2021-22 season deficits vs 2015-19 (team-paired, home share) — partial/limited-crowd season ===")
for dv in DIVS:
    sa = sel(lambda r, d=dv: r["div"]==d and r["season"]=="2021-22" and r["status"] in ("attended","limited","empty"))
    sb = sel(lambda r, d=dv: r["div"]==d and r["season"] in BASE and r["status"]=="attended")
    st = collections.Counter(rows[i]["status"] for i in sa)
    res = paired(sa, sb)
    if res: print(f"  {dv} n={len(sa)} {dict(st)} deficit={res[1]:+.4f} t={res[2]:+.2f}")

print("\n=== Mechanism recovery test: home-foul / home-card / home-shot gaps by regime, within league-seasons having >1 regime ===")
by_ls = defaultdict(lambda: defaultdict(list))
for r in rows:
    if r["season"] >= "2019-20" and r["season"] <= "2022-23" and r["status"] != "mixed" and r["div"] in DIVS:
        by_ls[(r["div"], r["season"])][r["status"]].append(r)
print(f"{'league-season':<22}{'n_att':>6}{'n_emp':>6}{'n_lim':>6} | {'foul A->E->L':>24} | {'card A->E->L':>22} | {'shot A->E->L':>22}")
for k in sorted(by_ls):
    d = by_ls[k]
    if len(d) < 2: continue
    A, E, L = d.get("attended", []), d.get("empty", []), d.get("limited", [])
    if not E: continue
    f = [f"{m(g,'hfoul'):+.2f}" for g in (A, E, L)]
    c = [f"{m(g,'hcard'):+.2f}" for g in (A, E, L)]
    s = [f"{m(g,'hshot'):+.2f}" for g in (A, E, L)]
    print(f"{k[0]} {k[1]:<17}{len(A):>6}{len(E):>6}{len(L):>6} | {'/'.join(f):>24} | {'/'.join(c):>22} | {'/'.join(s):>22}")

print("\n=== E0 2020-21 month-by-month home share (phase check for the -0.096) ===")
mons = defaultdict(list)
for r in rows:
    if r["div"]=="E0" and r["season"]=="2020-21":
        mons[(r["date"].year, r["date"].month)].append(r["share"])
for k in sorted(mons):
    v = mons[k]
    print(f"  {k[0]}-{k[1]:02d}: n={len(v):>3} share={sum(v)/len(v):.3f}")

print("\n=== Sign test: 2020-21 home-share deficit vs 2015-19, all 10 leagues (season-level means, unpaired) ===")
def ls_mean(dv, sn, sts=("attended","empty","limited")):
    g = [r for r in rows if r["div"]==dv and r["season"]==sn and r["status"] in sts]
    return sum(x["share"] for x in g)/len(g) if len(g) > 100 else None
neg = 0; tot = 0
for dv in DIVS:
    a = ls_mean(dv, "2020-21"); b = sum(m([r for r in rows if r["div"]==dv and r["season"]==s and r["status"]=="attended"], "share") for s in BASE)/4
    if a is not None:
        tot += 1; neg += (a < b)
        print(f"  {dv}: 2020-21 {a:.3f} vs 2015-19 {b:.3f} diff {a-b:+.4f}")
from math import comb
print(f"  sign test: {neg}/{tot} negative, p(one-sided) = {sum(comb(tot,k) for k in range(neg, tot+1))/2**tot:.4f}")

print("\n=== Ordinary volatility benchmark recomputed with fixed loader ===")
by = defaultdict(dict)
for r in rows:
    if r["status"] == "attended":
        by[r["div"]].setdefault(r["season"], []).append(r["share"])
allch = []
for dv in DIVS:
    seas = sorted(s for s in by[dv] if len(by[dv][s]) >= 150)
    sh = {s: sum(by[dv][s])/len(by[dv][s]) for s in seas}
    for s in seas[1:]:
        y = int(s[:4])
        prev = f"{y-1}-{str(y)[2:]}"
        if prev in sh and (y - int(prev[:4])) == 1:
            allch.append(sh[s] - sh[prev])
mu = sum(allch)/len(allch)
sd = math.sqrt(sum((c-mu)**2 for c in allch)/(len(allch)-1))
print(f"n={len(allch)} league-season transitions, mean={mu:+.4f}, sd={sd:.4f}")
big = sum(1 for c in allch if abs(c) >= 0.096)
print(f"transitions with |change| >= 0.096 (E0 2020-21 size): {big}/{len(allch)}")
