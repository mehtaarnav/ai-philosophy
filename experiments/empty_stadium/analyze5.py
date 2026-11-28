import numpy as np, random, datetime, math
from collections import defaultdict
from load import load, classify

rows = load()
for r in rows:
    r["status"] = classify(r["div"], r["date"])
    r["home_win"] = 1.0 if r["res"] == "H" else 0.0
    r["draw"] = 1.0 if r["res"] == "D" else 0.0
    r["share"] = (3.0 * r["home_win"] + r["draw"]) / 3.0
    r["margin"] = float(r["hg"] - r["ag"])

DIVS = ["E0","E1","D1","SP1","I1","F1","N1","P1","T1","SC0","B1"]
SEASONS = [f"{y}-{str(y+1)[2:]}" for y in range(2015, 2025)]

def keep(r):
    return r["div"] in DIVS and r["season"] in SEASONS and r["status"] in ("attended","empty","limited")

rows = [r for r in rows if keep(r)]
print(f"sample: {len(rows)} matches, statuses:",
      {s: sum(1 for r in rows if r['status']==s) for s in ('attended','empty','limited')})

# ---------- group codes ----------
def codes(keyfn):
    m = {}
    out = np.empty(len(rows), dtype=np.int64)
    for i, r in enumerate(rows):
        k = keyfn(r)
        if k not in m: m[k] = len(m)
        out[i] = m[k]
    return out, len(m)

gs_code, n_gs = codes(lambda r: (r["div"], r["season"]))
lg_code, n_lg = codes(lambda r: r["div"])
sn_code, n_sn = codes(lambda r: r["season"])
th_code, n_th = codes(lambda r: r["home"])
ta_code, n_ta = codes(lambda r: r["away"])
size_gs = np.bincount(gs_code)
n_groups_by = {"gs": n_gs, "lg": n_lg, "sn": n_sn, "th": n_th, "ta": n_ta}

def demean_fast(v, group_list):
    v = v.astype(float).copy()
    for _ in range(200):
        delta = 0.0
        for g, n in group_list:
            cnt = np.bincount(g)
            s = np.bincount(g, weights=v)
            m = np.where(cnt > 0, s / np.maximum(cnt, 1), 0.0)
            d = np.abs(m[cnt > 0]).max() if np.any(cnt > 0) else 0.0
            if d > delta: delta = d
            v -= m[g]
        if delta < 1e-10: break
    return v

Y = {k: np.array([r[k] for r in rows]) for k in ("share","home_win","margin")}

def status_dummies(stat_arr):
    return (np.array([1.0 if s == "empty" else 0.0 for s in stat_arr]),
            np.array([1.0 if s == "limited" else 0.0 for s in stat_arr]))

stat_arr = [r["status"] for r in rows]

def run_design(group_list, label, yk="share", subset=None, elo=False, n_perm=500, seed=11):
    idx = subset if subset is not None else np.arange(len(rows))
    y = Y[yk][idx]
    e, l = status_dummies([stat_arr[i] for i in idx])
    groups = [(g[idx], n) for g, n in group_list]
    yr = demean_fast(y, groups)
    er = demean_fast(e, groups)
    lr = demean_fast(l, groups)
    X = np.column_stack([er, lr])
    betas, *_ = np.linalg.lstsq(X, yr, rcond=None)
    resid = yr - X @ betas
    b_empty, b_lim = betas
    # permutation: shuffle status labels within league-season (subset), keep counts
    rng = np.random.default_rng(seed)
    gs_idx = gs_code[idx]
    obs_stat = np.array([stat_arr[i] for i in idx])
    extreme_e = 0; extreme_l = 0
    counts = {s: int((obs_stat == s).sum()) for s in ("attended","empty","limited")}
    for p in range(n_perm):
        perm_stat = obs_stat.copy()
        for k in np.unique(gs_idx):
            ix = np.where(gs_idx == k)[0]
            labs = obs_stat[ix].copy()
            rng.shuffle(labs)
            perm_stat[ix] = labs
        pe, pl = status_dummies(perm_stat)
        per = demean_fast(pe, groups)
        prr = demean_fast(pl, groups)
        Xp = np.column_stack([per, prr])
        bp, *_ = np.linalg.lstsq(Xp, yr, rcond=None)
        if abs(bp[0]) >= abs(b_empty) - 1e-12: extreme_e += 1
        if abs(bp[1]) >= abs(b_lim) - 1e-12: extreme_l += 1
    p_e = (extreme_e + 1) / (n_perm + 1)
    p_l = (extreme_l + 1) / (n_perm + 1)
    print(f"{label} [{yk}] n={len(idx)} empty_beta={b_empty:+.4f} (perm p={p_e:.3f}) "
          f"limited_beta={b_lim:+.4f} (perm p={p_l:.3f})")
    return b_empty, b_lim, p_e, p_l

