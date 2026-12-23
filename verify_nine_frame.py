import numpy as np
import sympy as S
from itertools import combinations,product
# Exact nine-vector frame, same-group inner products and Pauli traces.
R=S.Matrix([[1,0,0,0],[0,1,0,0],[0,0,-S.Rational(1,2),-S.sqrt(3)/2],[0,0,S.sqrt(3)/2,-S.Rational(1,2)]])
e=[S.eye(4)[:,i] for i in range(4)]
vs=e[1:]; groups=[0,0,0]
u=S.sqrt(3)/2*e[0]+e[2]/2
w=S.sqrt(S.Rational(5,12))*e[1]+S.sqrt(S.Rational(7,12))*e[3]
for j in range(3):
    vs.extend([R**j*u,R**j*w]); groups.extend([j+1,j+1])
assert S.simplify(sum((v*v.T for v in vs),S.zeros(4)))==S.Rational(9,4)*S.eye(4)
for i,j in product(range(9),repeat=2):
    if groups[i]==groups[j]: assert S.simplify(vs[i].dot(vs[j]))==int(i==j)
I=S.eye(2); X=S.Matrix([[0,1],[1,0]]); Y=S.Matrix([[0,-S.I],[S.I,0]]); Z=S.diag(1,-1)
Ps=[I,X,Z,X*Z]
for i,j in product(range(4),repeat=2): assert S.trace(Ps[i].H*Ps[j])==2*int(i==j)
def U(v): return v[0]*I+S.I*(v[1]*X+v[2]*Y+v[3]*Z)
Us=[U(v) for v in vs]
for M in Us: assert S.simplify(M.H*M)==I
# Vectorization of I⊗U applied to Phi2, exact.
bs=[S.Matrix(list(M.T))/S.sqrt(2) for M in Us]
assert S.simplify(sum((b*b.H for b in bs),S.zeros(4)))==S.eye(4)*S.Rational(9,4)
for i,j in product(range(9),repeat=2):
    if i!=j and groups[i]==groups[j]: assert S.simplify((bs[j].H*bs[i])[0])==0
print('Exact frame / unitarity / group orthogonality / averaged Bell projectors: PASS',flush=True)
