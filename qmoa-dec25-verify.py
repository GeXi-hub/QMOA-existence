"""Exact modular checks for the two permutation-unitary identities, and range arithmetic.
No numerical optimization or general proof/priority certification."""
from itertools import product
checks=0
for q in range(2,13):
    U=lambda x: ((x[0]+x[2])%q,(sum(x))%q,(x[1]+x[2])%q)
    inv=lambda y: ((y[1]-y[2])%q,(y[1]-y[0])%q,(y[0]-y[1]+y[2])%q)
    for x in product(range(q),repeat=3):
        y=U(x)
        assert inv(y)==x
        for i in range(3):
            z=list(y);z[i]=(z[i]+1)%q
            delta=(inv(z)[2]-x[2])%q
            assert delta==(1 if i!=1 else -1)%q
        assert (y[0]-y[1]+y[2])%q==x[2]
        assert U((x[0],x[1],(x[2]+1)%q))==tuple((v+1)%q for v in y)
        # For the second recursion the first input is designated instead.
        U9=lambda v: U((v[1],v[2],v[0]))
        y9=U9(x)
        assert inv(y9)[2]==x[0]
        for i in range(3):
            xx=list(x);xx[0]=(xx[0]+1)%q
            assert U9(xx)[i]==(y9[i]+1)%q
        checks+=1
print(f"PASS: {checks} exact modular basis triples (q=2,...,12), permutation inverses and Weyl generator identities.")
for q,n in [(4,121),(5,193),(7,385),(8,505),(9,641),(10,793),(11,961)]:
    assert 8*q*q-7==n
old={8*(a+3*b+9*c) for a,b,c in product(range(5),repeat=3) if 1<=a+b+c<=4}
proposal=set(range(8,289,2))-{278,280,284,286}
assert len(old)==26 and len(proposal)==137 and old<=proposal and len(proposal-old)==111
print("PASS: arithmetic only: 7 already-recorded complete slices; 26 old q=6 points; 137 proposed even points, 111 not in old set.")
print("The proposed ternary refinements are pending proof review; arithmetic does not establish existence.")
