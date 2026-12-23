from itertools import combinations
from fractions import Fraction
from math import lcm,gcd
from collections import Counter
from functools import lru_cache
from sympy import factorint
# Exact algebraic identities: exponent histograms, no tolerance.
for n in range(1,101):
 for h in range(1,n):
  assert (n+n%2)%2==0
  assert Counter((2*h*j)%(2*n) for j in range(n))==Counter({x:n//(n//gcd(n,h)) for x in range(0,2*n,2*gcd(n,h))})
  # a complete nontrivial subgroup character sums to zero
  assert n//gcd(n,h)>1
print('CAZAC: exact subgroup histogram for n<=100, every nonzero shift')
r=[(1,0),(0,1),(-1,1),(0,0)]
for i,j in combinations(range(4),2):
 k,l=set(range(4))-{i,j}
 c=sum((r[i][a]-r[j][a])*(r[k][a]-r[l][a]) for a in range(2))
 assert abs(c) in (1,2)
G=[[0,1,0,1],[1,0,1,0],[0,1,0,-1],[1,0,-1,0]]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
for i,j in combinations(range(4),2):
 k,l=set(range(4))-{i,j}
 assert abs(det((G[i][k],G[j][k]),(G[i][l],G[j][l]))) in (1,2)
for i in range(4):
 e=[int(i==j) for j in range(4)]; col=[G[j][i] for j in range(4)]
 for s in (-1,1):
  f=lambda a:(a[0]+s*a[1],a[2]+s*a[3])
  assert abs(det(f(e),f(col)))==1
print('both graph families: 6 fibre slopes, 6 cuts and 8 error-space determinants exact')
@lru_cache(None)
def layer(d):
 return max([2]+[a for a in range(2,d+1) if a*a<=d and d%a==0])
@lru_cache(None)
def L(d):
 return max([layer(d)]+[min(L(a),L(d-a)) for a in range(4,d-3)])
for d in range(4,401):
 for r0 in range(2,16):
  if d>=3*r0*r0+r0-1:assert L(d)>=r0
print('L* recurrence and threshold d<=400 checked')
# Factor allocation for arbitrary divisors, exhaustive finite examples
from sympy import divisors
for ds in [(2,3,4,5),(4,4,5,5,5,5),(6,10,12),(7,9,16)]:
 D=1
 for d in ds:D*=d
 for R in divisors(D):
  rem=R
  for d in ds:rem//=gcd(d,rem)
  assert rem==1
print('divisor factor allocation checked for all divisors of 4 example dimension products')
# finite restriction tests for S7-01 (not comprehensive literature query)
import csv
from pathlib import Path
@lru_cache(None)
def factors(x):return dict(factorint(x))
def test(m,d,q):
 es=[factors(x) for x in (m,d,d,q,q,q,q)]
 bal=all(2*sum(sorted([a.get(p,0) for a in es],reverse=True)[:2])<=sum(a.get(p,0) for a in es) for p in set().union(*es))
 ir=lcm(m,d*q)<=d*q*min(m,q)
 # Exact known full-support Feng sufficient divisibility and prime-layer score
 div=q%m==0 and q%d==0 and gcd(q,720)==1
 score=Fraction(0)
 for p in set().union(*es):
  ex=[a.get(p,0) for a in es]; total=sum(ex)
  score+=sum(Fraction(p)**(2*(ex[i]+ex[j])-total-1) for i,j in combinations(range(7),2))
 return ir,bal,div,score<1,m%(d*d)==0
rows=[]
for q in (5,7,9):
 for d in range(4,q+1):
  for m in range(2,L(d)*d*q*q+1):
   rows.append((m,d,q,*test(m,d,q)))
with open(Path(__file__).parent/'seven-coverage-v107.csv','w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['m','d','q','same_scale_IrMOA_necessary','prime_layer_balance','Feng_divisor_flat','Feng20_flat','own_Bell_divisor']);w.writerows(rows)
print('S7-01 finite q=5,7,9:',len(rows),'rows; columns true:',[sum(r[i] for r in rows) for i in range(3,8)])
print('both necessary models fail and not Bell divisor:',sum(not r[3] and not r[4] and not r[7] for r in rows))
