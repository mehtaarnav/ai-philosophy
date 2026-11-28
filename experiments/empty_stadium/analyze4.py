from load import load, classify
import collections, math, json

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

def m(g, k="share"):
    return sum(x[k] for x in g) / len(g)

BASELINE = ("2015-16","2016-17","2017-18","2018-19")
DIVS = ["E0","E1","D1","SP1","I1","F1","N1","P1","T1","SC0","B1"]

# attended-season league means and noise sd
att = collections.defaultdict(list)
for r in rows:
    if r["status"] == "attended" and (r["season"] in BASELINE or r["season"] in ("2022-23","2023-24","2024-25")):
        att[r["div"]].append(r)
league_mu = {dv: m(att[dv]) for dv in DIVS}
league_sd = {}
for dv in DIVS:
    seas = collections.defaultdict(list)
    for r in att[dv]: seas[r["season"]].append(r)
    devs = [m(g) - league_mu[dv] for s, g in seas.items() if len(g) >= 100]
    league_sd[dv] = math.sqrt(sum(d*d for d in devs)/(len(devs)-1)) if len(devs) > 1 else 0.03

# COVID windows: (div, season, status, label)
WINDOWS = [
    ("E0","2019-20","empty","E0 2019-20 restart (0 fans)"),
    ("E1","2019-20","empty","E1 2019-20 restart (0 fans)"),
    ("D1","2019-20","empty","D1 2019-20 restart (0 fans)"),
    ("SP1","2019-20","empty","SP1 2019-20 restart (0 fans)"),
    ("I1","2019-20","empty","I1 2019-20 restart (0 fans)"),
    ("P1","2019-20","empty","P1 2019-20 restart (0 fans)"),
    ("T1","2019-20","empty","T1 2019-20 restart (0 fans)"),
    ("E0","2020-21","empty","E0 2020-21 empty (0 fans)"),
    ("E1","2020-21","empty","E1 2020-21 empty (0 fans)"),
    ("D1","2020-21","empty","D1 2020-21 empty (0 fans)"),
    ("SP1","2020-21","empty","SP1 2020-21 empty (0 fans)"),
    ("I1","2020-21","empty","I1 2020-21 empty (0 fans)"),
    ("F1","2020-21","empty","F1 2020-21 empty (0 fans)"),
    ("N1","2020-21","empty","N1 2020-21 empty (0 fans)"),
    ("P1","2020-21","empty","P1 2020-21 empty (0 fans)"),
    ("SC0","2020-21","empty","SC0 2020-21 empty (0 fans)"),
    ("B1","2020-21","empty","B1 2020-21 empty (0 fans)"),
    ("D1","2020-21","limited","D1 2020-21 Sep-Oct (~10% caps)"),
    ("E0","2020-21","limited","E0 2020-21 Dec (2k home fans ~5%)"),
    ("E1","2020-21","limited","E1 2020-21 Dec (2k home fans ~5%)"),
    ("I1","2020-21","limited","I1 2020-21 late (~25-50%)"),
    ("F1","2020-21","limited","F1 2020-21 May (35%/5k)"),
    ("SP1","2020-21","limited","SP1 2020-21 final (~few %)"),
    ("E0","2020-21","limited_May","E0 2020-21 May (10k/25% home-only)"),
    ("E1","2020-21","limited_May","E1 2020-21 May (10k/25% home-only)"),
    ("N1","2021-22","empty","N1 2021-22 lockdown (0 fans)"),
    ("D1","2021-22","limited","D1 2021-22 Dec (2G+ ~50%)"),
]

print("=== Window-level deficits vs league attended mean (share) ===")
print("window n deficit share z sd_league")
res = []
for (dv, season, status, label) in WINDOWS:
    if status.endswith("_May"):
        g = [r for r in rows if r["div"]==dv and r["season"]==season and r["date"] >= __import__("datetime").date(2021,5,17) and r["status"]=="limited"]
    else:
        g = [r for r in rows if r["div"]==dv and r["season"]==season and r["status"]==status]
    if not g: continue
    deficit = m(g) - league_mu[dv]
    z = deficit / league_sd[dv]
    res.append(dict(div=dv, season=season, label=label, n=len(g), share=m(g), deficit=deficit, z=z))
    print(f"{label:40s} n={len(g):4d} deficit={deficit:+.3f} z={z:+.2f}")

# pooled by crowd level
def grp(pred):
    g = [x for x in res if pred(x)]
    n = sum(x["n"] for x in g)
    wdef = sum(x["deficit"]*x["n"] for x in g)/n
    return n, wdef, g
print("\n=== Pooled: zero-crowd restart windows (2019-20) ===")
n, wdef, g = grp(lambda x: "restart" in x["label"] and "0 fans" in x["label"])
print(f"n={n} weighted deficit={wdef:+.4f}; league values:", [f'{x["div"]}:{x["deficit"]:+.3f}' for x in g])
print("\n=== Pooled: zero-crowd 2020-21 windows ===")
n, wdef, g = grp(lambda x: "2020-21" in x["label"] and "0 fans" in x["label"])
print(f"n={n} weighted deficit={wdef:+.4f}; league values:", [f'{x["div"]}:{x["deficit"]:+.3f}' for x in g])
print("\n=== Pooled: partial-crowd windows ===")
n, wdef, g = grp(lambda x: "0 fans" not in x["label"])
print(f"n={n} weighted deficit={wdef:+.4f}; league values:", [f'{x["div"]}:{x["deficit"]:+.3f}' for x in g])

json.dump(res, open("windows.json","w"), indent=1)
