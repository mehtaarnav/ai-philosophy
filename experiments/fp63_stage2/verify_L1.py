"""Verify L1: R_G(e,f) = Z_H^2 * [mu_H(P) - Cov_mu(1_{u~v}, 1_{x~y})]
where H = G - e - f, mu = weighted forest measure on H,
P = {F forest of H: F contains disjoint paths pairing (v,x),(y,u) or (v,y),(x,u)}.
Also reports sign of Cov and mu(P) across the battery."""
import sys, random
from fractions import Fraction as F
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from engine2 import Graph, forest_ok, R_eval
from scan_named import named_graphs
from twosum2 import rand_conn_graph

def forest_measure_stats(H, w):
    """Return Z, mu(u~v), mu(x~y), mu(u~v & x~y), mu(P) for weighted forests of H,
    where u,v = endpoints of 'e-slot'=(0-based edge ids) via closure below."""
    n, edges = H.n, H.edges
    Z = F(0); n10 = F(0); n01 = F(0); n11 = F(0); n00 = F(0); Pw = F(0)
    m = len(edges)
    for mask in range(1 << m):
        sub = [edges[i] for i in range(m) if mask >> i & 1]
        if not forest_ok(n, sub): continue
        wt = F(1)
        for i in range(m):
            if mask >> i & 1: wt *= w[i]
        Z += wt
        uv = conn(n, sub, uv_pair); xy = conn(n, sub, xy_pair)
        cross = crossing(n, sub)
        if uv and xy: n11 += wt
        elif uv: n10 += wt
        elif xy: n01 += wt
        else:
            n00 += wt
            if cross: Pw += wt
    return Z, n10, n01, n11, n00, Pw

def conn(n, sub, pair):
    u, v = pair
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in sub:
        ra, rb = f(a), f(b)
        if ra != rb: par[ra] = rb
    return f(u) == f(v)

def crossing(n, sub):
    """F contains disjoint paths pairing (v,x)&(y,u) or (v,y)&(x,u)."""
    # enumerate: check if F + [e] + [f] has a cycle through both e and f.
    # Equivalent: exists partition of vertices... do it directly:
    # for each of the two pairings, check disjoint paths via flow-like search.
    for pairing in (((uv_pair[1], xy_pair[0]), (xy_pair[1], uv_pair[0])),
                    ((uv_pair[1], xy_pair[1]), (xy_pair[0], uv_pair[0]))):
        (a1, b1), (a2, b2) = pairing
        if disjoint_paths(n, sub, a1, b1, a2, b2): return True
    return False

def disjoint_paths(n, edges, s1, t1, s2, t2):
    """Vertex-disjoint s1-t1 and s2-t2 paths in graph (n, edges)."""
    # max-flow with vertex splitting, integer capacities
    # nodes: v_in = 2v, v_out = 2v+1; source S=2n, sink T=2n+1
    N = 2 * n + 2; S, T = 2 * n, 2 * n + 1
    cap = {}
    def add(a, b, c):
        cap[(a, b)] = cap.get((a, b), 0) + c
        cap.setdefault((b, a), 0)
    for v in range(n):
        if v in (s1, t1, s2, t2): add(2 * v, 2 * v + 1, 2)
        else: add(2 * v, 2 * v + 1, 1)
    add(S, 2 * s1 + 1, 1); add(S, 2 * s2 + 1, 1)
    add(2 * t1, T, 1); add(2 * t2, T, 1)
    for a, b in edges:
        add(2 * a + 1, 2 * b, 1); add(2 * b + 1, 2 * a, 1)
    flow = 0
    while True:
        # BFS
        par = {S: None}; q = [S]
        while q:
            x = q.pop(0)
            if x == T: break
            for y in range(N):
                if y not in par and cap.get((x, y), 0) > 0:
                    par[y] = x; q.append(y)
        if T not in par: break
        # augment
        v = T; path = []
        while par[v] is not None:
            path.append((par[v], v)); v = par[v]
        f = min(cap[(a, b)] for a, b in path)
        for a, b in path:
            cap[(a, b)] -= f; cap[(b, a)] = cap.get((b, a), 0) + f
        flow += f
    return flow == 2

uv_pair = xy_pair = None

def check(G, ei, fi, w, tag):
    global uv_pair, xy_pair
    n, edges = G.n, G.edges
    uv_pair = edges[ei]; xy_pair = edges[fi]
    H = Graph(n, [e for i, e in enumerate(edges) if i not in (ei, fi)])
    wh = [w[i] for i in range(len(edges)) if i not in (ei, fi)]
    Z, n10, n01, n11, n00, Pw = forest_measure_stats(H, wh)
    mu = lambda x: x / Z
    Cov = (n11 / Z) - (n10 + n11) / Z * (n01 + n11) / Z
    R_direct = R_eval(G, ei, fi, w)
    R_id = Z * Z * (Pw / Z - Cov)
    ok = (R_direct == R_id)
    if not ok or tag == "report":
        print(f"{tag}: R_direct={R_direct} R_id={R_id} ok={ok}  Cov(u~v,x~y)={Cov}  mu(P)={Pw/Z}")
    return ok, Cov, Pw / Z

def main():
    rng = random.Random(31337)
    nok = nbad = 0
    covpos = 0; reports = []
    graphs = named_graphs()
    # exhaustive small + named + random
    cases = []
    for name in ("K5", "K3,3", "Prism", "W5", "Guo17"):
        n, E = graphs[name]
        G = Graph(n, E)
        for _ in range(12):
            ei, fi = rng.sample(range(len(E)), 2)
            w = [F(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(len(E))]
            cases.append((G, ei, fi, w, f"{name} e{ei} f{fi}"))
    for _ in range(40):
        n = rng.randint(4, 6)
        E = rand_conn_graph(n, rng.randint(n, n * (n - 1) // 2), rng)
        G = Graph(n, E)
        ei, fi = rng.sample(range(len(E)), 2)
        w = [F(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(len(E))]
        cases.append((G, ei, fi, w, f"rand{n}"))
    for G, ei, fi, w, tag in cases:
        ok, Cov, muP = check(G, ei, fi, w, "quiet" if True else "report")
        if ok: nok += 1
        else: nbad += 1
        if Cov > 0:
            covpos += 1
            if len(reports) < 8: reports.append((tag, Cov, muP, muP - Cov))
    print(f"L1 identity: {nok} ok, {nbad} bad  (of {len(cases)})")
    print(f"cases with Cov(u~v,x~y) > 0: {covpos}")
    for tag, Cov, muP, d in reports:
        print(f"  {tag}: Cov={Cov}  muP={muP}  muP-Cov={d}")

if __name__ == "__main__":
    main()