def subset_by(pred):
    return np.array([i for i, r in enumerate(rows) if pred(r)])

# ---------- R1: within league-season design (mixed-regime league-seasons only) ----------
mixed_ls = set()
by_ls = defaultdict(set)
for i, r in enumerate(rows): by_ls[(r["div"], r["season"])].add(r["status"])
mixed_ls = {k for k, v in by_ls.items() if len(v) >= 2}
sub_r1 = subset_by(lambda r: (r["div"], r["season"]) in mixed_ls)
print(f"\nR1 within-league-season design: {len(mixed_ls)} mixed league-seasons, n={len(sub_r1)}")
run_design([(gs_code, None), (th_code, None), (ta_code, None)], "R1 3-wayFE", subset=sub_r1, n_perm=300)
run_design([(gs_code, None), (th_code, None), (ta_code, None)], "R1 3-wayFE", yk="margin", subset=sub_r1, n_perm=300)
run_design([(gs_code, None)], "R1 lsFE-only", subset=sub_r1, n_perm=300)

# 2019-20 restart only
sub_rs = subset_by(lambda r: r["season"] == "2019-20" and r["status"] in ("attended","empty"))
print(f"\nR1 restricted to 2019-20 restart seasons: n={len(sub_rs)}")
run_design([(gs_code, None), (th_code, None), (ta_code, None)], "R1 restart", subset=sub_rs, n_perm=500)

# 2020-21 only (empty vs limited within league-season)
sub_2122 = subset_by(lambda r: r["season"] in ("2020-21",) and (r["div"], r["season"]) in mixed_ls)
print(f"\nR1 restricted to 2020-21: n={len(sub_2122)}")
run_design([(gs_code, None), (th_code, None), (ta_code, None)], "R1 2020-21", subset=sub_2122, n_perm=500)

# ---------- R2: cross-season design (league + season + team FE), full sample ----------
allidx = np.arange(len(rows))
print(f"\nR2 cross-season design: n={len(allidx)}")
run_design([(lg_code, None), (sn_code, None), (th_code, None), (ta_code, None)],
           "R2 4-wayFE", subset=allidx, n_perm=200)
run_design([(lg_code, None), (sn_code, None), (th_code, None), (ta_code, None)],
           "R2 4-wayFE", yk="margin", subset=allidx, n_perm=200)

# ---------- placebo: fake empty windows in 2015-19 attended matches ----------
print("\nPlacebo: random fake empty windows (56 days) in 2015-19 attended matches")
sub_pl = subset_by(lambda r: r["season"] in ("2015-16","2016-17","2017-18","2018-19") and r["status"] == "attended")
rng = random.Random(3)
# per (div,season) date index for window sampling
dates_by_ls = defaultdict(list)
for i in sub_pl:
    dates_by_ls[(rows[i]["div"], rows[i]["season"])].append(rows[i]["date"])
idx_by_ls = defaultdict(list)
for i in sub_pl:
    idx_by_ls[(rows[i]["div"], rows[i]["season"])].append(i)
