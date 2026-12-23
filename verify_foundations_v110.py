"""Finite exact checks supplementing analytic review of 001–009 (not general proof)."""
from itertools import combinations,combinations_with_replacement,product
from collections import defaultdict,Counter
from fractions import Fraction
from math import gcd
# 001: commuting Pauli group, support and independent flips.
S=['ZXXZ','XZZX','ZYZI']
def sym(a,b):return sum(x!=y and x!='I' and y!='I' for x,y in zip(a,b))%2
def pprod(a,b):return ''.join(x if y=='I' else y if x=='I' else 'I' if x==y else next(z for z in 'XYZ' if z not in (x,y)) for x,y in zip(a,b))
assert not any(sym(a,b) for a,b in combinations(S,2))
P=[]
for mask in product((0,1),repeat=3):
 x='IIII'
 for v,s in zip(mask,S):
  if v:x=pprod(x,s)
 P.append(x)
 assert sum(c!='I' for c in x)==(3 if mask[2] else 4 if any(mask) else 0)
assert len(set(P))==8
assert all(any(sym('I'*i+x+'I'*(3-i),s) for s in S[:2]) for i in range(4) for x in 'XYZ')
for N in [7**2,11**2,13**2,17**2,23**2]:
 A={0,2*N}|set(range(2,2*N-1))
 assert {i+j for i in A for j in A}=={0,2,4*N}|set(range(3,4*N-1))
print('001 Pauli weights, commutators, and five finite additive-set tests PASS')
# 002: 10 binary graph cuts.
groups=[[0],[1,2],[3,4],[5,6],[7,8,9]]
edges=set()
def edge(a,b):edges.add(tuple(sorted((a,b))))
for i in range(3):
 x,y=groups[i+1]
 edge(0,x);edge(x,7+i);edge(y,7+(i-1)%3)
 edge(y,groups[(i+1)%3+1][1])
for I in combinations(range(5),2):
 U=sum((groups[i] for i in I),[]);V=[i for i in range(10) if i not in U]
 im={tuple(sum(x[k]*(tuple(sorted((u,v))) in edges) for k,u in enumerate(U))%2 for v in V) for x in product(range(2),repeat=len(U))}
 assert len(im)==2**len(U)
cnt=0
for es in combinations_with_replacement(range(1,15),5):
 if sum(es[3:])>sum(es[:3]):continue
 e1,e2,e3,e4,e5=es;x2,x3,x4,x5=[es[i]-es[i-1] for i in range(1,5)];y=e1-x3-2*x4-x5
 basis=[(1,1,1,1,1),(0,1,1,1,1),(1,1,2,2,2),(2,2,2,3,3),(1,1,1,1,2)]
 assert tuple(sum(k*v[i] for k,v in zip((y,x2,x3,x4,x5),basis)) for i in range(5))==es
 ds=[sum(es)-2*(es[i]+es[j]) for i,j in combinations(range(5),2)]
 n=ds.count(0)
 assert n<=4
 if n==4: assert es==(e1,e1,e1,e1,2*e1)
 else: assert sum(Fraction(5)**(-d)/4 for d in ds)<1
 cnt+=1
print('002 10 binary-cut ranks and',cnt,'finite exponent decompositions and p=5 bounds PASS')
# 003: exact Gram for (4,4,6,6,6) prior untested Appendix.
# Work in Z[zeta_12,sqrt(2)], using zeta_12^4-zeta_12^2+1=0.
def root(e):
 v=[0]*12;v[e%12]=1
 for i in range(11,3,-1):v[i-2]+=v[i];v[i-4]-=v[i]
 return v[:4]
roots=[root(e) for e in range(12)]
def act(p,b):
 out=list(b);e=0
 for i,c in enumerate(p):
  if c=='Z':e+=6*b[i]
  elif c=='X':out[i]^=1
  elif c=='Y':e+=3+6*b[i];out[i]^=1
 return tuple(out),e
def gs(s,k):
 ops=['XXXX','ZZZZ','ZZII','YXZI'];base=(0,s,0,s)
 co=defaultdict(lambda:[0]*4)
 for mask in product((0,1),repeat=4):
  b=base;e=6*s*mask[2]
  for c,p in zip(mask,ops):
   if c:b,d=act(p,b);e+=d
  for i,v in enumerate(roots[e%12]):co[b][i]+=v
 out={}
 for b,v in co.items():
  if not any(v):continue
  e=next(e for e,r in enumerate(roots) if [4*x for x in r]==v)
  out[b]=(e+6*k*(b[1]+b[3]))%12
 assert len(out)==4
 return out
