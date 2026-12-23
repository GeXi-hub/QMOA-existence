"""Exact symbolic verification of the nine-vector frame in I35 appendix, not numerical approximations.
Requires sympy (pip install sympy).
"""
import sympy as s
from itertools import combinations
R=s.eye(4)
R[2:4,2:4]=s.Matrix([[-s.Rational(1,2),-s.sqrt(3)/2],[s.sqrt(3)/2,-s.Rational(1,2)]])
E=[s.eye(4)[:,i] for i in range(4)]
groups=[E[1:]]+[[R**j*(s.sqrt(3)*E[0]/2+E[2]/2),R**j*(s.sqrt(s.Rational(5,12))*E[1]+s.sqrt(s.Rational(7,12))*E[3])] for j in range(3)]
V=sum(groups,[])
assert len(V)==9
assert all(s.simplify(v.dot(v))==1 for v in V)
assert all(s.simplify(x.dot(y))==0 for g in groups for x,y in combinations(g,2))
assert s.simplify(sum((v*v.T for v in V),s.zeros(4)))==s.Rational(9,4)*s.eye(4)
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-s.I],[s.I,0]]);Z=s.diag(1,-1)
def U(v):return v[0]*I+s.I*(v[1]*X+v[2]*Y+v[3]*Z)
operators=[U(v) for v in V]
assert all(s.simplify(u.H*u)==I for u in operators)
for T in [I,X,Y,Z]:
    assert s.simplify(sum((u*T*u.H for u in operators),s.zeros(2))/9)==s.trace(T)*I/2
print("PASS: nine unit vectors, within-group orthogonality, exact 9/4 tight-frame identity, and Pauli-basis twirl.")
