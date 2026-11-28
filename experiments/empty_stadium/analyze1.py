from load import load, classify
import collections, statistics

rows = load()
for r in rows:
    r["status"] = classify(r["div"], r["date"])
    r["empty"] = 1 if r["status"] == "empty" else 0
    r["home_win"] = 1 if r["res"] == "H" else 0
    r["draw"] = 1 if r["res"] == "D" else 0
    r["margin"] = r["hg"] - r["ag"]
    r["home_share"] = (3 * r["home_win"] + r["draw"]) / 3.0
    try:
        r["hcard"] = int(float(r["hy"])) - int(float(r["ay"]))
    except ValueError:
        r["hcard"] = None

DIVS = ["E0","E1","D1","SP1","I1","F1","N1","P1","T1","SC0","B1"]

# Season-by-season home advantage (attended matches only), per league
print("=== Home points share (attended matches only) ===")
print("league season n hw_rate share margin")
by = collections.defaultdict(list)
for r in rows:
    if r["status"] == "attended":
        by[(r["div"], r["season"])].append(r)
for k in sorted(by):
    if k[1] < "2012-13": continue
    g = by[k]
    n = len(g)
    hw = sum(x["home_win"] for x in g) / n
    sh = sum(x["home_share"] for x in g) / n
    mg = sum(x["margin"] for x in g) / n
    if k[1] >= "2017-18":
        print(k[0], k[1], n, f"{hw:.3f} {sh:.3f} {mg:+.3f}")

# Empty vs attended headline per league
print("\n=== Empty-stadium comparison (match-level means) ===")
print("league regime n hw_rate share margin")
res = {}
for dv in DIVS:
    a = [r for r in rows if r["div"] == dv and r["status"] == "attended" and r["season"] >= "2015-16"]
    e = [r for r in rows if r["div"] == dv and r["status"] == "empty" and r["season"] in ("2019-20", "2020-21")]
    for name, g in (("attended", a), ("empty", e)):
        if not g: continue
        n = len(g)
        hw = sum(x["home_win"] for x in g) / n
        sh = sum(x["home_share"] for x in g) / n
        mg = sum(x["margin"] for x in g) / n
        print(dv, name, n, f"{hw:.3f} {sh:.3f} {mg:+.3f}")
