from collections import defaultdict
from itertools import product, combinations
from math import lcm, prod
import sympy as sp

def check_phase(name,dims,terms,m,norm2=None):
    terms=list(terms); assert len({p for p,e in terms})==len(terms)
    norm2=norm2 or len(terms); assert norm2==len(terms)
    X=sp.Symbol('X'); mod=sp.Poly(sp.cyclotomic_poly(m,X),X); d=mod.degree()
    roots=[tuple(int(sp.rem(sp.Poly(X**i,X),mod).nth(k)) for k in range(d)) for i in range(m)]
    for T in combinations(range(5),2):
        comp=[i for i in range(5) if i not in T]; groups=defaultdict(list); diag=defaultdict(int); gram=defaultdict(lambda:[0]*d)
        for p,e in terms:
            a=tuple(p[i] for i in T); b=tuple(p[i] for i in comp); groups[b].append((a,e)); diag[a]+=1
        D=prod(dims[i] for i in T); assert len(diag)==D and all(v*D==norm2 for v in diag.values()),(name,T,'diagonal')
        for group in groups.values():
            for (a,e),(b,f) in combinations(group,2):
                if a==b: raise AssertionError('duplicate')
                if b<a: a,b,e,f=b,a,f,e
                g=gram[a,b]
                for k,v in enumerate(roots[(e-f)%m]): g[k]+=v
        assert all(not any(v) for v in gram.values()),(name,T,'off diagonal')
    print(name,len(terms),'10/10 exact',flush=True)

def field(b):
    if b!=4:return lambda a,c:(a+c)%b,lambda a,c:(a*c)%b
    def mul(a,c):
        r=0
        while c:
            if c&1:r^=a
            c>>=1;a<<=1
            if a&4:a^=7
        return r
    return lambda a,c:a^c,mul

tables={4:[('1010','1001','0212'),('0000','1100','1001'),('2020','1202','1100')],5:[('20210','02102','10022'),('22102','22102','01002'),('21021','12102','21100')],7:[('1202020','1010102','1221001'),('2000001','1000002','1112000'),('0101012','1020202','0110220')]}
for b in (4,5,7):
    add,mul=field(b);lam=2;beta=3 if b==4 else 2
    def terms():
        for j,x,t,i,k in product(range(3),range(b),range(b),range(2),range(2)):
            u,v,w=[int(s[t]) for s in tables[b][j]]; ell=(i+k)%2
            yield (j,add(t,mul(beta,j)),2*x+i,2*add(x,t)+k,2*add(add(mul(lam,x),t),j)+ell),i*u+k*v+ell*w
    check_phase('Appendix F: (3,b,2b,2b,2b), b='+str(b),(3,b,2*b,2*b,2*b),terms(),3)
for g in range(2,11):
    m=lcm(2,g)
    def terms():
        for z,h,ell,x,r,t in product(range(2),range(2),range(3),range(3),range(g),range(g)):
            u=(z+(0,0,1)[ell])%2;k=(-1)**h*t;f=-2*t*t+2*k
            yield (z,h*g+t,3*r+x,3*((r+u+t)%g)+(x+ell)%3,3*((r+2*u+2*t+h)%g)+(x+2*ell)%3), (m//2)*((0,1,0)[ell]*z+u*h)+(m//g)*(k*r+f*u)
    check_phase('Lemma 3.4, g='+str(g),(2,2*g,3*g,3*g,3*g),terms(),m)
H=[[4,1,0,5,0,1],[1,1,5,1,1,5],[4,3,4,5,2,5],[5,3,1,1,1,3],[0,3,4,3,0,1],[1,3,1,5,5,5]]
for r,s in product(range(6),repeat=2):
    hist1=[0]*6;hist2=[0]*6
    for u,v in product(range(6),repeat=2):
        hist1[(H[v][u]-H[(v+s)%6][(u+r)%6])%6]+=1
        hist2[(H[v][u]-H[(v-s)%6][(u+r)%6]-r*v-s*u)%6]+=1
    if (r,s)==(0,0): assert hist1==hist2==[36,0,0,0,0,0]
    elif r%2==s%2==0: assert hist1==hist2==[12,0,12,0,12,0]
    else: assert hist1==[6]*6 and hist2==[0,12,0,12,0,12]
print('q=6: 72 phase histograms exact')
u=[0,0,1,4,2,1,3,4,3,2];A=[2,0,1,1,2,0,1,0,3,0];B=[2,3,2,1,0,2,3,0,1,0];C=[3,3,1,1,0,3,1,3,1,0]
for ell,k in product((2,3,4),range(2)):
    groups=defaultdict(list)
    for j in range(10):
        alpha,a=divmod(j,5);xi=alpha^k
        nu,p={2:(a+xi,B[j]+C[j]*xi),3:(u[j],A[j]+C[j]*xi),4:(u[j]-a,A[j]+(1-2*k)*B[j]+(1-k)*C[j])}[ell]
        groups[nu%5].append(p%4)
    assert len(groups)==5 and all(len(v)==2 and (v[0]-v[1])%4==2 for v in groups.values())
print('q=10: 30 phase pairs exact')
