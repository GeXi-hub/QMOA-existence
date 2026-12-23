"""Exact checks for the adjacent-dimension theorem; analytic proof in audit-v103.md."""
from functools import reduce
from sympy import Matrix,diag,sqrt,simplify
def zero(A): return all(simplify(v)==0 for v in A)
R0=Matrix([[0,2*sqrt(6),2*sqrt(2),0],[sqrt(14),0,0,3*sqrt(2)],[-3,-2,2*sqrt(3),sqrt(7)],[3,-2,2*sqrt(3),-sqrt(7)]])/(4*sqrt(2))
R1=Matrix([[0,2*sqrt(2),2*sqrt(6),0],[3*sqrt(2),0,0,sqrt(14)],[-sqrt(7),-2*sqrt(3),2,3],[sqrt(7),-2*sqrt(3),2,-3]])/(4*sqrt(2))
ds=[[-9,-1,3,7],[-7,-3,1,9]]
for R,d in zip([R0,R1],ds):
 assert zero(R*R.T-Matrix.eye(4))
 W=R*diag(*d)*R.T
 assert all(simplify(W[i,i])==0 for i in range(4)) and simplify(W[0,1])==0
print('Both four-dimensional boundary matrices: exact orthogonality and weighted diagonal/twirl checks PASS')
for g,(R,d) in enumerate(zip([R0,R1],ds)):
 for delta in (0,-1):
  z=[simplify(32*R[2,j]**2*(3*((11+x)//2)+delta)*(32-3*((11+x)//2)-delta)) for j,x in enumerate(d)]
  assert z=={(0,0):[783,1020,2772,945],(0,-1):[540,1008,2880,1092],(1,0):[1092,2880,1008,540],(1,-1):[945,2772,1020,783]}[g,delta]
# exact radical comparison using integer/rational algebra
assert 9*540>2880
# (sqrt(2880)-sqrt(1008))^2 < 552
assert (2880+1008-552)**2<4*2880*1008
assert 1092<2880 and 540<1008
assert 9*(38**2-28**2)>4*38**2
print('q=33: 16 squared lengths, triangle/polygon inequalities and h>=13 uniform bound PASS')
for h in range(11,202,2):
 if h%3==0:continue
 E={}
 for nu,d in enumerate(ds):
  for x in d:E[(h+x)//2]=nu
 E[(h-5)//2]=E[(h+5)//2]=2
 for j,d in enumerate(range(11,h-1,2)):
  E[(h-d)//2]=E[(h+d)//2]=2 if j%2==0 else 0
 assert set(E)==set(range(1,h))
 assert all(E[x]!=E[x+1] for x in range(1,h-1))
 if h>=13:
  n=(h-11)//2
  a={s:(-1)**(s-n+1) for s in range(n,n+11)}
  assert sum(a.values())==-1
  for g,d in enumerate(ds):
   for x in d:
    s=(h+x)//2;assert a[s]==(-1)**g and a[s-1]==-(-1)**g
print('Boundary partition and sign checks: odd h<=201, gcd(h,3)=1 PASS')
def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  b>>=1;a<<=1
  if a&16:a^=19 # X^4+X+1
 return c
def span(v):
 s={0}
 for x in v:s|={y^x for y in s}
 return s
alpha=2
inv=lambda x:next(y for y in range(1,16) if mul(x,y)==1)
directions=[alpha,inv(alpha),inv(alpha^1)]
assert len(span([1]+directions))==16
for d in directions:assert len(span([1,alpha,d,mul(alpha,d)]))<=8
gray=[i^(i>>1) for i in range(8)]
reps=[reduce(int.__xor__,[directions[j] for j in range(3) if x>>j&1],0) for x in gray]
assert len({r&~1 for r in reps})==8
for a,b in zip(reps,reps[1:]):assert a^b in directions
print('q=16: quotient basis and all seven Gray edges PASS')
# odd-product pairing and all paired edge planes
for a,b,c in [(3,3,3),(3,3,5),(3,5,7),(5,7,9)]:
 snake=[(x,y) for x in range(a) for y in (range(b) if x%2==0 else reversed(range(b)))]
 pairs=[]
 for j,t in enumerate(range(1,c,2)):
  pairs.extend([((x,y,t),(x,y,t+1)) for x,y in (snake if j%2==0 else snake[::-1])])
 x=pairs[-1][0][0]; rest=[(u,v,0) for u,v in snake]; first=[(x,0,0),(x,1,0)]
 for z in first:rest.remove(z)
 pairs.append(tuple(first));pairs.extend(zip(rest[::2],rest[1::2]));middle=rest[-1]
 lam=[p[0] for p in pairs]+[middle]+[p[1] for p in reversed(pairs)]
 q=a*b*c
 assert len(set(lam))==q
 for j in range(1,(q+1)//2):
  pts=[lam[j-1],lam[j],lam[q-j-1],lam[q-j]]
  assert any(len({p[k] for p in pts})==1 for k in range(3))
print('Odd-factor pairing: q=27,45,105,315 PASS')
