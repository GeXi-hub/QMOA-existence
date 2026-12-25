from itertools import product,combinations
from functools import reduce
def field(p,e):
 q=p**e
 def add(a,b):
  if e==1:return (a+b)%p
  return (a%p+b%p)%p+p*((a//p+b//p)%p)
 def mul(a,b):
  if e==1:return a*b%p
  x,y=a%p,a//p; z,w=b%p,b//p
  return (x*z+(1 if p==2 else -1)*y*w)%p+p*((x*w+y*z+(y*w if p==2 else 0))%p)
 tr=lambda a:a if e==1 else add(a,mul(a,a) if p==2 else mul(mul(a,a),a))
 return q,add,mul,tr
def checks(p,e):
 q,add,mul,tr=field(p,e); rng=range(q); c=p if q==4 else 2
 neg=lambda x: next(y for y in rng if add(x,y)==0)
 vsum=lambda a,b:tuple(add(x,y) for x,y in zip(a,b))
 dot=lambda a,b:reduce(add,map(mul,a,b),0)
 G=((0,0,1,1),(0,0,1,c),(1,1,0,0),(1,c,0,0))
 L=(lambda x,y:(x,y,x,y)) if q in (3,4) else (lambda x,y:(x,mul(p if q==9 else 3,x),y,mul(p if q==9 else 3,y)))
 W={L(x,y) for x,y in product(rng,repeat=2)}
 assert len(W)==q*q
 for j in range(4):
  assert W.intersection({tuple(add(a if i==j else 0,mul(b,G[i][j])) for i in range(4)) for a,b in product(rng,repeat=2)})=={(0,0,0,0)}
 for S in combinations(range(4),2):
  T=[i for i in range(4) if i not in S]
  assert len({tuple(dot([G[i][j] for j in S],h) for i in T) for h in product(rng,repeat=2)})==q*q
 def phases(starts,v):
  ans=[]
  for S in [(0,3),(1,3),(2,3)]:
   T=[i for i in range(4) if i not in S]
   h,=[h for h in product(rng,repeat=2) if all(dot([G[i][j] for j in S],h)==v[i] for i in T)]
   ans.append([tr(dot([l[j] for j in S],h)) for l in starts])
  return ans
 if q==3:
  starts=[L(x,0) for x in rng]
  assert phases(starts,L(0,1))==[[0,0,0],[0,0,0],[0,2,1]]
 if q==4:
  K=[L(0,0),L(3,0),L(1,2),L(2,2)];groups=[K,[vsum(l,L(1,0)) for l in K]]
  assert len({l for A in groups for z in A for l in (z,vsum(z,L(0,1)))})==16
  assert all(len(set(row))==1 for A in groups for row in phases(A,L(0,1)))
 if q==5:
  starts=[L(0,y) for y in rng]
  print('GF5 exponent rows',phases(starts,L(1,0)))
  assert all(set((a-y)%5 for y,a in enumerate(row))==set(rng) for row in phases(starts,L(1,0)))
 if q==9:
  for fixed in rng:
   for axis in (0,1):
    starts=[L(x,fixed) if axis==0 else L(fixed,x) for x in rng]
    for d in (1,6):
     v=L(d,0) if axis==0 else L(0,d)
     assert all(len(set(row))==1 for row in phases(starts,v))
  pairs=[(0,1),(4,5),(2,8),(6,3)]
  assert len({x for z in pairs for x in z})==8
  assert [add(y,neg(x)) for x,y in pairs]==[1,1,6,6]
 print(f'GF{q}: frame, balanced-cut rank, phase checks passed')
for p,e in [(3,1),(2,2),(5,1),(3,2)]:checks(p,e)
def nbr(i):return (1<<((i+4)%5))|(1<<((i+1)%5))
def zmask(a):
 z=0
 for i in range(5):
  if a>>i&1:z^=nbr(i)
 return z
assert [(j,a,zmask(a)) for j in range(3) for a in range(1,32) if not ((a|zmask(a))&~((1<<j)|24))]==[(0,16,9),(1,26,24),(2,8,20)]
for S in [(3,4),(0,4),(1,4),(2,4),(0,),(1,),(2,)]:
 span={0}
 for g in [g for j in S for g in (1<<j,nbr(j))]:span|={x^g for x in span}
 assert 31 not in span
print('C5 stabilizer supports and error spans passed')
for h in (4,5,7,9):
 residual={0}|set(range(2,h*h//2+1));residual-=({3} if h==5 else set())
 group={0}|set(range(2,h*h+1))
 out={a+b for a in residual for b in group}
 assert out=={0}|set(range(2,h*h+h*h//2+1))
print('Product sumsets passed')
