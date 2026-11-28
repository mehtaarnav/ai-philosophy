import csv, json, datetime, os, sys

SRC = os.environ.get("MATCHES", "/workspace/club-football/data/Matches.csv")
DIVS = ["E0","E1","D1","SP1","I1","F1","N1","P1","T1","SC0","B1","G1"]

def parse_date(s):
    return datetime.date.fromisoformat(s)

RESTART_END = {"E0":"2020-07-27","E1":"2020-07-23","D1":"2020-07-10","SP1":"2020-07-20",
               "I1":"2020-08-03","P1":"2020-07-27","T1":"2020-07-27"}

def season_label(d, div=""):
    # 2019-20 league restarts were played June-July 2020: keep them in 2019-20
    if div in RESTART_END:
        end = datetime.date.fromisoformat(RESTART_END[div])
        if datetime.date(2020, 6, 1) <= d <= end:
            return "2019-20"
    y = d.year
    if d.month >= 7: return f"{y}-{str(y+1)[2:]}"
    return f"{y-1}-{str(y)[2:]}"

def load():
    rows = []
    with open(SRC, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for row in r:
            if row["Division"] not in DIVS: continue
            d = row["MatchDate"]
            if not d or d[:4] < "2010" or d[:4] > "2025": continue
            try: date = parse_date(d)
            except ValueError: continue
            try:
                hg = int(float(row["FTHome"])); ag = int(float(row["FTAway"]))
            except ValueError: continue
            rows.append(dict(
                div=row["Division"], date=date, season=season_label(date, row["Division"]),
                home=row["HomeTeam"], away=row["AwayTeam"],
                hg=hg, ag=ag,
                res=row["FTResult"] or "D" if (hg==ag) else row["FTResult"],
                hs=row["HomeShots"] or "", as_=row["AwayShots"] or "",
                hf=row["HomeFouls"] or "", af=row["AwayFouls"] or "",
                hy=row["HomeYellow"] or "", ay=row["AwayYellow"] or "",
                hr=row["HomeRed"] or "", ar=row["AwayRed"] or "",
                elo_h=row["HomeElo"] or "", elo_a=row["AwayElo"] or "",
            ))
    return rows

# Crowd regime classification. Rules: list of (mode, start, end, status)
# status in {"attended","empty","limited"} ; first matching rule wins.
# Dates verified against contemporaneous reporting (see phase-xxi.md sources).
R = [
    # 2019-20 restarts, all behind closed doors (F1, N1, SC0 curtailed: no rule -> attended until suspension cutoff below)
    ("D1", "2020-05-16", "2020-07-10", "empty"),
    ("P1", "2020-06-03", "2020-07-27", "empty"),
    ("SP1","2020-06-11", "2020-07-20", "empty"),
    ("T1", "2020-06-12", "2020-07-27", "empty"),
    ("E0", "2020-06-17", "2020-07-27", "empty"),
    ("E1", "2020-06-20", "2020-07-23", "empty"),
    ("I1", "2020-06-20", "2020-08-03", "empty"),
    # 2020-21 empty windows (uncontroversial policy)
    ("E0", "2020-09-12", "2020-12-01", "empty"),
    ("E0", "2020-12-02", "2020-12-30", "limited"),   # up to 2,000 home fans
    ("E0", "2020-12-31", "2021-05-16", "empty"),
    ("E0", "2021-05-17", "2021-05-25", "limited"),   # up to 10k / 25%, home fans only
    ("E1", "2020-09-12", "2020-12-01", "empty"),
    ("E1", "2020-12-02", "2020-12-30", "limited"),
    ("E1", "2020-12-31", "2021-05-16", "empty"),
    ("E1", "2021-05-17", "2021-05-25", "limited"),
    ("D1", "2020-09-18", "2020-11-01", "limited"),   # 0-20% by state
    ("D1", "2020-11-02", "2021-05-23", "empty"),
    ("SP1","2020-09-12", "2021-05-16", "empty"),
    ("SP1","2021-05-17", "2021-05-23", "limited"),
    ("I1", "2020-09-19", "2021-04-25", "empty"),
    ("I1", "2021-04-26", "2021-05-23", "limited"),   # small regional caps
    ("F1", "2020-08-21", "2021-05-18", "empty"),
    ("F1", "2021-05-19", "2021-05-24", "limited"),   # 35% / 5,000
    ("N1", "2020-09-12", "2020-10-13", "limited"),
    ("N1", "2020-10-14", "2021-05-16", "empty"),
    ("P1", "2020-09-18", "2021-04-30", "empty"),
    ("P1", "2021-05-01", "2021-05-20", "limited"),
    ("SC0", "2020-08-01", "2021-05-16", "empty"),
    ("B1", "2020-08-08", "2021-05-24", "empty"),
    ("G1", "2020-09-01", "2021-05-24", "empty"),
    # 2021-22 remaining restrictions
    ("N1", "2021-11-13", "2022-01-24", "empty"),     # Dutch lockdown (verified: empty from 13 Nov 2021)
    ("N1", "2022-01-25", "2022-02-24", "limited"),   # one-third capacity
    ("N1", "2022-02-25", "2022-06-30", "attended"),  # full capacity from 25 Feb 2022
    ("I1", "2022-04-01", "2022-06-30", "attended"),  # Italy 100% outdoor from 1 Apr 2022
    ("D1", "2021-11-20", "2022-01-16", "limited"),   # 2G+ caps in many states
    ("I1", "2021-08-21", "2022-03-31", "limited"),   # 50/75% caps
    ("SP1","2021-08-13", "2022-04-30", "limited"),   # regional caps most of season
    ("F1", "2021-08-08", "2022-03-31", "limited"),   # health-pass era; near-full late
    # 2021-22 openings to full capacity
    ("E0", "2021-07-19", "2022-06-30", "attended"),
    ("E1", "2021-07-19", "2022-06-30", "attended"),
    ("SC0", "2021-08-07", "2022-06-30", "attended"),
    ("D1", "2021-08-20", "2021-11-19", "attended"),   # 3G era, near-full
    ("D1", "2022-01-17", "2022-06-30", "attended"),
    ("F1", "2022-04-01", "2022-06-30", "attended"),
    ("G1", "2021-08-01", "2022-06-30", "attended"),
]

def classify(div, date):
    pre_covid_end = datetime.date(2020, 3, 8)
    open_from_2223 = datetime.date(2022, 7, 1)
    if date < pre_covid_end:
        return "attended"
    if date >= open_from_2223:
        return "attended"
    for (dv, s, e, st) in R:
        if dv != div: continue
        sd, ed = datetime.date.fromisoformat(s), datetime.date.fromisoformat(e)
        if sd <= date <= ed:
            return st
    return "mixed"

if __name__ == "__main__":
    from collections import Counter, defaultdict
    rows = load()
    print(len(rows), "matches loaded")
    # completeness of key league-seasons (expected: 20-team=380, 24-team=552, 18-team=306)
    tot = Counter((r["div"], r["season"]) for r in rows)
    for k in [("E0","2019-20"),("E0","2020-21"),("E1","2019-20"),("E1","2020-21"),("D1","2019-20"),("D1","2020-21"),("SP1","2019-20"),("I1","2019-20")]:
        print(k, tot[k])
    # season x div x status counts for 2019-20..2022-23
    from collections import Counter, defaultdict
    c = Counter((r["div"], r["season"], classify(r["div"], r["date"])) for r in rows)
    for k in sorted(c):
        if k[1] in ("2019-20","2020-21","2021-22","2022-23"):
            print(k, c[k])
    # check stat coverage by division
    cov = defaultdict(Counter)
    for r in rows:
        cov[r["div"]]["n"] += 1
        for fld in ("hf","hy","hs"):
            if r[fld] != "": cov[r["div"]][fld] += 1
    for dv in sorted(cov): print(dv, dict(cov[dv]))
