from itertools import product, combinations
import numpy as np
from math import lcm
from cyclotomic import phase,check_gram

# Encode a finite field element by base-p coefficients in ascending order.
# Irreducible polynomials: x^2+x+1 (2), x^3+x+1 (2), x^2+1 (3).
class Field:
 def __init__(self,p,r,mod):
  self.p,self.r,self.q,self.mod=p,r,p**r,mod
  self.ds=[[i//p**k%p for k in range(r)] for i in range(self.q)]
  def enc(a):return sum((x%p)*p**k for k,x in enumerate(a[:r]))
  self.A=np.array([[enc([x+y for x,y in zip(a,b)]) for b in self.ds] for a in self.ds],int)
  self.N=np.array([enc([-x for x in a]) for a in self.ds],int)
  def mu(a,b):
   v=[0]*(2*r-1)
   for i,x in enumerate(a):
    for j,y in enumerate(b):v[i+j]+=x*y
   for k in range(2*r-2,r-1,-1):
    for j,z in enumerate(mod):v[k-r+j]-=v[k]*z
   return enc(v)
  self.M=np.array([[mu(a,b) for b in self.ds] for a in self.ds],int)
  for a in range(1,self.q):assert list(self.M[a]).count(1)==1
 def add(self,a,b):return tuple(self.A[i,j] for i,j in zip(a,b))
 def sub(self,a,b):return self.add(a,tuple(self.N[j] for j in b))
 def char(self,a):return a%self.p

def setup(f):
 q=f.q; A=f.A; N=f.N; M=f.M; t=2
 W=[(a,b,a,b) for a,b in product(range(q),repeat=2)]
 V=[(a,b,M[t,a],M[t,b]) for a,b in product(range(q),repeat=2)]
 assert len(set(W)&set(V))==1
 gamma=np.array([[0,0,1,1],[0,0,1,t],[1,1,0,0],[1,t,0,0]])
 E=[]
 for i in range(4):
  Ei={}
  for u,v in product(range(q),repeat=2):
   z=tuple(A[(u if k==i else 0),N[M[v,gamma[k,i]]]] for k in range(4))
   assert z not in Ei
   Ei[z]=v
  assert len(set(Ei)&set(W))==len(set(Ei)&set(V))==1
  E.append(Ei)
 # every cross-cut determinant nonzero, checked in the field.
 for inds in combinations(range(4),2):
  c=[j for j in range(4) if j not in inds]; mat=gamma[np.ix_(inds,c)]
  assert A[M[mat[0,0],mat[1,1]],N[M[mat[0,1],mat[1,0]]]]!=0
 return W,V,E,gamma
def exact_check(f):
 W,V,E,gamma=setup(f); q=f.q; p=f.p; g=(0,0,0,1)
 delta=1 if q==3 else next(x for x in range(1,q) if f.char(x)==0)
 h=(0,1,delta,0)
 new=[f.add(g,w) for w in W if q!=3 or w[0]==0]
 L=W+new
 # Phase represented exactly as sign times a p-th root of unity.
 eta={l:(1,1 if q==3 and l[0]==1 else 0) for l in W}
 eta.update({l:(-1,0) for l in new})
 assert len(set(L)|{f.add(l,h) for l in L})==2*len(L)
 assert all(h not in e for e in E)
 checked=0
 for l,k in combinations(L,2):
  diff=f.sub(l,k)
  for s,Ei in enumerate(E):
   if diff not in Ei:continue
   v=Ei[diff]
   sign=eta[l][0]*eta[k][0]; phase=(eta[l][1]-eta[k][1]+f.char(f.M[h[s],v]))%p
   assert sign==-1 and phase==0,(q,l,k,s,phase,sign)
   checked+=1
 print('exact finite-field checks q=',q,'labels=',len(L),'nonzero-cross cases=',checked)
 return L,h,eta,W,V,gamma

def graph_exp(f,l,gamma):
 q=f.q; idx=np.indices((q,)*4)
 a=np.zeros((q,)*4,dtype=np.int64)
 for i,j in combinations(range(4),2):a=f.A[a,f.M[gamma[i,j],f.M[idx[i],idx[j]]]]
 for i in range(4):a=f.A[a,f.M[l[i],idx[i]]]
 return a%f.p

def exact_six(f,L,h,eta,gamma):
 q,p=f.q,f.p;b=len(L)
 # Sign is accounted for exactly in coefficient vectors; no floating phases.
 A=np.zeros((2,b,q,q,q,q,len(phase(p,0))),np.int64)
 for j,l in enumerate(L):
  A[0,j]=phase(p,graph_exp(f,l,gamma))
  A[1,j]=eta[l][0]*phase(p,eta[l][1]+graph_exp(f,f.add(l,h),gamma))
 for T in combinations(range(6),2):check_gram(A,p,T,2*b*q**4)
 print(f"six-body endpoint (2,{b},{q},{q},{q},{q}): all 15 exact reductions PASS",flush=True)

def exact_seven(f,W,V,gamma,d,m):
 q,p=f.q,f.p;D=d*d;n=lcm(p,d,D)
 assert d<=q and m<=D*q*q
 x,y=np.indices((d,d));roots=phase(n,np.arange(n))
 bell=[(n//d)*(x*y+r*x+t*y) for r,t in product(range(d),repeat=2)]
 A=np.zeros((m,d,d,q,q,q,q,roots.shape[-1]),dtype=np.int64)
 for i in range(m):
  vv,ell=divmod(i,D);v=V[vv]
  for j in range(D):
   e=(n//D)*ell*j+bell[j].reshape(d,d,1,1,1,1)+(n//p)*graph_exp(f,f.add(W[j],v),gamma)
   A[i]+=phase(n,e)
 for T in combinations(range(7),2):check_gram(A,n,T,m*d**4*q**4)
 print(f"seven-body ({m},{d},{d},{q},{q},{q},{q}): all 21 exact reductions PASS",flush=True)

if __name__ == "__main__":
 for f in [Field(3,1,[0]),Field(2,2,[1,1]),Field(2,3,[1,1,0]),Field(3,2,[1,0]),Field(2,4,[1,1,0,0])]:
  L,h,eta,W,V,gamma=exact_check(f)
  if f.q in (3,4):exact_six(f,L,h,eta,gamma)
  if f.q==3:
   exact_seven(f,W,V,gamma,2,36)
   exact_seven(f,W,V,gamma,3,81)
