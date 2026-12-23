"""Exact independent image/kernel checks on the legacy witnesses; no float math."""
from itertools import combinations, product
from math import gcd
from verify_legacy7 import A6,A10,At,b6,b10,vec,Bstar,G,h,mul,powf,sumf
for q,A,B,uniform in [(6,A6,list(map(vec,b6)),True),(10,A10,list(map(vec,b10)),True),(6,At,Bstar,False)]:
    total=0
    for T in combinations(range(6),2):
        J=[j for j in range(6) if j not in T]
        image={tuple(sum(A[j][t]*u[i] for i,t in enumerate(T))%q for j in J) for u in product(range(q),repeat=2)}
        for b,c in combinations(B,2):
            assert tuple((b[j]-c[j])%q for j in J) not in image
            total+=1
    if uniform:
        for U in combinations(range(6),3):
            J=[j for j in range(6) if j not in U]
            assert len({tuple(sum(A[j][t]*u[i] for i,t in enumerate(U))%q for j in J) for u in product(range(q),repeat=3)})==q**3
    print(q,len(B),total,'direct image exclusions; kernel checks PASS')
# S basis follows u0 = alpha^2 u1 + alpha^3 u2 in characteristic two.
S=[tuple(sumf(mul(u[i],G[i][j]) for i in range(3)) for j in range(6)) for u in [(h[1],1,0),(h[2],0,1)]]
def herm(v,w):return sumf(mul(x,powf(y,4)) for x,y in zip(v,w))
ct=0
for k in (1,2):
    for T in combinations(range(6),k):
        for e in product(range(1,16),repeat=k):
            v=[0]*6
            for t,a in zip(T,e):v[t]=a
            assert any(herm(v,w) for w in S)
            ct+=1
print(ct,'nonzero weight <=2 errors excluded from Hermitian dual of S')
# Restricted independent prime-layer method (all layers are pure states).
assert 4*(1+6*3)>2**6
for q,ms in [(6,list(range(2,25))+[27]),(10,range(2,66))]:
    eligible=[m for m in ms if q*q%m==0 and m%2]
    assert eligible==([3,9] if q==6 else [5,25])
    print(q,'only possible product-layer first dimensions:',eligible)
