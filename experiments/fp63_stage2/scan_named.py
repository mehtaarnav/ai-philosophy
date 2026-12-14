"""Workstreams B & C for Frontier Problem 63.

(B) Homogeneous fugacity: R(lambda) = B(lambda)C(lambda) - A(lambda)D(lambda)
    from sector counts by forest size. Question: sign change on lambda > 0?
    (Yes => Kahn's conjecture false => Problem 63 resolved negatively.)

(C) Small-fugacity leading term: min-degree homogeneous part of multivariate R.
    Question: can it be pointwise negative at positive weights?
    (Yes => R < 0 for small lambda => counterexample. No => small-fugacity
    exclusion theorem candidate complementing CR's large-fugacity theorem.)
Exact integer/Fraction arithmetic throughout.
"""
import sys, random, itertools
from fractions import Fraction as F
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from engine2 import Graph, forest_ok

def sectors(G, ei, fi):
    n, edges = G.n, G.edges
    hidx = [i for i in range(len(edges)) if i not in (ei, fi)]
    H = [edges[i] for i in hidx]
    A, B, C, D = {}, {}, {}, {}   # popcount -> set of masks
    for mask in range(1 << len(H)):
        sub = [H[j] for j in range(len(H)) if mask >> j & 1]
        if not forest_ok(n, sub): continue
        A.setdefault(bin(mask).count("1"), set()).add(mask)
        if forest_ok(n, sub + [edges[ei]]): B.setdefault(bin(mask).count("1"), set()).add(mask)
        if forest_ok(n, sub + [edges[fi]]): C.setdefault(bin(mask).count("1"), set()).add(mask)
        if forest_ok(n, sub + [edges[ei], edges[fi]]): D.setdefault(bin(mask).count("1"), set()).add(mask)
    return A, B, C, D, hidx

def slice_val(slice_set, w, hidx):
    tot = F(0)
    for mask in slice_set:
        t = F(1)
        for j in range(len(hidx)):
            if mask >> j & 1: t *= w[hidx[j]]
        tot += t
    return tot

def R_lambda_coeffs(A, B, C, D):
    def poly(P):
        mx = max(P) if P else 0
        return [len(P.get(k, ())) for k in range(mx + 1)]
    def mul(p, q):
        r = [0] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                r[i + j] += a * b
        return r
    bc = mul(poly(B), poly(C)); ad = mul(poly(A), poly(D))
    n = max(len(bc), len(ad))
    bc += [0] * (n - len(bc)); ad += [0] * (n - len(ad))
    return [x - y for x, y in zip(bc, ad)]

def leading_coeffs(A, B, C, D, j, hidx, m):
    def hommul(P, Q, j):
        out = {}
        for p in range(j + 1):
            Sp, Sq = P.get(p, set()), Q.get(j - p, set())
            if not Sp or not Sq: continue
            if len(Sp) * len(Sq) > 4_000_000: return None
            for m1 in Sp:
                for m2 in Sq:
                    k = 0
                    tt = m1 | m2; pos = 0
                    while tt:
                        if tt & 1:
                            k += (2 if (m1 >> pos) & 1 and (m2 >> pos) & 1 else 1) * (4 ** pos)
                        tt >>= 1; pos += 1
                    out[k] = out.get(k, 0) + 1
        return out
    bc = hommul(B, C, j)
    if bc is None: return None
    ad = hommul(A, D, j)
    if ad is None: return None
    out = dict(bc)
    for k, c in ad.items():
        out[k] = out.get(k, 0) - c
        if out[k] == 0: del out[k]
    return out

def leading_part(G, ei, fi, nrand=6, seed=1):
    A, B, C, D, hidx = sectors(G, ei, fi)
    m = len(hidx)
    rng = random.Random(seed)
    for j in range(0, m + 2):
        vals = []
        for _ in range(nrand):
            w = [F(rng.randint(1, 9)) for _ in range(G.m)]
            bc = sum(slice_val(B.get(p, set()), w, hidx) * slice_val(C.get(j - p, set()), w, hidx)
                     for p in range(j + 1))
            ad = sum(slice_val(A.get(p, set()), w, hidx) * slice_val(D.get(j - p, set()), w, hidx)
                     for p in range(j + 1))
            vals.append(bc - ad)
        if any(v != 0 for v in vals):
            mn = min(vals)
            coeffs = leading_coeffs(A, B, C, D, j, hidx, m)
            return j, coeffs, mn, vals
    return None, None, None, None

def named_graphs():
    G = {}
    G["K5"] = (5, [(i, j) for i in range(5) for j in range(i + 1, 5)])
    G["K6"] = (6, [(i, j) for i in range(6) for j in range(i + 1, 6)])
    G["K3,3"] = (6, [(i, j) for i in range(3) for j in range(3, 6)])
    G["K4,4"] = (8, [(i, j) for i in range(4) for j in range(4, 8)])
    pet = []
    for i in range(5): pet.append((i, (i + 1) % 5))
    for i in range(5): pet.append((i, i + 5))
    for i in range(5): pet.append((i + 5, 5 + (2 * i + 1) % 5))
    G["Petersen"] = (10, pet)
    G["Prism"] = (6, [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)])
    G["Cube"] = (8, [(0,1),(1,3),(3,2),(2,0),(4,5),(5,7),(7,6),(6,4),(0,4),(1,5),(2,6),(3,7)])
    for k in (4, 5, 6):
        E = [(i, (i + 1) % k) for i in range(k)] + [(k, i) for i in range(k)]
        G[f"W{k+1}"] = (k + 1, E)
    E = [(i, 3 + j) for i in range(3) for j in range(3)]
    E += [(6, 0), (6, 1), (6, 2), (7, 3), (7, 4), (7, 5)]
    E += [(0, 1), (6, 7)]
    G["Guo17"] = (8, E)
    return G

def main():
    graphs = named_graphs()
    print("=== (B) homogeneous R(lambda) + (C) leading part, named graphs ===")
    for name, (n, E) in graphs.items():
        G = Graph(n, E)
        m = len(E)
        any_flag = False
        for ei in range(m):
            for fi in range(ei + 1, m):
                A, B, C, D, hidx = sectors(G, ei, fi)
                lam = R_lambda_coeffs(A, B, C, D)
                negc = [k for k, c in enumerate(lam) if c < 0]
                def Rat(l):
                    tot = F(0)
                    for k in range(len(lam) - 1, -1, -1):
                        tot = tot * l + lam[k]
                    return tot
                signchange = False
                l = F(1, 10**6)
                while l <= 10**6:
                    if Rat(l) < 0: signchange = True; break
                    l = l * 2 if l < 1 else l * F(11, 10)
                j, coeffs, mn, vals = leading_part(G, ei, fi, seed=ei * 100 + fi)
                neg_lead = coeffs is not None and any(c < 0 for c in coeffs.values())
                if signchange or (mn is not None and mn < 0):
                    any_flag = True
                    print(f"  !! {name} e={ei} f={fi}: signchange={signchange} negcoeffs(deg)={negc[:6]} lead j={j} negleadcoeff={neg_lead} minleadval={mn}")
        if not any_flag:
            print(f"  {name}: all pairs clean (no sign change in R(lambda); leading part >= 0)")

if __name__ == "__main__":
    main()
