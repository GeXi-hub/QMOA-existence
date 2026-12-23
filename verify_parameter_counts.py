"""Exact combinatorial/arithmetic checks of already-stated ranges. Not proof verification."""
from math import comb
from collections import Counter
from functools import lru_cache
from itertools import product
def mu(n):
    a=n; count=0; p=2
    while p*p<=a:
        if a%p==0:
            a//=p; count+=1
            if a%p==0: return 0
        p+=1
    if a>1:count+=1
    return (-1)**count
def places(p,j):
    if j==1:return p # p+1 rational places, reserve one
    return sum(mu(d)*p**(j//d) for d in range(1,j+1) if j%d==0)//j
def ag_ok(p,exps,k):
    exps=[x for x in exps if x]
    return 2*sum(sorted(exps,reverse=True)[:k])<=sum(exps) and all(c<=places(p,j) for j,c in Counter(exps).items())
# Paper I, two finite tables
A=set(range(6,91,3))|{8,96}|set(range(12,73,4))
B=set(range(6,163,2))|{9}|set(range(168,217,6))
assert (len(A),len(B))==(41,89)
# Paper III, Q=16, 93-parameter theorem
h=[0,7,3,7,1,7,3,7]
M={8*(hi+j+1)-r for r,hi in enumerate(h) for j in range(16-hi)}
assert M=={8,12,16,20,24}|set(range(26,55,2))|set(range(56,129))
assert len(M)==93 and len(set(range(8,129))-M)==28
known={2**a for a in range(1,8) if ag_ok(2,[a,4,4,4,5,5,5],3)}
assert known=={8,32,64,128} and known<=M
assert len(M-known)==89
# Two examples of AG coverage from source; check membership independently of theoretical code lemma.
v=[(a,b,c) for a,b,c in product(range(3),repeat=3) if a+b+c and all(ag_ok(p,[e,1,1,1,1],2) for p,e in zip([5,7,11],[a,b,c]))]
assert len(v)==26
assert [j for j in range(1,7) if ag_ok(3,[j,2,2,2,3,3,3,3],3)]==[1,3,4,5,6]
# Odd binary lengths vs known lower bounds
def K(n):return 2**(n-2)-comb(n-1,(n-1)//2)//2
def L(n):return {5:6,7:24,9:100}.get(n,13*2**(n-6) if n>=11 else 0)
bounds={5:6,7:22,9:100,11:408,13:K(13),15:K(15),17:K(17)}
expected={7:2,11:8,13:78,15:180,17:291}
assert {n:L(n)-b for n,b in bounds.items() if L(n)>b}==expected
# K_n>L_n for all odd n>=19 follows from decrease of central binomial probability, checked base exactly
assert 16*comb(18,9)<3*4**9
# Test source table of 2×2 minors for cycle and wheel on finite n; general proof is in source.
from itertools import combinations
def has_minor(n,edges):
    G=[[int(tuple(sorted((i,j))) in edges) for j in range(n)] for i in range(n)]
    for a,b in combinations(range(n),2):
        other=[i for i in range(n) if i not in (a,b)]
        assert any(abs(G[a][i]*G[b][j]-G[a][j]*G[b][i])==1 for i,j in combinations(other,2))
for n in range(5,31):
    has_minor(n,{tuple(sorted((i,(i+1)%n))) for i in range(n)})
    if n>=6:
        has_minor(n,{(0,i) for i in range(1,n)}|{tuple(sorted((i,1+i%(n-1)))) for i in range(1,n)})
print("PASS: Q=12/18 counts 41/89; Q=16 93 parameters, four AG-covered, 89 remaining relative to this method; 28 not covered by this corollary.")
print("PASS: AG example 26 and 5; odd binary residual counts",expected,"; graph minors for 5≤n≤30.")