placebos = []
for rep in range(200):
    fake = ["attended"] * len(rows)
    for ls, dts in dates_by_ls.items():
        dts_sorted = sorted(dts)
        lo, hi = dts_sorted[0], dts_sorted[-1]
        span = (hi - lo).days - 56
        if span <= 0: continue
        start = lo + datetime.timedelta(days=rng.randint(0, span))
        end = start + datetime.timedelta(days=56)
        for i in idx_by_ls[ls]:
            if start <= rows[i]["date"] <= end:
                fake[i] = "empty"
    fake_e, fake_l = status_dummies(fake)
    sub = sub_pl
    groups = [(g[sub], n) for g, n in [(gs_code, None), (th_code, None), (ta_code, None)]]
    er = demean_fast(fake_e[sub], groups)
    yr = demean_fast(Y["share"][sub], groups)
    X = er[:, None]
    b, *_ = np.linalg.lstsq(X, yr, rcond=None)
    placebos.append(b[0])
placebos = np.array(placebos)
print(f"placebo beta: mean={placebos.mean():+.4f} sd={placebos.std():.4f} "
      f"q95={np.quantile(placebos,0.95):+.4f} q99={np.quantile(placebos,0.99):+.4f} "
      f"min={placebos.min():+.4f} max={placebos.max():+.4f}")

# ---------- D-C fixed: N1 2021-22 lockdown vs 2015-19 baseline ----------
def paired_diff(sel_a, sel_b, label):
    def per_team(sel):
        d = defaultdict(list)
        for i in sel:
            r = rows[i]
            d[r["home"]].append(r["share"])
        return {t: sum(v)/len(v) for t, v in d.items()}, {t: len(v) for t, v in d.items()}
    ma, na = per_team(sel_a); mb, nb = per_team(sel_b)
    diffs = [ma[t] - mb[t] for t in ma if t in mb]
    n = len(diffs)
    mean = sum(diffs)/n
    sd = math.sqrt(sum((x-mean)**2 for x in diffs)/(n-1))
    t = mean / (sd/math.sqrt(n))
    print(f"{label}: teams={n} mean_diff={mean:+.4f} t={t:+.2f}")

print("\nD-C: N1 2021-22 lockdown (empty) vs 2015-19 attended baseline, team-paired")
sel_lock = [i for i, r in enumerate(rows) if r["div"]=="N1" and r["status"]=="empty"
            and datetime.date(2021,11,21) <= r["date"] <= datetime.date(2022,1,16)]
sel_base = [i for i, r in enumerate(rows) if r["div"]=="N1" and r["status"]=="attended"
            and r["season"] in ("2015-16","2016-17","2017-18","2018-19")]
paired_diff(sel_lock, sel_base, f"N1 lockdown n={len(sel_lock)} vs n={len(sel_base)}")

# ---------- substitution-rule contrast ----------
print("\nSubstitution-rule contrast: 2020-21 season deficits vs own 2015-19 baseline (team-paired)")
def season_deficit(div, season, status="empty"):
    sel_a = [i for i, r in enumerate(rows) if r["div"]==div and r["season"]==season and r["status"]==status]
    sel_b = [i for i, r in enumerate(rows) if r["div"]==div and r["status"]=="attended"
             and r["season"] in ("2015-16","2016-17","2017-18","2018-19")]
    if not sel_a: return None, 0
    def per_team(sel):
        d = defaultdict(list)
        for i in sel: d[rows[i]["home"]].append(rows[i]["share"])
        return {t: sum(v)/len(v) for t, v in d.items()}
    ma, mb = per_team(sel_a), per_team(sel_b)
    diffs = [ma[t] - mb[t] for t in ma if t in mb]
    return sum(diffs)/len(diffs), len(diffs)

three_sub, five_sub = [], []
for dv in DIVS:
    d, nt = season_deficit(dv, "2020-21")
    if d is None: continue
    grp = "3-sub" if dv in ("E0","E1") else "5-sub"
    (three_sub if grp=="3-sub" else five_sub).append(d)
    print(f"  {dv} {grp}: {d:+.4f} (teams={nt})")
import statistics as st
print(f"3-sub mean {st.mean(three_sub):+.4f}  5-sub mean {st.mean(five_sub):+.4f}")

print("\nWithin-England contrast (both empty):")
for lbl, dv, sn, stt in [("E0 2019-20 restart (5-sub, empty)","E0","2019-20","empty"),
                         ("E0 2020-21 (3-sub, empty)","E0","2020-21","empty")]:
    d, nt = season_deficit(dv, sn, stt)
    print(f"  {lbl}: {d:+.4f}")
