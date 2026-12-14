"""Exact forest-sector engine v2 for Frontier Problem 63.
A,B,C,D are multi-affine polynomials in z = (z_g)_{g in E(H)} (dict mask->coeff).
R = B*C - A*D is an ORDINARY product: exponent vectors in {0,1,2}^m, base-4 encoded.
Cross-check invariant: eval_poly(R, w) == R_eval(G, ei, fi, w) exactly.
"""
from fractions import Fraction
import random

def forest_ok(n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv: return False
        parent[ru] = rv
    return True

class Graph:
    def __init__(self, n, edges):
        self.n = n; self.edges = list(edges); self.m = len(self.edges)
    def __repr__(self):
        return f"G({self.n}V,{self.m}E:{self.edges})"

def sectors_poly(G, ei, fi):
    n, edges = G.n, G.edges
    hidx = [i for i in range(len(edges)) if i not in (ei, fi)]
    H = [edges[i] for i in hidx]
    A, B, C, D = {}, {}, {}, {}
    for mask in range(1 << len(H)):
        sub = [H[j] for j in range(len(H)) if mask >> j & 1]
        base = forest_ok(n, sub)
        if not base: continue
        A[mask] = 1
        if forest_ok(n, sub + [edges[ei]]): B[mask] = 1
        if forest_ok(n, sub + [edges[fi]]): C[mask] = 1
        if forest_ok(n, sub + [edges[ei], edges[fi]]): D[mask] = 1
    return A, B, C, D, hidx

def ord_mul(P, Q, m):
    """Ordinary product of multi-affine polys; base-4 encoded exponent vector keys."""
    R = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            k = 0
            t = m1 | m2; pos = 0
            while t:
                if t & 1: k += (2 if (m1 >> pos) & 1 and (m2 >> pos) & 1 else 1) * (4 ** pos)
                t >>= 1; pos += 1
            R[k] = R.get(k, 0) + c1 * c2
    return R

def poly_sub(P, Q):
    R = dict(P)
    for k, c in Q.items():
        R[k] = R.get(k, 0) - c
        if R[k] == 0: del R[k]
    return R

def R_poly(G, ei, fi):
    A, B, C, D, hidx = sectors_poly(G, ei, fi)
    m = len(hidx)
    return poly_sub(ord_mul(B, C, m), ord_mul(A, D, m)), hidx

def eval_poly_base3(P, w, hidx):
    t = Fraction(0) if isinstance(w[0], Fraction) else 0.0
    for k, c in P.items():
        term = c
        kk = k; j = 0
        while kk:
            d = kk % 4
            if d: term *= w[hidx[j]] ** d
            kk //= 4; j += 1
        t += term
    return t

def sectors_eval(G, ei, fi, w):
    n, edges = G.n, G.edges
    hidx = [i for i in range(len(edges)) if i not in (ei, fi)]
    ZA = ZB = ZC = ZD = Fraction(0) if isinstance(w[0], Fraction) else 0.0
    for mask in range(1 << len(hidx)):
        sub = [edges[hidx[j]] for j in range(len(hidx)) if mask >> j & 1]
        wt = Fraction(1) if isinstance(w[0], Fraction) else 1.0
        for j in range(len(hidx)):
            if mask >> j & 1: wt *= w[hidx[j]]
        if not forest_ok(n, sub): continue
        ZA += wt
        if forest_ok(n, sub + [edges[ei]]): ZB += wt
        if forest_ok(n, sub + [edges[fi]]): ZC += wt
        if forest_ok(n, sub + [edges[ei], edges[fi]]): ZD += wt
    return ZA, ZB, ZC, ZD

def R_eval(G, ei, fi, w):
    A, B, C, D = sectors_eval(G, ei, fi, w)
    return B * C - A * D

def cov_sum(G, ei, fi, w):
    n, edges = G.n, G.edges
    Z = Ze = Zf = Zef = Fraction(0) if isinstance(w[0], Fraction) else 0.0
    for mask in range(1 << len(edges)):
        sub = [edges[i] for i in range(len(edges)) if mask >> i & 1]
        if not forest_ok(n, sub): continue
        wt = Fraction(1) if isinstance(w[0], Fraction) else 1.0
        for i in range(len(edges)):
            if mask >> i & 1: wt *= w[i]
        Z += wt
        if mask >> ei & 1: Ze += wt
        if mask >> fi & 1: Zf += wt
        if (mask >> ei & 1) and (mask >> fi & 1): Zef += wt
    return Z, Ze, Zf, Zef
