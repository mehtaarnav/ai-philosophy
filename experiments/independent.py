"""Independent exact finite checks. Reconstructed; not original session code."""
from fractions import Fraction as F
from itertools import product, combinations
from functools import cache
from math import comb
import json
from pathlib import Path

def compositions(n, k, minimum=0):
    if k == 1:
        if n >= minimum:
            yield (n,)
        return
    for i in range(minimum, n-minimum*(k-1)+1):
        for tail in compositions(n-i, k-1, minimum):
            yield (i,)+tail

def parity(x):
    return x.bit_count() % 2

def parity_risk():
    count=0
    ratios=[]
    for c in compositions(6,4):
        R=1-F(max(c),6)
        if not R:
            continue
        D=sum(F(min(sum(c[x] for x in range(4) if parity(a&x)),
                    sum(c[x] for x in range(4) if not parity(a&x))),24)
              for a in range(4))
        assert F(3,8)*R <= D <= R/2
        ratios.append(D/R)
        count+=1
    assert min(ratios)==F(3,8) and max(ratios)==F(1,2)
    return dict(cases=count,minimum=str(min(ratios)),maximum=str(max(ratios)))

def full_parity_samples():
    checked=0
    for n in range(1,4):
        candidates=range(1,2**n)
        for t in range(1,4):
            bad=[0]*(2**n-1)
            for rows in product(range(2**n),repeat=t):
                labels=[tuple(parity(a&y) for y in rows) for a in candidates]
                for j,z in enumerate(labels):
                    bad[j]+=labels.count(z)>1
                checked+=1
            assert all(F(b,2**(n*t))<=F(2**n-2,2**t) for b in bad)
    return dict(sample_matrices=checked,scope="full samples only; not information-theoretic archive lower bound")

def tv_partition():
    checked=0
    unbalanced=[]
    for N in range(2,9):
        for M in range(2,min(N,3)+1):
            for s in range(1,N//2+1):
                scores={}
                for c in compositions(N,M,1):
                    if tuple(sorted(c))!=c:
                        continue
                    bins=tuple(j for j,z in enumerate(c) for _ in range(z))
                    total=0
                    for plus in combinations(range(N),s):
                        remain=[i for i in range(N) if i not in plus]
                        for minus in combinations(remain,s):
                            total+=sum(abs(sum(bins[x]==j for x in plus)-
                                           sum(bins[x]==j for x in minus)) for j in range(M))
                    den=2*s*comb(N,s)*comb(N-s,s)
                    direct=F(total,den)
                    weighted=0
                    for a in compositions(s,M):
                        for b in compositions(s,M):
                            if any(x+y>z for x,y,z in zip(a,b,c)):
                                continue
                            ways=1
                            for x,y,z in zip(a,b,c):
                                ways*=comb(z,x)*comb(z-x,y)
                            weighted+=ways*sum(abs(x-y) for x,y in zip(a,b))
                    assert direct==F(weighted,den)
                    scores[c]=direct
                    checked+=1
                q,r=divmod(N,M)
                bal=tuple([q]*(M-r)+[q+1]*r)
                best=max(scores.values())
                if best>scores[bal]:
                    unbalanced.append(dict(N=N,M=M,s=s,balanced=str(scores[bal]),best=str(best),
                                           optimizers=[list(k) for k,v in scores.items() if v==best]))
    return dict(partition_cases=checked,unbalanced_strict_examples=unbalanced)

def measurement_ratio():
    checked=0
    for N in range(2,13):
        for M in range(1,N+1):
            p=F(M,N)
            K=[[p if x==y else (1-p)/(N-1) for y in range(N)] for x in range(N)]
            score=max(sum(max(K[x][y] for x in subset) for y in range(N))/N
                      for subset in combinations(range(N),M))
            ratio=score/F(M,N)
            assert ratio==F(N-1+(M-1)**2,M*(N-1))
            checked+=1
    return dict(cases=checked,scope="symmetric tight example at limiting tie; not a universal lower-bound proof")

def adaptive_reference(s,t):
    worlds=list(product(range(2),range(2**s)))
    n=len(worlds)
    allbits=(1<<n)-1
    c0=sum(1<<i for i,(c,q) in enumerate(worlds) if c==0)
    c1=allbits^c0
    masks=[sum(1<<i for i,(c,q) in enumerate(worlds) if c^parity(l&q))
           for l in range(1,2**s)]
    @cache
    def can(state,depth):
        alive=state[-1]
        if not (alive&c0 and alive&c1):
            return True
        if not depth:
            return False
        for m in masks:
            def update(pred):
                return tuple((x&pred)|((state[j-1]& (allbits^pred)) if j else 0)
                             for j,x in enumerate(state))
            yes,no=update(m),update(allbits^m)
            if yes==state or no==state:
                continue
            if can(yes,depth-1) and can(no,depth-1):
                return True
        return False
    for d in range(4*t+4):
        if can((allbits,)*(t+1),d):
            return dict(s=s,t=t,minimum=d,cache_states=can.cache_info().currsize)
    raise AssertionError((s,t))

def bootstrap(A,r,K,d):
    seqs=list(product(range(A),repeat=r))
    worlds=[(x,i) for x in seqs for i in range(K)]
    N=len(worlds)
    full=(1<<N)-1
    qs=set()
    groups=[]
    for p in seqs:
        m=sum(1<<j for j,(x,i) in enumerate(worlds) if x==p)
        groups.append(m)
        qs.add(m)
    for depth in range(d,r+1):
        for p in product(range(A),repeat=depth):
            for k in range(K):
                qs.add(sum(1<<j for j,(x,i) in enumerate(worlds) if x[:depth]==p and i==k))
    queries=sorted(qs)
    @cache
    def rec(mask):
        if any(mask&~g==0 for g in groups):
            return 0,F(0)
        best_w=N+1
        best_e=F(N+1)
        for q in queries:
            yes,no=mask&q,mask&~q
            if not yes or not no:
                continue
            wy,ey=rec(yes)
            wn,en=rec(no)
            best_w=min(best_w,1+max(wy,wn))
            best_e=min(best_e,1+(yes.bit_count()*ey+no.bit_count()*en)/mask.bit_count())
        return best_w,best_e
    w,e=rec(full)
    return dict(A=A,r=r,K=K,d=d,worst=w,mean=str(e),states=rec.cache_info().currsize)

def main():
    output={
      "phase_IV":parity_risk(),
      "phase_V":full_parity_samples(),
      "phase_VIII":tv_partition(),
      "phase_IX":measurement_ratio(),
      "phase_XV_adaptive":[adaptive_reference(s,t) for s,t in [(2,0),(2,1),(2,2),(3,0),(3,1)]],
      "phase_XVIII":[bootstrap(*p) for p in [(2,2,1,1),(2,2,2,1),(2,2,3,1),
          (2,3,1,1),(2,3,2,1),(2,3,2,2),(3,2,1,1)]]
    }
    assert [x["minimum"] for x in output["phase_XV_adaptive"]]==[3,7,11,3,7]
    expected=[(2,F(2)),(3,F(9,4)),(3,F(9,4)),(3,F(3)),(5,F(31,8)),(7,F(35,8)),(4,F(10,3))]
    assert [(x["worst"],F(x["mean"])) for x in output["phase_XVIII"]]==expected,output["phase_XVIII"]
    root=Path(__file__).resolve().parents[1]
    (root/"data"/"independent-results.json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))
    print("Independent exact Python checks passed.")

if __name__=="__main__":
    main()
