"""Exact checks of projection, Cauchy and seven-party companion constructions."""
from itertools import combinations,product
from collections import defaultdict,Counter
from math import lcm
import sympy as sp
from functools import lru_cache
# Integer wheel cut minors (all cuts, no numerical rank).
A=sp.zeros(6)
for i in range(5):
 for j in [(i+1)%5,5]:A[i,j]=A[j,i]=1
for T in combinations(range(6),3):
 U=[i for i in range(6) if i not in T]
 assert abs(A.extract(T,U).det())==1
print('6-body wheel: 20 integer unit determinants')
# Exact four-qubit input/output mixed-state marginals and ranks.
v=sp.zeros(16,1)
for b,c in product(range(2),repeat=2):v[8*b+4*c+2*b+(b^c)]=sp.Rational(1,2)
X=sp.Matrix([[0,1],[1,0]]);Z=sp.diag(1,-1);Id=sp.eye(4)
def marginal(v,T,ds):
 R=[i for i in range(len(ds)) if i not in T];d=sp.prod(ds[i] for i in T);D=sp.prod(ds)
 idx=list(product(*[range(x) for x in ds]))
 G=sp.zeros(d,sp.prod(ds[i] for i in R))
 def ix(x,I):
  out=0
  for i in I:out=out*ds[i]+x[i]
  return out
 for n,x in enumerate(idx):G[ix(x,T),ix(x,R)]=v[n]
 return G*G.conjugate().T
for T in combinations(range(4),2):
 expect=(Id+sp.kronecker_product(Z,Z))/4 if T==(0,2) else (Id+sp.kronecker_product(X,X))/4 if T==(1,3) else Id/4
 assert marginal(v,T,[2]*4)==expect
for t in range(4):assert marginal(v,(t,),[2]*4)==sp.eye(2)/2
for n in (2,3,4,5,6):
 # twirl over angle 2π j/n
 assert sp.simplify(sum(sp.cos(2*sp.pi*j/n) for j in range(n)))==0
 assert sp.simplify(sum(sp.sin(2*sp.pi*j/n) for j in range(n)))==0
print('Q=2 projection: 6 pair and 4 single exact marginals; rotation averages n=2..6')
# Rank of Cauchy cross-trace constraints: all cuts and label degrees.
def rank_mod(A,p,n):
 A=[list(x) for x in A];r=0
 for c in range(n):
  j=next((j for j in range(r,len(A)) if A[j][c]%p),None)
  if j is None:continue
  A[r],A[j]=A[j],A[r];v=pow(A[r][c]%p,-1,p);A[r]=[a*v%p for a in A[r]]
  for j in range(len(A)):
   if j!=r:
    v=A[j][c];A[j]=[(a-v*b)%p for a,b in zip(A[j],A[r])]
  r+=1
 return r
checks=0
for p,k,nu in [(5,2,0),(5,2,1),(7,2,3),(7,3,0),(7,3,1),(11,4,2)]:
 a=list(range(k));b=list(range(k,2*k+nu))
 C=[[pow((x-y)%p,-1,p) for y in b] for x in a]
 for r in range(k+1):
  for T in combinations(range(2*k+nu),r):
   I=[t for t in T if t<k];J=[t-k for t in T if t>=k]
   # unknowns dx,dy,dalpha,df coefficients
   q=len(I)+len(J)+nu+2
   mat=[]
   for i in range(k):
    if i not in I:mat.append([0]*len(I)+[C[i][j] for j in J]+[1]+[0]*(nu+1))
   for j in range(k+nu):
    if j not in J:mat.append([C[i][j] for i in I]+[0]*len(J)+[0]+[pow(b[j],e,p) for e in range(nu+1)])
   if r==k:
    mat= [row[:r]+row[r+1:-1] for row in mat];q-=2
   assert rank_mod(mat,p,q)==q,(p,k,nu,T)
   checks+=1
print('Cauchy constraint systems:',checks,'full column rank checks')
# Finite-group phase layer counting. Mathematical identities in companion proof.
def L(d):return max([2]+[r for r in range(2,sp.integer_nthroot(d,2)[0]+1) if d%r==0])
ls={0:999}
for d in range(1,301):
 opts=[min(L(i),ls[d-i]) for i in range(4,d+1) if d-i in ls]
 if opts:ls[d]=max(opts)
for r in range(2,10):
 for d in range(3*r*r+r-1,301):assert ls[d]>=r
assert ls[29]==3 and ls[41]==4
print('Seven-party phase stitching: dynamic program d<=300 and uniform threshold checks')
# Sparse exact cyclotomic partial trace for companion source v8 rectangular w_p.
@lru_cache(None)
def roots(n):
 z=sp.Symbol('z');phi=sp.Poly(sp.cyclotomic_poly(n,z),z);degree=phi.degree()
 return [tuple(int(sp.rem(sp.Poly(z**j,z),phi).nth(i)) for i in range(degree)) for j in range(n)]
def state(q,d,p,j,u,v):
 # d=4 or 6, r=2, t=d/2; w_p formula
 r=2;t=d//2;N=lcm(q,d,r,t);pts={}
 for a,b,s,x,y in product(range(d),range(d),range(q),range(q),range(q)):
  i=b%r;h=b//r;ha=(2*x-y-p)%q;hb=(x-y)%q
  e=(N//d)*(a*b+j*a)+(N//r)*p*i+(N//t)*p*h+(N//q)*(-p*r*h+pow(2,-1,q)*(x*x+y*y)+u*x+v*y+j*s+a*ha+b*hb)
  x0=(a,b,(s+x)%q,(s+y)%q,(s-x+y+p)%q,s)
  pts[x0]=e%N
 return N,pts
def gram(A,B,T,ds,N,same):
 R=[i for i in range(6) if i not in T];groups=defaultdict(list)
 for x,e in B.items():groups[tuple(x[i] for i in R)].append((tuple(x[i] for i in T),e))
 cnt=defaultdict(Counter)
 for x,e in A.items():
  l=tuple(x[i] for i in T)
  for m,f in groups[tuple(x[i] for i in R)]:cnt[l,m][(e-f)%N]+=1
 rt=roots(N);norm=len(A);dt=sp.prod(ds[i] for i in T)
 diag=0
 for (l,m),hist in cnt.items():
  z=[sum(a*rt[e][k] for e,a in hist.items()) for k in range(len(rt[0]))]
  if same and l==m:assert dt*z[0]==norm and not any(z[1:]);diag+=1
  else:assert not any(z),(T,l,m,z)
 if same:assert diag==dt
for q,d in [(5,4),(9,4)]:
 N,A=state(q,d,0,0,0,0);ds=[d,d]+[q]*4
 for T in combinations(range(6),2):gram(A,A,T,ds,N,True)
 for label in [(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,0,0,0)]:
  N,B=state(q,d,*label)
  for T in combinations(range(6),1):gram(A,B,T,ds,N,False)
 print(f'Coset V8 q={q},d={d}: 15 exact pair marginals; 24 exact cross-traces')
