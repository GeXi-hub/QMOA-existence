"""Exact tests of the recovered theorem: (m,aQt,Qs,Qu,Qtsu).
The graph-state half is governed by the cross-trace lemma. Here verify the
entire auxiliary tensor identities, without building the much larger G_j tensor.
"""
from itertools import product,combinations
from math import lcm
import numpy as np
from cyclotomic import phase,check_gram

def verify(a,h,t,u,M):
    s=a*a*h;S=t*s*u
    assert M>=max(s*h,t*t,u*u)
    n=lcm(a,s,t,u,M)
    # Coordinates (j,l,p,i,x,k, v_t,v_s,v_u); combine p,i and v_t,v_s,v_u.
    shape=(M,a,a,t,s,u,t,s,u)
    j,l,p,i,x,k,v1,v2,v3=np.ogrid[tuple(slice(d) for d in shape)]
    exp=(n//a)*p*l+(n//s)*x*(p+a*l)
    exp=exp+(n//t)*v1*i+(n//s)*v2*x+(n//u)*v3*k
    exp=exp+(n//M)*j*(v1+t*i+v2+s*(x%h)+v3+u*k)
    A=phase(n,exp).reshape(M,a,a*t,s,u,S,-1)
    norm=a*S*S
    # Retaining l and one auxiliary subsystem proves all l,l' cross traces.
    for jj in range(M):
        for T in range(1,5):
            check_gram(A[jj],n,(0,T),a*norm)
    # Trace j,l; check every averaged auxiliary pair.
    for T in combinations(range(2,6),2):
        check_gram(A,n,T,M*a*norm)
    print(f"Restored theorem a={a},h={h},t={t},u={u},M={M}: "
          f"all {4*M} cross-trace matrices and 6 averaged pairs PASS",flush=True)

verify(2,1,2,2,8)
verify(2,1,2,2,9)
verify(2,2,2,2,16)
