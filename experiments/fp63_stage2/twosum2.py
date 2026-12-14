"""Workstream A v2: machine verdict on the 2-sum identity, indices fixed."""
import sys, random
from fractions import Fraction
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from engine2 import Graph, cov_sum, forest_ok

def N_of(G, ei, fi, w):
    Z, Ze, Zf, Zef = cov_sum(G, ei, fi, w)
    return Ze * Zf - Z * Zef

def two_sum(G1, G2, gi1, gi2):
    n1, e1 = G1.n, list(G1.edges)
    n2, e2 = G2.n, list(G2.edges)
    u1, v1 = e1[gi1]; u2, v2 = e2[gi2]
    off = n1
    def map2(x):
        if x == u2: return u1
        if x == v2: return v1
        return x + off
    edges, m1, m2 = [], {}, {}
    j = 0
    for i, (a, b) in enumerate(e1):
        if i != gi1:
            edges.append((a, b)); m1[i] = j; j += 1
    for i, (a, b) in enumerate(e2):
        if i != gi2:
            edges.append((map2(a), map2(b))); m2[i] = j; j += 1
    inv1 = {v: k for k, v in m1.items()}
    inv2 = {v: k for k, v in m2.items()}
    return Graph(n1 + n2, edges), m1, m2, inv1, inv2

def rand_conn_graph(nv, ne, rng):
    tree = [(i, rng.randrange(i)) for i in range(1, nv)]
    all_e = [(i, j) for i in range(nv) for j in range(i + 1, nv) if (i, j) not in tree]
    rng.shuffle(all_e)
    edges = tree + all_e[:ne - len(tree)]
    assert forest_ok(nv, tree) and len(edges) == ne
    return edges

def main():
    rng = random.Random(424242)
    trials = 0
    hits = {0: 0, 1: 0, 2: 0}
    distinguishes = 0
    fails = []
    for t in range(200):
        nv1 = rng.randint(3, 4); ne1 = rng.randint(nv1, nv1 * (nv1 - 1) // 2)
        nv2 = rng.randint(3, 4); ne2 = rng.randint(nv2, nv2 * (nv2 - 1) // 2)
        G1 = Graph(nv1, rand_conn_graph(nv1, ne1, rng))
        G2 = Graph(nv2, rand_conn_graph(nv2, ne2, rng))
        gi1 = rng.randrange(len(G1.edges)); gi2 = rng.randrange(len(G2.edges))
        G, m1, m2, inv1, inv2 = two_sum(G1, G2, gi1, gi2)
        cands_e = list(m1); cands_f = list(m2)
        if not cands_e or not cands_f: continue
        ei_G = m1[rng.choice(cands_e)]; fi_G = m2[rng.choice(cands_f)]
        ei1, fi2 = inv1[ei_G], inv2[fi_G]
        wG = [Fraction(rng.randint(1, 7), rng.randint(1, 7)) for _ in range(G.m)]
        lam_g = Fraction(rng.randint(1, 7), rng.randint(1, 7))
        w1 = [lam_g if i == gi1 else wG[m1[i]] for i in range(len(G1.edges))]
        w2 = [lam_g if i == gi2 else wG[m2[i]] for i in range(len(G2.edges))]
        N_G = N_of(G, ei_G, fi_G, wG)
        N1 = N_of(G1, gi1, ei1, w1)
        N2 = N_of(G2, gi2, fi2, w2)
        trials += 1
        ks = [k for k in (0, 1, 2) if N_G * lam_g ** k == N1 * N2]
        for k in ks: hits[k] += 1
        if len(ks) == 1: distinguishes += 1
        if not ks and len(fails) < 3:
            fails.append((G1, G2, gi1, gi2, ei_G, fi_G, N_G, N1, N2, lam_g))
    print(f"trials={trials}  (trials where exactly one k matches: {distinguishes})")
    for k in (0, 1, 2):
        print(f"  N_G * lam_g^{k} == N(g,e;G1)*N(g,f;G2) : {hits[k]}/{trials}")
    for G1, G2, gi1, gi2, ei_G, fi_G, N_G, N1, N2, lam_g in fails:
        print("FAIL:", G1, "||", G2, "| g:", gi1, gi2, "| e,f:", ei_G, fi_G,
              "| N_G:", N_G, "| N1:", N1, "| N2:", N2, "| lam_g:", lam_g)

if __name__ == "__main__":
    main()
