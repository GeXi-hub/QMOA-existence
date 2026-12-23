from itertools import combinations, product
from math import gcd
from pathlib import Path
def det(a):
 (x,y,z),(u,v,w),(r,s,t)=a
 return x*(v*t-w*s)-y*(u*t-w*r)+z*(u*s-v*r)
A6=[[0,4,1,2,3,3],[4,0,1,5,4,5],[1,1,0,1,5,5],[2,5,1,0,5,0],[3,4,5,5,0,4],[3,5,5,0,4,0]]
A10=[[0,0,3,2,3,7],[0,0,1,3,0,7],[3,1,0,9,9,7],[2,3,9,0,9,0],[3,0,9,9,0,8],[7,7,7,0,8,0]]
At=[[0,0,1,4,1,1],[0,0,3,1,4,1],[1,3,0,3,1,1],[4,1,3,0,3,4],[1,4,1,3,0,0],[1,1,1,4,0,0]]
b6='000000 013013 014545 021113 023424 035141 141314 150344 210342 211534 213222 244055 303202 304353 305215 315053 344421 421101 431504 443032 510420 531343 551102'.split()
b10=set('000000 002910 014577 020501 031243 044842 096588 109667 114761 123048 123290 180483 205899 251074 257670 262511 282034 285689 295401 304190 322605 347337 357084 381672 382385 387520 391547 395960 449536 450044 453997 461357 463481 540938 541152 549880 561953 562237 582554 590661 596886 605739 623162 690903 710806 713278 718974 735178 738458 766940 777549 781881 809798 827626 842633 845502 851164 851932 856153 870418 897391 919392 939735 955223 975079'.split())
def vec(s):return tuple(map(int,s))
E=[vec(s) for s in '000000 101355 303402 331123 332015 335210 403205 431520 500203'.split()]
g=(0,4,4,4,4,0); Bstar=[tuple((e[i]+j*g[i])%6 for i in range(6)) for e in E for j in range(3)]
def cross(A,B,q,uniform):
 assert len(set(B))==len(B)
 for U in combinations(range(6),3):
  J=[j for j in range(6) if j not in U]
  if uniform:assert gcd(det([[A[i][j] for j in J] for i in U]),q)==1
 for T in combinations(range(6),2):
  J=[j for j in range(6) if j not in T]
  signatures={tuple(det([[A[i][T[0]],A[i][T[1]],v[i]] for i in I])%q for I in combinations(J,3)) for v in B}
  assert len(signatures)==len(B)
 print(q,len(B),'15 injective signature tests', '20 invertible cross-blocks' if uniform else '')
cross(A6,list(map(vec,b6)),6,True)
cross(A10,list(map(vec,sorted(b10))),10,True)
cross(At,Bstar,6,False)
# Exhaust all 6^6 stabilizer indices; low-weight nonzero must be weight 3 and killed by the character average.
ct=0
for v in product(range(6),repeat=6):
 if not any(v):continue
 av=[sum(At[i][j]*v[j] for j in range(6))%6 for i in range(6)]
 w=sum(bool(x or y) for x,y in zip(v,av))
 if w<=3:
  assert w==3 and sum(x*y for x,y in zip(g,v))%6 in (2,4);ct+=1
print('q6 grouped stabilizer tests',ct)
# GF(16), irreducible polynomial x^4+x+1.
def mul(a,b):
 r=0
 while b:
  if b&1:r^=a
  a<<=1
  if a&16:a^=19
  b>>=1
 return r
def powf(a,j):
 r=1
 for _ in range(j):r=mul(r,a)
 return r
def sumf(xs):
 from functools import reduce
 from operator import xor
 return reduce(xor,xs,0)
I=[[int(i==j) for j in range(3)] for i in range(3)]
A=[[1,1,1],[1,2,3],[1,3,2]]
G=[I[i]+A[i] for i in range(3)];h=[1,4,8]
assert all(sumf(mul(A[i][l],powf(A[j][l],4)) for l in range(3))==int(i==j) for i in range(3) for j in range(3))
minc=6;mins=6;count=0
for u in product(range(16),repeat=3):
 if not any(u):continue
 c=[sumf(mul(u[i],G[i][j]) for i in range(3)) for j in range(6)]
 w=sum(bool(x) for x in c);minc=min(minc,w)
 if not sumf(mul(u[i],h[i]) for i in range(3)):mins=min(mins,w);count+=1
assert minc==4 and mins==5 and count==255
print('GF16 C and S weights',minc,mins,'S nonzero',count)
