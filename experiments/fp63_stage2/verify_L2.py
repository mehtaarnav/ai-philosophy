"""L2: for every forest F' of H with u~v and x~y in F':
   either F' contains a crossing configuration (disjoint paths pairing
   (v,x)&(y,u) or (v,y)&(x,u)), or F' splits into disjoint edge sets
   F1 (u~v, x!~y) and F2 = F'-F1 (u!~v, x~y)."""
import sys, random
from fractions import Fraction as F
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from engine2 import Graph, forest_ok
from scan_named import named_graphs
from twosum2 import rand_conn_graph

def conn(par_comps, a, b):
    return par_comps[a] == par_comps[b]

def comps(n, sub):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in sub:
        ra, rb = f(a), f(b)
        if ra != rb: par[ra] = rb
    return [f(i) for i in range(n)]

def has_crossing(n, sub, uv, xy):
    u, v = uv; x, y = xy
    # disjoint paths (v,x)&(y,u) or (v,y)&(x,u): brute force over subsets is
    # too slow; use recursive search: try each edge subset? Use the direct
    # definition: exists F'' subset of sub with F''+{e,f} cyclic through both.
    # Equivalent: exists partition of sub's relevant... do exhaustive small:
    # sub is a forest with <= ~10 edges here, enumerate subsets.
    m = len(sub)
    for bits in range(1 << m):
        F2 = [sub[k] for k in range(m) if bits >> k & 1]
        rest = [sub[k] for k in range(m) if not (bits >> k & 1)]
        # F2 + {e,f} must be cyclic, with e and f both needed (no u~v, no x~y in F2)
        if forest_ok(n, F2 + [uv, xy]): continue
        c = comps(n, F2)
        if c[u] == c[v] or c[x] == c[y]: continue
        # F2 + e + f cyclic with u!~v, x!~y in F2  => cycle uses both => crossing
        return True
    return False

def has_partition(n, sub, uv, xy):
    u, v = uv; x, y = xy
    m = len(sub)
    for bits in range(1 << m):
        F1 = [sub[k] for k in range(m) if bits >> k & 1]
        F2 = [sub[k] for k in range(m) if not (bits >> k & 1)]
        c1 = comps(n, F1); c2 = comps(n, F2)
        if c1[u] == c1[v] and c1[x] != c1[y] and c2[x] == c2[y] and c2[u] != c2[v]:
            return True
    return False

def check_graph(G, ei, fi):
    n, edges = G.n, G.edges
    uv, xy = edges[ei], edges[fi]
    hidx = [i for i in range(len(edges)) if i not in (ei, fi)]
    H = [edges[i] for i in hidx]
    m = len(H)
    bad = 0
    for mask in range(1 << m):
        sub = [H[k] for k in range(m) if mask >> k & 1]
        if not forest_ok(n, sub): continue
        c = comps(n, sub)
        if c[uv[0]] == c[uv[1]] and c[xy[0]] == c[xy[1]]:
            if not has_crossing(n, sub, uv, xy) and not has_partition(n, sub, uv, xy):
                bad += 1
                if bad <= 2: print("   L2 FAIL: F' =", sub, "uv,xy =", uv, xy)
    return bad

def main():
    rng = random.Random(5)
    tot_bad = 0
    graphs = named_graphs()
    for name in ("K5", "K3,3", "Prism", "W5", "W6", "Guo17"):
        n, E = graphs[name]; G = Graph(n, E)
        b = 0
        for ei in range(len(E)):
            for fi in range(ei + 1, len(E)):
                b += check_graph(G, ei, fi)
        print(f"{name}: L2 violations = {b}")
        tot_bad += b
    for n in (5, 6, 7):
        b = 0; cnt = 0
        while cnt < 25:
            E = rand_conn_graph(n, rng.randint(n, n * (n - 1) // 2), rng)
            G = Graph(n, E); cnt += 1
            ei, fi = rng.sample(range(len(E)), 2)
            b += check_graph(G, ei, fi)
        print(f"random n={n} (25 graphs, all pairs): L2 violations = {b}")
        tot_bad += b
    print(f"TOTAL L2 violations: {tot_bad}")

if __name__ == "__main__":
    main()
