"""Independent exact finite check of the V40 partial-CRT theorem's example.
Checks support/rank and exact character cancellation conditions, not exponentially
large state marginals or a new existence theorem."""
from itertools import combinations,product
p=3; e=3;k=3;n=6;r=1;c=4;B=2;s=2
q=p**e;a=p**r*c
# monic irreducible cubics (no root in F3)
polys=[list(reversed(v))+[1] for v in product(range(3),repeat=3)
       if all((x**3+v[0]*x*x+v[1]*x+v[2])%3!=0 for x in range(3))][:6]
Q=[0,0,0,1];A=[0,1]
assert len(set(map(tuple,polys)))==6 and 3*4*2<=27 and 3*4*4>27

def rank(mat, cols):
    mat=[list(row) for row in mat];i=0
    for j in range(cols):
        t=next((t for t in range(i,len(mat)) if mat[t][j]%p),None)
        if t is None:continue
        mat[i],mat[t]=mat[t],mat[i]
        a=pow(mat[i][j]%p,-1,p)
        mat[i]=[x*a%p for x in mat[i]]
        for t in range(i+1,len(mat)):
            a=mat[t][j]%p
            mat[t]=[(x-a*y)%p for x,y in zip(mat[t],mat[i])]
        i+=1
        if i==len(mat):return i
    return i

def rem(f,g):
    f=f[:]
    while len(f)>=len(g):
        a=f[-1]%3
        i=len(f)-len(g)
        for j,t in enumerate(g):f[i+j]=(f[i+j]-a*t)%3
        f.pop()
    return f+[0]*(len(g)-1-len(f))

def rows(mods,d):
    columns=[]
    for i in range(d):
        f=[0]*i+[1]
        columns.append(sum((rem(f,g) for g in mods),[]))
    return list(zip(*columns))

h=n*e+r-(k-1)*e
retained=erased=0
for size in (k,k-1):
    for T in combinations(range(n+1),size):
        mods=[Q if j==n else polys[j] for j in T]
        d=k*e if size==k else (k-1)*e
        assert rank(rows(mods,d),d)==sum(len(g)-1 for g in mods)
        retained+=1
        if size==k-1:
            erased_mod=[A if j==n else polys[j] for j in range(n+1) if j not in T]
            assert rank(rows(erased_mod,h),h)==h
            erased+=1
        else:
            erased_mod=[polys[j] for j in range(n) if j not in T]
            assert rank(rows(erased_mod,k*e),k*e)==k*e
            erased+=1
# Averaged Fourier phase factors: all eight xB+b indices distinct modulo 9.
spect=[x*B+b for x in range(c) for b in range(B)]
assert len(set(i%(p**s) for i in spect))==len(spect)
# Cyclotomic cancellation is exact: for each nonzero difference, its p^s character sum telescopes.
phase=0
for u,v in combinations(spect,2):
    d=(u-v)%(p**s)
    assert d
    coeff=[0]*9
    for t in range(9):coeff[(t*d)%9]+=1
    # Phi_9(X)=X^6+X^3+1; reduce exactly over integers.
    for j in range(8,5,-1):
        z=coeff[j]
        coeff[j]=0;coeff[j-3]-=z;coeff[j-6]-=z
    assert not any(coeff)
    phase+=1
assert p**(h-k*e+e)*B==4374
print(f'{retained} CRT retained surjectivity ranks; {erased} erased injectivity ranks; {phase} nonzero character differences; L=4374: PASS')
print('Polynomials ascending coefficients:',polys)
