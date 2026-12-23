"""Exact checks of the added parameter branches in v39.
No floating-point tolerances. Tests finite examples and the integer witnesses;
the general proof is in the paper.
"""
from itertools import product, combinations
from math import lcm, prod
from verify_six_seven import Field, setup, exact_six

def ringcheck(fs, mode):
    q = prod(f.q for f in fs)
    n = lcm(*(f.p for f in fs))
    elems = list(product(*(range(f.q) for f in fs)))
    zero = tuple(0 for f in fs)
    one = tuple(1 for f in fs)
    t = tuple(2 for f in fs)  # 2 denotes a field element, not always integer 2.
    def add(a, b):
        return tuple(int(f.A[x,y]) for f,x,y in zip(fs,a,b))
    def neg(a):
        return tuple(int(f.N[x]) for f,x in zip(fs,a))
    def mul(a, b):
        return tuple(int(f.M[x,y]) for f,x,y in zip(fs,a,b))
    def char(a):
        if mode == 'odd':
            # CRT: chi(x)=exp(2*pi*i*x/q) on Z_q.
            return sum(x*(q//f.p)*pow(q//f.p, -1, f.p) for f,x in zip(fs,a)) % q
        return sum((n//f.p)*f.char(x) for f,x in zip(fs,a)) % n
    def add4(a, b):
        return tuple(add(x,y) for x,y in zip(a,b))
    def neg4(a):
        return tuple(neg(x) for x in a)
    for f in fs:
        # Basis orthogonality, single-party error spaces, two-party cuts.
        setup(f)
    W = {(x,y,x,y) for x,y in product(elems,repeat=2)}
    E = [{} for _ in range(4)]
    for u,v in product(elems,repeat=2):
        nv, ntv = neg(v), neg(mul(t,v))
        for i,z in enumerate(((u,zero,nv,nv),(zero,u,nv,ntv),
                              (nv,nv,u,zero),(nv,ntv,zero,u))):
            assert z not in E[i]
            E[i][z] = v
    assert all(W & set(e) == {(zero,)*4} for e in E)
    if mode == 'full':
        delta = next(a for a in elems if a != zero and char(a)==0)
        nW, nL = dict.fromkeys(elems,0),dict.fromkeys(elems,0)
    else:
        assert all(f.r==1 and f.p%2 for f in fs) and n==q
        delta=one
        cy=[zero]
        for _ in range(1,q):
            cy.append(add(cy[-1],one))
        assert len(set(cy))==q
        nW={x: ((i+1)//2 if i<q-1 else 0) for i,x in enumerate(cy)}
        nL={cy[2*i]:i for i in range((q-1)//2)}
    h, g = (zero,one,delta,zero),(zero,zero,zero,one)
    L2={add4(g,w) for w in W if w[0] in nL}
    L=W|L2
    assert len(L)== (2*q*q if mode=='full' else (3*q*q-q)//2)
    assert not L & {add4(l,h) for l in L}
    assert all(h not in e for e in E)
    zeta=char(one)
    def eta(l):
        # exact signed root of unity, (sign,exponent)
        return (-1,zeta*nL[l[0]]%n) if l in L2 else (1,zeta*nW[l[0]]%n)
    count=0
    # Enumerate exactly all error differences in g+W and every possible pair.
    # Reverse orientation is the adjoint; same-coset pairs vanish from W cap E.
    for i,e in enumerate(E):
        diffs = [(z,v) for z,v in e.items() if add4(z,neg4(g)) in W]
        assert len(diffs)==1
        if i==0: assert diffs[0]==((one,zero,one,one), neg(one))
        if i==1: assert diffs[0]==((zero,neg(one),zero,zero), zero)
        if i==2: assert diffs[0]==((neg(one),neg(one),neg(one),zero), one)
        if i==3: assert diffs[0]==(g,zero)
        z,v=diffs[0]
        for l in L2:
            k=add4(l,neg4(z))
            assert k in W
            el,ek=eta(l),eta(k)
            assert el[0]*ek[0]==-1
            assert (el[1]-ek[1]+char(mul(h[i],v)))%n==0
            count+=1
    assert count==4*len(L2)
    print(f"q={q}, {mode}: {len(L)} labels, {count} exact cross cancellations PASS",flush=True)
    if mode=='odd' and q==5:
        # Directly verify every two-party reduced matrix at the new endpoint.
        f=fs[0]
        labels=sorted(L)
        _,_,_,gamma=setup(f)
        exact_six(f,[tuple(a[0] for a in l) for l in labels],
                  tuple(a[0] for a in h),
                  {tuple(a[0] for a in l):eta(l) for l in labels},gamma)

for fs in ([Field(3,1,[0])],[Field(5,1,[0])],[Field(7,1,[0])],
           [Field(3,1,[0]),Field(5,1,[0])]):
    ringcheck(fs,'odd')
for fs in ([Field(2,2,[1,1]),Field(3,1,[0])],
           [Field(3,2,[1,0]),Field(5,1,[0])],
           [Field(2,2,[1,1]),Field(3,1,[0]),Field(5,1,[0])]):
    ringcheck(fs,'full')

# The arithmetic in the generalized Theorem 4.12.
count=0
for s in range(2,13):
    for u in range(1,31):
        b,L=(2,u*u//2) if u%4==2 else (1,u*u)
        assert b*L==u*u
        if L < (s-1)*(2*s-1):
            continue
        for j in range(s,s*L-s+1):
            if j%s==0:
                h,c,r=j//s,0,1
            elif j <= s*L-(s-1)*(2*s-1):
                h0,a=divmod(j,s)
                h,c,r=h0-1,s+a,1
            else:
                h,c,r=j-(s-1)*L,s*L-j,s-1
            assert 0<=h and 0<=c and h+c<=L
            assert c==0 or (c>=s and 1<=r<s)
            assert s*h+r*c==j
            count+=1
print(f"Generalized endpoint arithmetic: {count} integer witnesses PASS",flush=True)

# All ten cross-cut ranks in the binary special case of Theorem 3.2.
groups=[[0],[1,2],[3,4],[5,6],[7,8,9]]
X=[1,3,5];Y=[2,4,6];Z=[7,8,9]
adj=[set() for _ in range(10)]
for a,b in ([(0,x) for x in X]+[(X[i],Z[i]) for i in range(3)]
            +[(Y[i],Z[(i-1)%3]) for i in range(3)]
            +[(Y[i],Y[(i+1)%3]) for i in range(3)]):
    adj[a].add(b);adj[b].add(a)
for i,j in combinations(range(5),2):
    R=groups[i]+groups[j];C=[k for k in range(10) if k not in R]
    basis={}
    for r in R:
        x=sum(1<<k for k,c in enumerate(C) if c in adj[r])
        while x:
            k=x.bit_length()-1
            if k in basis:x^=basis[k]
            else:basis[k]=x;break
    assert len(basis)==len(R)
print("Binary graph (2,4,4,4,8): all ten cut ranks PASS")

# Test the first family in Theorem 5.5 directly at s=4 (standard basis)
# and s=5 (trigonometric frame); coefficients lie in cyclotomic integer rings.
import numpy as np
from cyclotomic import phase,check_gram
from verify_six_seven import graph_exp
def check_eta(f):
    s=f.q
    _,_,_,gamma=setup(f)
    n=lcm(4,f.p,s)
    base=(n//f.p)*graph_exp(f,(0,0,0,0),gamma)
    A=np.zeros((2,s,s,s,2,s,len(phase(n,0))),dtype=np.int64)
    for j in range(s):
        if s==4:
            # Unnormalised coefficients of (I⊗U(e_j))|Phi>, scaled by sqrt(2).
            terms=[
                {(0,0):[(1,0)],(1,1):[(1,0)]},
                {(0,1):[(1,n//4)],(1,0):[(1,n//4)]},
                {(0,1):[(1,0)],(1,0):[(-1,0)]},
                {(0,0):[(1,n//4)],(1,1):[(-1,n//4)]}
            ][j]
        else:
            # U(v_j) includes a factor 1/sqrt(2) and Bell normalization
            # another 1/sqrt(2). Scale Bell coefficients by 4.
            z=j*n//s
            terms={
                (0,0):[(1,z),(1,-z),(1,2*z),(-1,-2*z)],
                (1,1):[(1,z),(1,-z),(-1,2*z),(1,-2*z)],
                (0,1):[(1,z),(-1,-z),(1,2*z),(1,-2*z)],
                (1,0):[(1,z),(-1,-z),(-1,2*z),(-1,-2*z)]
            }
        for (d,a),cs in terms.items():
            for coeff,exp in cs:
                A[a,:,:,:,d,j]+=coeff*phase(n,base[:,:,:,j]+exp)
    A=A.reshape(2,s,s,2*s,s,A.shape[-1])
    for T in combinations(range(5),2):
        check_gram(A,n,T,(2 if s==4 else 16)*s**4)
    print(f"five-body (2,{s},{s},{2*s},{s}): all ten exact reductions PASS",flush=True)
check_eta(Field(2,2,[1,1]))
check_eta(Field(5,1,[0]))
