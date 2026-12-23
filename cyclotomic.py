"""Exact integer coefficients in Z[z]/(Phi_n(z)); z a primitive n-th root."""
from functools import lru_cache
from math import prod
import numpy as np
import sympy as S

@lru_cache(None)
def powers(n):
    z=S.Symbol("z")
    phi=S.Poly(S.cyclotomic_poly(n,z),z)
    degree=phi.degree()
    return np.array([[int(S.rem(S.Poly(z**k,z),phi).nth(i))
                      for i in range(degree)] for k in range(n)], dtype=np.int64)

def phase(n, exp):
    return powers(n)[np.asarray(exp,dtype=np.int64)%n]

def check_gram(A,n,T,norm):
    """A = unnormalised coefficient tensor. Assert d_T Tr_{T^c}|A><A|=norm I."""
    T=tuple(T)
    dims=A.shape[:-1]
    rest=tuple(i for i in range(len(dims)) if i not in T)
    d=prod(dims[i] for i in T); degree=A.shape[-1]
    roots=powers(n)
    M=A.transpose(T+rest+(len(dims),)).reshape(d,-1,degree)
    max_a=int(np.max(np.abs(M)))
    max_r=int(np.max(np.abs(roots)))
    assert (d*degree**2*M.shape[1]*max_a**2*max_r+abs(int(norm)))<2**63
    G=np.zeros((d,d,degree),dtype=np.int64)
    for i in range(degree):
        if not np.any(M[:,:,i]): continue
        for j in range(degree):
            if not np.any(M[:,:,j]): continue
            B=M[:,:,i]@M[:,:,j].T
            for k,c in enumerate(roots[(i-j)%n]):
                if c: G[:,:,k]+=int(c)*B
    expect=np.zeros_like(G);expect[:,:,0]=int(norm)*np.eye(d,dtype=np.int64)
    assert np.array_equal(d*G,expect),(dims,T)
