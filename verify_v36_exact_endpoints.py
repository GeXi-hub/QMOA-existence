"""Exact checks of finite field graph conditions and selected V36 phase-state witnesses.
All matrix sums use integer coefficients in a cyclotomic basis, with conservative int64 bounds.
Requires numpy and sympy. Not a machine proof of the universal claims.
"""
from itertools import product, combinations
import numpy as np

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
from math import lcm
import sympy as sp

def graph_exponents(f,l,gamma):
 q=f.q; idx=np.indices((q,)*4); a=np.zeros((q,)*4,dtype=int)
 for i,j in combinations(range(4),2):
  a=f.A[a,f.M[gamma[i,j],f.M[idx[i],idx[j]]]]
 for i in range(4): a=f.A[a,f.M[l[i],idx[i]]]
 return a%f.p

class Ring:
 def __init__(self,M):
  X=sp.Symbol('X'); P=sp.Poly(sp.cyclotomic_poly(M,X),X); self.k=P.degree()
  def vec(e):
   R=sp.rem(sp.Poly(X**(e%M),X),P)
   return np.array([int(R.nth(i)) for i in range(self.k)],dtype=np.int64)
  self.pow=np.stack([vec(e) for e in range(M)])
  self.prod=np.stack([[vec(i-j) for j in range(self.k)] for i in range(self.k)])
 def exact_reductions(self, coeff, denominator2, tag):
  dims=coeff.shape[1:]; k=self.k
  for T in combinations(range(len(dims)),2):
   rest=tuple(i for i in range(len(dims)) if i not in T); dt=dims[T[0]]*dims[T[1]]
   B=coeff.transpose((0,)+tuple(i+1 for i in T+rest)).reshape(k,dt,-1)
   bound=k*k*B.shape[-1]*int(np.max(np.abs(B)))**2*int(np.max(np.abs(self.prod)))*dt+denominator2
   assert bound<2**63
   out=np.zeros((k,dt,dt),np.int64)
   for a in range(k):
    if not np.any(B[a]):continue
    for b in range(k):
     if not np.any(B[b]):continue
     p=self.prod[a,b]
     if np.any(p): out+=p[:,None,None]*(B[a]@B[b].T)[None,:,:]
   out*=dt
   out[0]-=np.eye(dt,dtype=np.int64)*denominator2
   assert not np.any(out),(tag,T)
  return len(list(combinations(range(len(dims)),2)))

for f in [Field(3,1,[0]),Field(2,2,[1,1]),Field(2,3,[1,1,0]),Field(3,2,[1,0]),Field(2,4,[1,1,0,0])]:
 L,h,eta,W,V,gamma=exact_check(f)
 p,q=f.p,f.q
 if q>4:continue
 b=len(L);M=lcm(2,p); C=Ring(M)
 coeff=np.zeros((C.k,2,b,q,q,q,q),np.int64)
 for j,l in enumerate(L):
  for a,lab in [(0,l),(1,f.add(l,h))]:
   phase=graph_exponents(f,lab,gamma)*(M//p)
   if a:phase+=(eta[l][1]*(M//p)+(M//2 if eta[l][0]==-1 else 0))
   coeff[:,a,j]=np.moveaxis(C.pow[phase%M],-1,0)
 n=C.exact_reductions(coeff,2*b*q**4,'six endpoint')
 print(f'PASS six endpoint (2,{b},{q},{q},{q},{q}) all {n} exact reductions')
 # Check all q=3,d=2 six-factor vectors and two q=4,d=3 representative vectors.
 d=q-1;M=lcm(d*d,p); C=Ring(M)
 xx,yy=np.indices((d,d)); jset=list(product(range(d),repeat=2));count=0
 cases=list(product(range(d*d),V)) if q==3 else [(0,V[0]),(d*d-1,V[-1])]
 for ell,v in cases:
  coeff=np.zeros((C.k,d,d,q,q,q,q),np.int64)
  for j,(r,t) in enumerate(jset):
   bell=(xx*yy+r*xx+t*yy)*(M//d)
   gg=graph_exponents(f,f.add(W[j],v),gamma)*(M//p)
   ex=(ell*j*(M//(d*d))+bell[:,:,None,None,None,None]+gg[None,None,:,:,:,:])%M
   coeff+=np.moveaxis(C.pow[ex],-1,0)
  count+=C.exact_reductions(coeff,d**4*q**4,'seven vector')
 print(f'PASS seven building vectors q={q}, d={d}: {len(cases)} vectors, {count} exact two-party reductions')