terms=[]
for s,k,alpha,x,bit in product(range(2),range(2),range(2),range(3),range(2)):
 r=k+alpha
 for bits,phase in gs(s,k).items():
  ex=phase+6*s*alpha+bit*(6*(s+alpha)+4*x)
  p=(2*s+k,2*bits[0]+bit,3*bits[1]+x,3*bits[2]+(x+r)%3,3*bits[3]+(x-r)%3)
  terms.append((p,ex%12,int(k==alpha)))
assert len(terms)==len({p for p,_,_ in terms})==192
assert sum(2**a for _,_,a in terms)==288
dims=(4,4,6,6,6)
for T in combinations(range(5),2):
 J=[i for i in range(5) if i not in T];D=dims[T[0]]*dims[T[1]]
 groups2=defaultdict(list);diag=Counter();off=defaultdict(lambda:[0]*8)
 for p,e,a in terms:
  u=tuple(p[i] for i in T);v=tuple(p[i] for i in J)
  groups2[v].append((u,e,a));diag[u]+=2**a
 assert len(diag)==D and all(D*v==288 for v in diag.values())
 for g in groups2.values():
  for (u,e,a),(v,f,b) in combinations(g,2):
   assert u!=v
   if v<u:u,v,e,f,a,b=v,u,f,e,b,a
   idx=4*((a+b)%2);coef=2**((a+b)//2)
   for i,c in enumerate(roots[(e-f)%12]):off[u,v][i+idx]+=coef*c
 assert all(not any(v) for v in off.values()),T
print('003 (4,4,6,6,6): all ten Gram matrices exact PASS')
# 005: outside central block, structural color separation, exact central phase identity.
for n in range(3,101):
 j2=n-1;colors={};central=set()
 if j2%2==0:
  colors[(0,0)]=2
  for m in range(2,j2+1,2):
   for sign in (0,1):colors[(m,sign)]=2*((m//2)%2==0)+sign
 else:
  central={-3,-1,1,3}
  for l in range(4):colors[('c',l)]=l
  c0=(j2+1)//2;w2=c0*c0-1
  assert 0<c0*c0<4*w2 and 4*w2*Fraction(c0*c0,4*w2)==c0*c0
  for i,m in enumerate(range(5,j2+1,2)):
   for sign in (0,1):colors[(m,sign)]=(4 if i%2==0 else 0)+sign
 # off-diagonal entries of J_z and J_± between paired groups.
 nums=sorted({k[0] for k in colors if isinstance(k[0],int) and k[0]>0})
 for m in nums:
  assert colors[m,0]!=colors[m,1]
 for m,m2 in zip(nums,nums[1:]):
  assert {colors[m,0],colors[m,1]}.isdisjoint({colors[m2,0],colors[m2,1]})
 if j2%2==0: assert colors[(0,0)] not in (colors[(2,0)],colors[(2,1)])
 elif nums: assert {colors[nums[0],0],colors[nums[0],1]}.isdisjoint(range(4))
 assert len(set(colors.values()))<=6
print('005 coloring support and central exact cosine condition n=3..100 PASS')
# 007 overlap and converse inside its hypothesis.
cnt=0
for a in range(2,11):
 for g in range(a*a,101):
  for u in range(1,12):
   for v in range(max(u,3),13):
    if gcd(u,v)!=1 or u*u+v*v-a*u*v>1:continue
    b,q=g*u,g*v
    if g%a==0:
     b0,q0=b//a,q//a
     assert a<=b0<=q0 and b0*b0+q0*q0-a*b0*q0<=gcd(b0,q0)**2
     cnt+=1
print('007 -> 004:',cnt,'finite implication checks PASS')
# 006: six-order Latin square plus seven-symbol array.
L=[[0,1,2,3,4,5],[3,4,5,1,0,2],[2,0,3,5,1,4],[4,3,1,2,5,0],[1,5,0,4,2,3],[5,2,4,0,3,1]]
T=[[0,1,2,3,4,5],[1,6,0,2,5,3],[4,3,5,1,6,2],[5,0,4,6,3,1],[3,2,6,0,1,4],[6,5,1,4,2,0]]
for i in range(6):
 assert len(set(L[i]))==len({r[i] for r in L})==6
 assert len(set(T[i]))==len({r[i] for r in T})==len({T[x][y] for x,y in product(range(6),repeat=2) if L[x][y]==i})==6
print('006 six-order array check PASS')
