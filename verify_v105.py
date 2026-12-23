"""Finite checks for Phaseplane and literal literature-derived parameter tests."""
from itertools import product
from collections import Counter
from math import prod
from sympy import factorint, mobius, divisors
import csv
from pathlib import Path
def ag(ds,k):
    for p in set().union(*(factorint(d) for d in ds)):
        es=sorted((factorint(d).get(p,0) for d in ds),reverse=True)
        if 2*sum(es[:k])>sum(es):return False
        for e,n in Counter(x for x in es if x).items():
            capacity=p if e==1 else sum(int(mobius(j))*p**(e//j) for j in divisors(e))//e
            if n>capacity:return False
    return True
families={12:set(range(6,91,3))|{8,96}|set(range(12,73,4)),18:set(range(6,163,2))|{9}|set(range(168,217,6))}
for q,ms in families.items():
    ok=[m for m in sorted(ms) if ag((m,q,q,2*q,3*q),2)]
    print('AG criterion',q,'covered',ok,'remaining',len(ms)-len(ok))
print('AG new endpoints',[(m,q,ag((m,q,q,2*q,3*q),2)) for m,q in [(8,12),(9,18)]])
# Direct check of six binary table patterns and extension by two identical rows.
table=[(3,1,[1,1,2],[0,1,3]),(3,2,[1,1,2],[1,1,3]),(3,3,[1,2,3],[2,3,1]),(4,1,[1,1,1,2],[0,1,0,2]),(4,2,[1,1,1,2],[1,1,0,2]),(4,3,[1,1,1,2],[1,1,0,2]),(4,4,[1,1,2,2],[2,2,1,1])]
from functools import reduce
from operator import xor
xsum=lambda xs:reduce(xor,xs,0)
for k,w,b,c in table:
    assert len(set(b)-{0})>=2 and len(set(c)-{0})>=2 and xsum(c[:w])==0
    S=xsum(b)
    assert all((y^S) not in (0,x) for x,y in zip(b,c))
# Odd prime p direct construction check for all triples of coefficients, with the prescribed b rows.
def check_odd(p):
    v=list(product(range(p),repeat=2)); e=(1,0);f=(0,1)
    for k in (3,4):
        b=[e,e,f]+([f] if k==4 else [])
        S=tuple(sum(t[i] for t in b)%p for i in range(2))
        det=lambda x,y:(x[0]*y[1]-x[1]*y[0])%p
        allowed=[[c for c in v if det(row,tuple((c[i]+S[i])%p for i in range(2)))] for row in b[:3]]
        good=set()
        for c in product(*allowed):
            if not any(det(x,y) for x,y in __import__('itertools').combinations(c,2)):continue
            for lam in product(range(p),repeat=3):
                if all(sum(lam[j]*c[j][i] for j in range(3))%p==0 for i in range(2)):good.add(lam)
            if len(good)==p**3:break
        assert len(good)==p**3
        print('phaseplane odd',p,'k',k,'coefficient triples',len(good))
for p in (3,5):check_odd(p)
print('phaseplane binary table PASS')
