"""Stress test T1: min-degree homogeneous part of R = BC - AD is
coefficientwise nonnegative (and hence pointwise >= 0 at positive weights)."""
import sys, random
from fractions import Fraction as F
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from engine2 import Graph, forest_ok
from scan_named import sectors, leading_coeffs, leading_part, slice_val

def all_graphs(n):
    alledges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    for bits in range(1 << len(alledges)):
        E = [alledges[k] for k in range(len(alledges)) if bits >> k & 1]
        if not E: continue
        yield E

def connected(n, E):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for u, v in E:
        ru, rv = f(u), f(v)
        if ru == rv: continue
        par[ru] = rv
    return len({f(i) for i in range(n)}) == 1

def check_pair(G, ei, fi):
    j, coeffs, mn, vals = leading_part(G, ei, fi, nrand=4, seed=ei * 131 + fi)
    if j is None: return ("zero", None, None)
    negcoeff = coeffs is not None and any(c < 0 for c in coeffs.values())
    if mn < 0: return ("NEG-POINTWISE", j, mn)
    if negcoeff: return ("neg-coeff", j, mn)
    return ("ok", j, mn)

def main():
    rng = random.Random(99)
    # exhaustive n = 3,4,5 connected
    tot = bad = 0
    negdeg_hist = {}
    for n in (3, 4, 5):
        for E in all_graphs(n):
            if not connected(n, E): continue
            G = Graph(n, E)
            m = len(E)
            for ei in range(m):
                for fi in range(ei + 1, m):
                    st, j, mn = check_pair(G, ei, fi)
                    tot += 1
                    negdeg_hist[j] = negdeg_hist.get(j, 0) + 1
                    if st in ("NEG-POINTWISE", "neg-coeff"):
                        bad += 1
                        print(f"!! n={n} E={E} e={ei} f={fi}: {st} j={j} mn={mn}")
        print(f"n={n}: pairs={tot} bad={bad} leading-degree hist={negdeg_hist}")
    # random 6,7-vertex graphs
    for n, mtry in ((6, None), (7, None)):
        cnt = bad = 0
        while cnt < 150:
            m = rng.randint(n, n * (n - 1) // 2)
            alledges = [(i, j) for i in range(n) for j in range(i + 1, n)]
            rng.shuffle(alledges)
            E = alledges[:m]
            if not connected(n, E): continue
            G = Graph(n, E)
            ei, fi = rng.sample(range(m), 2)
            st, j, mn = check_pair(G, ei, fi)
            cnt += 1
            if st in ("NEG-POINTWISE", "neg-coeff"):
                bad += 1
                print(f"!! n={n} E={E} e={ei} f={fi}: {st} j={j} mn={mn}")
        print(f"random n={n}: 150 pairs, bad={bad}")

if __name__ == "__main__":
    main()
