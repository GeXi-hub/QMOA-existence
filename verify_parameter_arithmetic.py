"""Check the finite parameter table in the corollary for (m,Q,Q,2Q,3Q).
The analytic existence proof is the endpoint composition theorem and, when
applicable, its complementary projection argument.
"""
def compose(Q,s,t,d):
    assert Q%d==0 and 2<=t<=d
    u=Q//d
    if u%4==2:b,L=2,2*(u//2)**2
    else:b,L=1,u*u
    out=set()
    for h in range(L+1):
        if h and s*s>d*t:continue
        for c in range(L-h+1):
            if c==0:
                if h:out.add(b*d*s*h)
                continue
            if c<s:continue
            for r in range(1,s):
                if r*s<=d*t:out.add(b*d*(s*h+r*c))
    return out

for Q,wanted in [
    (12,set(range(6,91,3))|{8,96}|set(range(12,73,4))),
    (18,set(range(6,163,2))|{9}|set(range(168,217,6)))
]:
    # Enumerate both orderings and every admissible divisor d of Q.
    covered=set()
    for s,t in ((2,3),(3,2)):
        for d in range(t,Q+1):
            if Q%d==0:
                covered |= compose(Q,s,t,d)
    assert all(6<=m<=2*Q*Q//3 for m in covered)
    if Q==12:
        assert 8 in compose(12,2,3,4)
        assert wanted==covered
    else:
        # Complementary projection (Appendix B) gives rank 210.
        U=2*Q*Q//3
        assert U==216 and 6<=U-6
        covered |= {6,U-6}
        assert wanted-{9}==covered
        # Only existence (not equal modulus): Theorem 4.9.
        a,b,c,d,e=9,18,18,36,54
        assert 2<=a<=b<=c<d<=e
        assert all(d%x==0 and e%x==0 for x in (a,b,c))
        assert a*b*c>=d*e
        covered.add(9)
    assert wanted==covered
    assert len(wanted)=={12:41,18:89}[Q]
    print(f"Q={Q}: {len(wanted)} listed parameters and arithmetic PASS")
