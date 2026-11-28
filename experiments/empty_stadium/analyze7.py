import math
from collections import defaultdict
from load import load, classify

rows = load()
for r in rows:
    r["status"] = classify(r["div"], r["date"])
    r["home_win"] = 1.0 if r["res"] == "H" else 0.0
    r["draw"] = 1.0 if r["res"] == "D" else 0.0
    r["share"] = (3.0 * r["home_win"] + r["draw"]) / 3.0

DIVS = ["E0","E1","D1","SP1","I1","F1","N1","P1","T1","SC0","B1"]
BASE_SEASONS = ["2015-16","2016-17","2017-18","2018-19","2022-23","2023-24","2024-25"]

# month-of-season index: for div with Aug start use calendar month; simpler: use
# "months since season start" computed per league-season by comparing to that season's min month.
def month_index(r):
    d = r["date"]
    # season start month: Aug for most; Jul for others; use min month of that season's matches
    return d.month

# Baseline: pooled home share by (calendar month) across attended seasons
base = defaultdict(list)
cur = defaultdict(list)
for r in rows:
    if r["div"] not in DIVS: continue
    if r["status"] == "attended" and r["season"] in BASE_SEASONS:
        base[(r["div"], r["date"].month)].append(r["share"])
    if r["season"] == "2020-21" and r["status"] in ("attended","empty","limited"):
        cur[(r["div"], r["date"].month)].append(r["share"])

print("=== Month-aligned 2020-21 deficits (home share, vs attended baseline same calendar month) ===")
print(f"{'lg':<5}{'Sep':>8}{'Oct':>8}{'Nov':>8}{'Dec':>8}{'Jan':>8}{'Feb':>8}{'Mar':>8}{'Apr':>8}{'May':>8}")
rows_out = []
for dv in DIVS:
    line = []
    for mo in range(9, 13):
        m = (dv, mo); mo2 = (dv, mo - 8)  # placeholder
    for mo in [9,10,11,12,1,2,3,4,5]:
        b = base.get((dv, mo), []); c = cur.get((dv, mo), [])
        if len(b) < 40 or len(c) < 10:
            line.append("   .   "); continue
        d = sum(c)/len(c) - sum(b)/len(b)
        se = math.sqrt(sum((x-sum(b)/len(b))**2 for x in b)/(len(b)-1)/len(b) +
                       sum((x-sum(c)/len(c))**2 for x in c)/(len(c)-1)/len(c))
        line.append(f"{d:+.3f}({len(c)})" if abs(d) > 0.2 else f"{d:+.3f} ")
        rows_out.append((dv, mo, d, len(c)))
    print(f"{dv:<5}" + "".join(f"{x:>9}" for x in line))

early = [d for dv, mo, d, n in rows_out if mo in (9,10) and n >= 10]
late  = [d for dv, mo, d, n in rows_out if mo in (3,4,5) and n >= 10]
def stats(v):
    mu = sum(v)/len(v)
    sd = math.sqrt(sum((x-mu)**2 for x in v)/(len(v)-1))
    return f"mean={mu:+.4f} sd={sd:.4f} n={len(v)} t={mu/(sd/math.sqrt(len(v))):+.2f}"
print("\nearly (Sep-Oct) deficits:", stats(early))
print("late (Mar-May) deficits: ", stats(late))

# Per-league season totals with month decomposition: what fraction of each league's
# 2020-21 deficit comes from Aug-Dec (empty, early) vs Jan-May?
print("\n=== Pooled: is the 2020-21 deficit flat across the season? deficit by month (all leagues) ===")
bym = defaultdict(lambda: ([], []))
for dv in DIVS:
    for mo in [9,10,11,12,1,2,3,4,5]:
        b = base.get((dv, mo), []); c = cur.get((dv, mo), [])
        if len(b) < 40 or len(c) < 10: continue
        d_all = bym[mo]
        # weighted pooled deficit: sum(c_i - mean(b)) over matches
        mb = sum(b)/len(b)
        d_all[0].extend(x - mb for x in c)
        d_all[1].append(len(c))
for mo in [9,10,11,12,1,2,3,4,5]:
    if mo not in bym: continue
    v, ns = bym[mo]
    mu = sum(v)/len(v)
    se = math.sqrt(sum(x*x for x in v)/len(v)/len(v))
    print(f"  month {mo:>2}: n={len(v):>4} deficit={mu:+.4f} se={se:.4f} z={mu/se:+.2f}")
