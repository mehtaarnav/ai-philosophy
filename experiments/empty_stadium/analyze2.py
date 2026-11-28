from load import load, classify
import collections, math

rows = load()
for r in rows:
    r["status"] = classify(r["div"], r["date"])
    r["home_win"] = 1 if r["res"] == "H" else 0
    r["draw"] = 1 if r["res"] == "D" else 0
    r["share"] = (3 * r["home_win"] + r["draw"]) / 3.0
    r["margin"] = r["hg"] - r["ag"]
    r["matchday_phase"] = None  # filled per league-season by date rank

def mean(g, k="share"):
    return sum(x[k] for x in g) / len(g) if g else None

def paired_diff(leagues, empty_season, status_filter="empty", baseline=("2015-16","2016-17","2017-18","2018-19"), same_phase=False, key="share", home_side=True):
    """Per-team paired diff-in-means of `key` between empty-window home matches and
    baseline attended home matches. Returns per-league mean diff, sd, n_teams, t, sign p."""
    out = []
    for dv in leagues:
        team_stats = {}
        em, ba = [], []
        for r in rows:
            if r["div"] != dv or r["home_side_key"] if False else False: pass
        # collect
        empt = [r for r in rows if r["div"] == dv and r["season"] == empty_season
                and r["status"] == status_filter]
        base = [r for r in rows if r["div"] == dv and r["season"] in baseline
                and r["status"] == "attended"]
        if same_phase:
            if not empt: continue
            md_min = min(x["_md"] for x in empt); md_max = max(x["_md"] for x in empt)
            base = [r for r in base if md_min <= r["_md"] <= md_max]
        if not empt: continue
        eh = collections.defaultdict(list); bh = collections.defaultdict(list)
        for r in empt:
            if r["home"] not in eh or True: eh[r["home"]].append(r[key])
        for r in base:
            bh[r["home"]].append(r[key])
        diffs = []
        for t, vals in eh.items():
            if t in bh and len(vals) >= 2 and len(bh[t]) >= 4:
                diffs.append(sum(vals)/len(vals) - sum(bh[t])/len(bh[t]))
        n = len(diffs)
        if n < 4: continue
        m = sum(diffs)/n
        sd = math.sqrt(sum((d-m)**2 for d in diffs)/(n-1)) if n > 1 else 0.0
        tstat = m / (sd / math.sqrt(n)) if sd > 0 else float("inf")
        pos = sum(1 for d in diffs if d > 0)
        out.append((dv, n, m, sd, tstat, pos))
    return out

# fill matchday index within league-season (by date order, 2 matches/team/round approx: use date rank)
def fill_md():
    groups = collections.defaultdict(list)
    for r in rows: groups[(r["div"], r["season"])].append(r)
    for g, glist in groups.items():
        dates = sorted({x["date"] for x in glist})
        didx = {d: i + 1 for i, d in enumerate(dates)}
        for x in glist: x["_md"] = didx[x["date"]]
fill_md()

print("=== D-A: 2019-20 within-season, attended(before 2020-03-08) vs empty restart, per-team paired ===")
print("league n_teams mean_diff(share) sd t signs+")
for row in paired_diff(["E0","E1","D1","SP1","I1","P1","T1"], "2019-20"):
    print(row[0], row[1], f"{row[2]:+.4f}", f"{row[3]:.4f}", f"t={row[4]:+.2f}", f"{row[5]}/{row[1]}")

print("\n=== D-A phase-controlled: only baseline matchdays in the restart's matchday range ===")
for row in paired_diff(["E0","E1","D1","SP1","I1","P1","T1"], "2019-20", same_phase=True):
    print(row[0], row[1], f"{row[2]:+.4f}", f"{row[3]:.4f}", f"t={row[4]:+.2f}", f"{row[5]}/{row[1]}")

print("\n=== D-B: 2020-21 empty window vs 2015-19 baseline, per-team paired ===")
for row in paired_diff(["E0","E1","D1","SP1","I1","F1","N1","P1","SC0","B1"], "2020-21"):
    print(row[0], row[1], f"{row[2]:+.4f}", f"{row[3]:.4f}", f"t={row[4]:+.2f}", f"{row[5]}/{row[1]}")

print("\n=== D-C: Eredivisie 2021-22 lockdown window vs same-season attended (within-season) ===")
for row in paired_diff(["N1"], "2021-22", baseline=("2021-22",)):
    print(row[0], row[1], f"{row[2]:+.4f}", f"{row[3]:.4f}", f"t={row[4]:+.2f}", f"{row[5]}/{row[1]}")
