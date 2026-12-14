"""Final T1 stress: dense 8-vertex graphs, all pairs, leading-part sign + coefficients."""
import sys, random
from fractions import Fraction as F
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from engine2 import Graph, forest_ok
from scan_named import sectors, leading_part

rng = random.Random(20260717)
bad = 0; done = 0
while done < 20:
    n = 8
    alledges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    rng.shuffle(alledges)
    tree = [(i, rng.randrange(i)) for i in range(1, n)]
    rest = [e for e in alledges if e not in tree]
    E = tree + rest[:rng.randint(4, 7)]   # 11..14 edges -> H <= 12
    if len(E) > 14: continue
    G = Graph(n, E)
    m = len(E)
    gbad = 0
    for ei in range(m):
        for fi in range(ei + 1, m):
            j, coeffs, mn, vals = leading_part(G, ei, fi, nrand=4, seed=ei * 17 + fi)
            done += 1
            if j is not None and (mn < 0 or any(c < 0 for c in coeffs.values())):
                gbad += 1; bad += 1
                print(f"!! E={E} e={ei} f={fi}: j={j} mn={mn} negcoeff={any(c<0 for c in coeffs.values())}")
    print(f"graph {done}: {len(E)} edges, pairs checked, violations so far {bad}")
print(f"TOTAL: {done} pairs, violations = {bad}")
