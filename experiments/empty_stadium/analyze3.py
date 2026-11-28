from load import load, classify
import collections, math

rows = load()
for r in rows:
    r["status"] = classify(r["div"], r["date"])
    r["home_win"] = 1 if r["res"] == "H" else 0
    r["draw"] = 1 if r["res"] == "D" else 0
    r["share"] = (3 * r["home_win"] + r["draw"]) / 3.0
    r["margin"] = r["hg"] - r["ag"]
    try: r["hcard"] = int(float(r["hy"])) - int(float(r["ay"]))
    except ValueError: r["hcard"] = None
    try: r["hfoul"] = int(float(r["hf"])) - int(float(r["af"]))
    except ValueError: r["hfoul"] = None
    try: r["hshot"] = int(float(r["hs"])) - int(float(r["as_"]))
    except ValueError: r["hshot"] = None

def m(g, k):
    vals = [x[k] for x in g if x[k] is not None]
    return sum(vals) / len(vals) if vals else float("nan")

DIVS = ["E0","E1","D1","SP1","I1","F1","N1","P1","T1","SC0","B1"]

print("=== E0 home points share per regime ===")
for dv in ["E0"]:
    for season in ["2015-16","2016-17","2017-18","2018-19","2019-20","2020-21","2021-22","2022-23","2023-24","2024-25","2025-26"]:
        for st in ("attended","empty","limited"):
            g = [r for r in rows if r["div"]==dv and r["season"]==season and r["status"]==st]
            if len(g) >= 20:
                print(dv, season, st, len(g), f"{m(g,'share'):.3f}", f"{m(g,'margin'):+.3f}")

print("\n=== 2019-20 E0: home share by matchday (attended vs restart) ===")
groups = collections.defaultdict(list)
for r in rows:
    if r["div"]=="E0" and r["season"]=="2019-20":
        groups[(r["status"], r["_md"] if "_md" in r else None)].append(r)
# fill md
g20 = [r for r in rows if r["div"]=="E0" and r["season"]=="2019-20"]
dates = sorted({x["date"] for x in g20}); didx = {d:i+1 for i,d in enumerate(dates)}
for x in g20: x["_md"] = didx[x["date"]]
for lo, hi in [(1,9),(10,19),(20,29),(30,38)]:
    for st in ("attended","empty"):
        g = [x for x in g20 if st == x["status"] and lo <= x["_md"] <= hi]
        if g: print(f"MD{lo}-{hi}", st, len(g), f"{m(g,'share'):.3f}")

print("\n=== Baseline: home share by matchday range, attended 2015-19 ===")
g19 = [r for r in rows if r["div"]=="E0" and r["season"] in ("2015-16","2016-17","2017-18","2018-19")]
dates = sorted({x["date"] for x in g19}); didx = {d:i+1 for i,d in enumerate(dates)}
for x in g19: x["_md"] = didx[x["date"]]
for lo, hi in [(1,9),(10,19),(20,29),(30,38)]:
    g = [x for x in g19 if lo <= x["_md"] <= hi]
    print(f"MD{lo}-{hi}", len(g), f"{m(g,'share'):.3f}")

print("\n=== Mechanism: home-minus-away gaps, E0+D1+SP1 (2015-19 attended vs 2020-21 empty) ===")
for dv in ["E0","E1","D1","SP1","I1"]:
    a = [r for r in rows if r["div"]==dv and r["season"] in ("2015-16","2016-17","2017-18","2018-19")]
    e = [r for r in rows if r["div"]==dv and r["season"]=="2020-21" and r["status"]=="empty"]
    line = [dv, f"nA={len(a)} nE={len(e)}"]
    for k in ("hcard","hfoul","hshot"):
        line.append(f"{k}: {m(a,k):+.2f} -> {m(e,k):+.2f}")
    print(" ".join(line))

print("\n=== 2019-20 mechanism (within-season): E0+D1 ===")
for dv in ["E0","D1","SP1","I1"]:
    a = [r for r in rows if r["div"]==dv and r["season"]=="2019-20" and r["status"]=="attended"]
    e = [r for r in rows if r["div"]==dv and r["season"]=="2019-20" and r["status"]=="empty"]
    line = [dv, f"nA={len(a)} nE={len(e)}"]
    for k in ("hcard","hfoul","hshot"):
        line.append(f"{k}: {m(a,k):+.2f} -> {m(e,k):+.2f}")
    print(" ".join(line))

print("\n=== Ordinary-season volatility benchmark: SD of year-over-year change in league home share ===")
by = collections.defaultdict(dict)
for r in rows:
    if r["status"] == "attended" and r["season"] >= "2012-13":
        by[r["div"]].setdefault(r["season"], []).append(r)
allch = []
for dv in DIVS:
    seas = sorted(s for s in by[dv] if len(by[dv][s]) >= 150)
    shares = [(s, m(by[dv][s], "share")) for s in seas]
    for i in range(1, len(shares)):
        if int(shares[i][0][:4]) - int(shares[i-1][0][:4]) in (1,):
            allch.append(shares[i][1] - shares[i-1][1])
print(f"n={len(allch)} mean={sum(allch)/len(allch):+.4f} sd={math.sqrt(sum((c-sum(allch)/len(allch))**2 for c in allch)/(len(allch)-1)):.4f}")

print("\n=== Sub-rule contrast 2020-21 (paired diffs from D-B, restated) ===")
print("3-sub leagues (E0, E1): -0.104, -0.073")
print("5-sub leagues (D1, SP1, I1, F1): -0.052, -0.015, -0.036, -0.098")
