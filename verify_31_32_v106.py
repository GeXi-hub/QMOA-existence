"""Independent exact audit: rational spectral refill, prime-layer coverage,
Schmidt bounds and interval arithmetic. Does not numerically instantiate huge Hilbert spaces."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod, ceil
from collections import Counter
from sympy import factorint, divisors, mobius
import random
def lines(p,d):
    return [(0,)*i+(1,)+x for i in range(d) for x in product(range(p),repeat=d-i-1)]
def dot(p,x,y):return sum(a*b for a,b in zip(x,y))%p
def subfamilies(ps):
    return (J for j in range(1,len(ps)+1) for J in combinations(ps,j))
def direction_audit(layers):
    ps=list(layers);A=list(product(*(list(product(range(p),repeat=layers[p])) for p in ps)));M=len(A)
    rng=random.Random(31+M)
    deletions=[set(),set(range(M)),{0},{M-1},set(range(M//2)),set(rng.sample(range(M),M//3))]
    for E in deletions:
        accum=[F(0)]*M;N0=0;directions=0
        for J in subfamilies(ps):
            p0=min(J);P=prod(p for p in J if p!=p0)
            coords=[ps.index(p) for p in J]
            for ns in product(*(lines(p,layers[p]) for p in J)):
                directions+=1
                labels=[tuple(dot(p,n,x[c]) for p,n,c in zip(J,ns,coords)) for x in A]
                hist=Counter(labels[z] for z in E)
                H={t:F(sum(count*prod(p*(u==v)-1 for p,u,v in zip(J,t,l)) for l,count in hist.items()),M) for t in product(*(range(p) for p in J))}
                # independent reconstruction by one calibrated coefficient per nonminimum section.
                for tail in product(*(range(p) for p in J[1:])):
                    h=[H[(j,)+tail]/P for j in range(p0)]
                    assert sum(h)==0 and max(h)-min(h)<=p0
                    b=[(x-min(h))/p0 for x in h]
                    assert all(0<=x<=1 for x in b) and sum(b)==-min(h)
                    for t in range(p0):
                        assert sum(b[j]*(p0*(j==t)-1) for j in range(p0))==h[t]
                N0+=(p0-1)*P
                for i,t in enumerate(labels):accum[i]+=H[t]
        assert accum==[F(int(i in E))-F(len(E),M) for i in range(M)]
        C=prod(F(p,p-1) for p in ps[1:])
        assert N0<=C*(M-1)
    print('exact direction refill:',layers,'M',M,'directions',directions,'N0',N0,'deletions',len(deletions))
for ls in [{2:3},{3:3},{2:3,3:1},{2:2,3:2},{2:2,3:1,5:1}]:direction_audit(ls)
def logceil(p,n):
    d=0;b=1
    while b<n:b*=p;d+=1
    return d
def coverage(k,Q,ss):
    M=prod(ss);s=min(ss);U=Q*Q*s*s//M
    factors=[factorint(d) for d in (Q,*ss)];ps=sorted(set().union(*factors))
    ranges=[]
    for p in ps:
        t=factors[0].get(p,0);es=[f.get(p,0) for f in factors[1:]]
        D=sum(es);lo=D;hi=2*t+2*min(es)-D
        ranges.append(range(lo,hi+1))
    candidates=sorted(prod(p**e for p,e in zip(ps,es)) for es in product(*ranges))
    assert all(M<=m<=U for m in candidates)
    def ag(ds):
        for p in ps:
            es=[factorint(d).get(p,0) for d in ds]
            if 2*sum(sorted(es,reverse=True)[:k])>sum(es):return False
            for e,n in Counter(x for x in es if x).items():
                cap=(p if e==1 else sum(int(mobius(j))*p**(e//j) for j in divisors(e))//e)
                if n>cap:return False
        return True
    def feng20(ds):
        score=F(0)
        for p in ps:
            es=[factorint(d).get(p,0) for d in ds];L=sum(es)
            for T in combinations(range(len(ds)),k):
                power=2*sum(es[i] for i in T)-L-1
                score+=F(p)**power
        return score<1
    ags=[];f20=[]
    for m in candidates:
        ds=[m]+[Q]*k+[Q*s_i for s_i in ss]
        if ag(ds):ags.append(m)
        if feng20(ds):f20.append(m)
    print('COVER',k,Q,ss,M,U,U-M+1,len(candidates),len(ags),len(f20),len(set(ags)|set(f20)))
    return [k,Q,','.join(map(str,ss)),M,U,U-M+1,len(candidates),len(ags),len(f20),len(set(ags)|set(f20)),U-M+1-len(candidates),';'.join(map(str,sorted(set(ags)|set(f20))))]
ex=[(3,5904,(2,2,3)),(3,32,(2,2,2)),(3,64,(2,2,2)),(4,256,(2,2,2,4)),(4,729,(3,3,3,3)),(3,432,(2,2,6))]
r=[coverage(*x) for x in ex]
if __name__=='__main__':
    import csv
    from pathlib import Path
    with (Path(__file__).parent/'coverage-31-32-examples.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(['k','Q','s_i','min_m','max_m','total','prime_layer_balance','rational_AG','Feng20_union_bound','union','excluded_by_prime_layer_balance','m_in_union']);w.writerows(r)
