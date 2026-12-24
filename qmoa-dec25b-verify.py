"""Independent finite checks supporting the recovered QMOA proofs.
No giant state enumeration, theorem-wide formalization, or priority certification."""
from itertools import product, combinations
from collections import Counter, defaultdict
from math import gcd,lcm

def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return a

def rem(a,b,p=None):
    a=trim(a);b=trim(b)
    assert b[-1]==1
    while len(a)>=len(b) and any(a):
        d=len(a)-len(b);c=a[-1]
        for i,v in enumerate(b):
            a[d+i]-=c*v
            if p:a[d+i]%=p
        a=trim(a)
    return a

def poly_gcd(a,b,p):
    while any(b):
        b=[x*pow(b[-1],-1,p)%p for x in b]
        a,b=b,rem(a,b,p)
    return [x*pow(a[-1],-1,p)%p for x in a]

cubics=[list(c)+[1] for c in product(range(3),repeat=3) if all(sum(v*x**i for i,v in enumerate(list(c)+[1]))%3 for x in range(3))]
P=cubics+[[2,0,0,1],[1,0,0,1]] # (X-1)^3 and (X-2)^3 in F3
Q=[[0,0,0,1],[1,0,1]]
assert len(cubics)==8 and all(poly_gcd(a,b,3)==[1] for a,b in combinations(P+Q,2))
cnt=0
for n in range(4,11):
 for k in range(2,n//2+1):
  H=3*k+3;B=3*(n-k+1)+3;T=3*(k-1)
  for retain in (False,True):
   for cut in combinations(range(n+2),k-int(retain)):
    I=sum(i<n for i in cut);J=[i-n for i in cut if i>=n]
    traced=3*(n-I)+sum([1,2][j] for j in range(2) if j not in J)
    assert traced>=(B if retain else H)
    retained=3*I+sum([3,2][j] for j in J) if retain else 3*I+3+sum([2,0][j] for j in J)
    assert retained<=(T if retain else H)
    cnt+=1
print('PASS: 10 core coprime F3 cubics, two auxiliaries; CRT degree bounds for',cnt,'cut patterns.')

# sixth-root phase matrix data. A row is encoded as a point in H^2.
E10=['0000','0303','0235','0532','0523','0220','0404','0101','0143','0440']
E11=['0000','0213','0415','0512','0125','0442','0200','0242','0534','0345','0042']
E13=['0000','0224','0442','0402','0042','0145','0305','0121','0235','0505','0424','0042','0312']
E14=['00000','02402','04220','03530','00233','01034','04342','04315','01001','00200','03503','04253','02435','00033']
P4=[divmod(i,4) for i in range(16)]
def mul4(a,b):
 z=0
 while b:
  if b&1:z^=a
  a<<=1
  if a&4:a^=7
  b>>=1
 return z
def check6(rows,cols,E):
 assert len(rows)==len(E)
 groups=0
 for j,k in combinations(range(len(cols)),2):
  du=cols[j][0]^cols[k][0];dv=cols[j][1]^cols[k][1]
  fibers=defaultdict(list)
  for i,(u,a) in enumerate(rows):
   w=mul4(u,dv)^mul4(a,du)
   fibers[w].append((int(E[i][j])-int(E[i][k]))%6)
  for ex in fibers.values():
   v=[ex.count(i) for i in range(6)]
   assert rem(v,[1,-1,1])==[0],(j,k,ex)
   groups+=1
 return groups
# In the four-column case only multiplication by 0,1 is used, so H need not be a subfield.
cols=[(0,0),(0,1),(1,0),(1,1)]
for ids,E in [(list(range(6,16)),E10),(list(range(1,9))+[11,13,15],E11),(list(range(1,14)),E13)]:
 print('PASS:',len(ids),'rows, exact determinant fibers',check6([P4[i] for i in ids],cols,E))
print('PASS: fourteen-row matrix, exact determinant fibers',check6(P4[1:15],[P4[i] for i in [0,1,2,4,5]],E14))
for r,s in product(range(2),repeat=2):
 if r or s: assert (r*r+s*s+r*s)%2==1

# Verify all possible anti-diagonal residual coefficient matrices in bounded sizes.
def rank2(rows,b):
 rows=list(rows);r=0
 for j in range(b):
  pi=next((i for i in range(r,len(rows)) if rows[i]>>j&1),None)
  if pi is not None:
   rows[pi],rows[r]=rows[r],rows[pi]
   for i in range(r+1,len(rows)):
    if rows[i]>>j&1:rows[i]^=rows[r]
   r+=1
 return r
anti=0
for b in range(2,11):
 for coeff in product(range(2),repeat=b-1):
  rows=[]
  for u in range(b):
   rows.append(sum(((int(u+v==b-1) ^ (coeff[u+v] if u+v<b-1 else 0))<<v) for v in range(b)))
  assert rank2(rows,b)==b
  anti+=1
print('PASS:',anti,'binary anti-diagonal residual matrices invertible (b=2..10).')

# GF(25) represented as a+b*tau, tau^2=2.
def add(a,b):return ((a%5+b%5)%5)+5*((a//5+b//5)%5)
def neg(a):return (-a%5)%5+5*((-a//5)%5) if False else ((-a%5)%5)+5*((-(a//5))%5)
def sub(a,b):return add(a,neg(b))
def mul(a,b):return ((a%5*(b%5)+2*(a//5)*(b//5))%5)+5*((a%5*(b//5)+a//5*(b%5))%5)
def power(a,e):
 x=1
 for _ in range(e):x=mul(x,a)
 return x
def inv(a):assert a;return power(a,23)
def prod(xs):
 z=1
 for x in xs:z=mul(z,x)
 return z
def tr(a):return 2*(a%5)%5
g=6;tau=5
assert power(g,3)==2
lam=list(range(1,5))+[5*i for i in range(1,5)]
Y=[mul(g,l) for l in lam];X=[inv(sub(1,y)) for y in Y]
assert len(set(X))==8 and all(x not in (0,1) for x in X)
params=Counter()
for T in combinations(range(8),3):
 D=set(range(8))-set(T);pt=prod(Y[j] for j in T);pd=prod(Y[j] for j in D)
 a,b=tr(mul(g,pd)),tr(mul(tau,pt))
 assert a*b==0;params[a,b]+=1
assert len(params)==8 and set(params.values())=={7}
# Cyclotomic polynomials in ascending coefficient order for 5, 10, 15, 20.
phis={5:[1,1,1,1,1],10:[1,-1,1,-1,1],15:[1,-1,0,1,-1,1,0,-1,1],20:[1,0,-1,0,1,0,-1,0,1]}
pairs=0
for d in range(2,6):
 order=lcm(d,5);labs=list(product(range(d),range(5)))
 for (a,b),num in params.items():
  for (j,l),(jp,lp) in combinations(labs,2):
   freq=[0]*order
   for i,h in labs:
    exp=(order//d*i*(j-jp)+order//5*(h*(l-lp)+a*h*(j-jp)+b*i*(l-lp)))%order
    freq[exp]+=1
   assert rem(freq,phis[order])==[0]
   pairs+=num
print('PASS: 56 GF(25) product conditions,',pairs,'column Gram checks across d=2..5 (counting repeated matrices).')
print('Checks establish finite algebraic ingredients, not a machine formalization of the full analytic argument.')
