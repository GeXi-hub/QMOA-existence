from math import gcd,lcm,prod
from itertools import combinations
from sympy import factorint
from functools import lru_cache
@lru_cache(None)
def F(d):return factorint(d)
def ir(d):
 p=[d[i]*d[j] for i,j in combinations(range(len(d)),2)]
 return lcm(*p),prod(d)//max(p)
def layer(d):
 ps=set().union(*(F(x) for x in d))
 return all(2*sum(sorted([F(x).get(p,0) for x in d],reverse=True)[:2])<=sum(F(x).get(p,0) for x in d) for p in ps)
assert ir((3,3,4,4,4))==(144,36) and not layer((3,3,4,4,4))
for s in range(2,301):
 d=(2,6*s,6*s,8*s,9*s)
 assert not layer(d) and ir(d)[0]>=432*s*s and ir(d)[1]==72*s*s
 if s%2: assert not layer((2,s,s,s,2*s)) and ir((2,s,s,s,2*s))[0]>ir((2,s,s,s,2*s))[1]
for q in range(4,501):
 d=(2,q-1,q,q,q)
 assert not layer(d) and ir(d)[0]>=q*q*(q-1) and ir(d)[1]==2*q*(q-1)
count=0
for a in range(2,9):
 for b in range(a,41):
  for q in range(b,61):
   g=gcd(b,q)
   if b*b+q*q-a*b*q>g*g:continue
   count+=1
   if a==2: assert q-b in (0,g)
   if q%b==0: assert q//b<=a
print('004 range arithmetic:',count,'finite triples; 017,020,021 same-scale IrMOA and prime-layer obstructions PASS')
count=0
for a in range(2,6):
 for h in range(1,4):
  for Q in range(3,31):
   if a**3*h*h>a*Q*Q:continue
   t=u=2;s=a*a*h;S=t*s*u
   for m in range(a**3*h*h,a*Q*Q+1,a):
    d=(m,a*Q*t,Q*s,Q*u,Q*S)
    if layer(d):assert m%(a**3*h*h)==0 and (a*Q*Q)%m==0
    count+=1
print('035 necessary divisibility: ',count,'finite parameter cases PASS')
