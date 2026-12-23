import numpy as np
import sympy as S
from itertools import combinations
dims=(3,3,4,4,4)
pairs=list(combinations(range(5),2))
F=[0,2,3,1];T=[0,0,1,1];pq=[(0,1),(2,3),(2,0),(1,2),(3,0),(3,3),(1,0),(3,2),(3,1)]
# Exact Gaussian integers represented as pairs of Python integers.
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,n):return (n*a[0],n*a[1])
one=(1,0);neg=(-1,0);ii=(0,1);ni=(0,-1)
U2=[[one,one,ii,ni],[ii,ii,one,neg],[ii,ni,neg,neg],[neg,one,ii,ii]]
V2=[[one,one,ii,ni],[one,one,ni,ii],[ni,ii,one,one],[ii,ni,one,one]]
def matvec(M,v):
 out=[]
 for row in M:
  t=(0,0)
  for a,b in zip(row,v):t=add(t,mul(a,b))
  out.append(t)
 return out
def dperm(d,p,v):return [mul(d[j],v[p[j]]) for j in range(4)]
def residual(x):
 x=list(map(int,x));u=(x[0],0);v=(x[1],x[5]);h=(x[2],x[6]);k=(x[3],x[7]);m=(x[4],x[8])
 r=[None]*9;r0=[u,v,scale(u,-1),mul(ni,v)];r1=[h,k,m,add(scale(h,-1),mul(ii,add(k,m)))]
 r[0]=[scale(z,2) for z in r0];r[1]=[scale(z,2) for z in r1]
 r[2]=dperm([one,ni,neg,ni],[2,3,0,1],r[1]);r[3]=dperm([one,neg,one,neg],[3,0,1,2],r[1]);r[6]=dperm([one,ni,one,ii],[1,2,3,0],r[1]);r[4]=matvec(U2,r1);r[5]=[mul(ni,z) for z in matvec(V2,r0)];r[7]=[scale(z,-1) for z in dperm([one,ii,neg,ii],[2,3,0,1],r[5])];r[8]=dperm([one,ii,neg,ii],[2,3,0,1],r[4])
 I=np.zeros(dims,dtype=np.int64);J=np.zeros(dims,dtype=np.int64)
 for j,(p,q) in enumerate(pq):
  a,b=divmod(j,3);tc=[0,q,F[q],F[F[q]]]
  for c in range(4):
   for s in range(4):
    coord=(a,b,c,c^s,c^F[s]^p);sgn=(-1)**T[tc[c]];I[coord],J[coord]=scale(r[j][s],sgn)
 # The following explicit bound ensures that every int64 matrix operation is exact.
 assert 2*max(dims)**2*I.size*max(int(np.abs(I).max()),int(np.abs(J).max()))**2+16<2**63
 result=[]
 for p in pairs:
  rest=tuple(i for i in range(5) if i not in p);n=dims[p[0]]*dims[p[1]]
  R=I.transpose(p+rest).reshape(n,-1);V=J.transpose(p+rest).reshape(n,-1)
  result.append((n*(R@R.T+V@V.T)-16*np.eye(n,dtype=int), n*(V@R.T-R@V.T)))
 return result
es=np.eye(9,dtype=int);pts=[np.zeros(9,dtype=int)]+list(es)+[es[i]+es[j] for i,j in combinations(range(9),2)]
Ms=[residual(x) for x in pts]
G=np.array([[m[0][0][0,0],m[0][0][1,1],m[1][1][0,6],m[2][1][0,7],m[3][0][0,5],m[7][0][0,0],m[7][0][0,6],m[9][0][0,0],m[9][0][0,6]] for m in Ms]).T
# Compare independently with the appendix's nine displayed polynomials.
def pol(x):
 a,b,c,d,e,f,g,h,i=x
 p1=a*a+b*b+f*f
 p2=c*c+c*(h+i)+d*d+d*e-d*g+e*e-e*g+g*g+h*h+h*i+i*i
 p3=a*(-d-e+g+h)-b*(c+i)+c*(d+i)+d*i+e*(f-g-h)-f*g+g*h
 p4=a*(-g+i)-b*(c+i)-c*(e+h)-d*(d+e-g)+e*f-f*g-g*i-h*(h+i)
 p5=a*(-c+d-h-i)-b*(c+i)+c*(d-i)+d*i+e*(f+g-h)-f*g+g*h
 p6=2*a*a+3*c*c+4*c*h+2*c*i+4*d*(d+e-g)+3*e*e-2*e*g+3*g*g+4*h*h+4*h*i+3*i*i
 p7=a*a+c*(c-2*d-2*e+2*h)-2*d*(e+g+i)-e*e+2*e*h+g*(g-2*h-2*i)-2*h*i-i*i
 p8=p6+2*b*b+2*f*f+4*c*i-4*e*g
 p9=a*(a+2*b-2*f)+c*(c+4*d+2*i)+4*d*i+e*(e-2*g-4*h)+g*(g+4*h)+i*i
 return [z*l+k for z,l,k in zip([p1,p2,p3,p4,p5,p6,p7,p8,p9],[288,288,96,96,96,64,32,64,32],[-16,-16,0,0,0,-16,0,-16,0])]
assert np.array_equal(G,np.array([pol(x) for x in pts]).T)
assert np.all((G[0]+2*G[1])%3==0)
N=(G[0]+2*G[1])//3;zero=np.zeros(len(pts),dtype=int)
def B(g,h):return [g,2*N-g,2*(N-g),-2*(N-g),h,-h,2*h,-2*h]
allowed=[[G[0],G[1]],[N,G[2],-G[2]],[N,G[3],-G[3]],[N,G[4],-G[4]],[N,G[2],-G[2]],[N,G[4],-G[4]],[N,G[3],-G[3]],B(G[5],G[6]),B(G[5],G[6]),B(G[7],G[8])]
counts=[]
for k,allow in enumerate(allowed):
 allow={tuple(y) for y in allow+[zero]}
 v=np.array([m[k] for m in Ms]);row=[]
 for j in range(2):
  a=v[:,j].reshape(46,-1).T
  assert all(tuple(z) in allow for z in a),(k,j)
  row.append(int(np.count_nonzero(np.any(a!=0,axis=1))))
 counts.append(row)
assert counts==[[9,0],[20,16],[20,16],[36,0],[20,16],[20,16],[20,16],[56,40],[56,40],[56,40]]
print('46-point exact coefficient verification and polynomial counts: PASS',flush=True)
x=S.symbols('x:9');g=S.Matrix(pol(x));D0=10**12;n=S.Matrix([130965573326,-16449878561,-11174421667,45167380012,-152855686198,195276664387,-119427079701,138298157525,84718376436])
sub=dict(zip(x,n));K=g.jacobian(x).subs(sub);b=S.Matrix([S.expand(z).subs(sub)+(D0**2-1)*z.subs(dict(zip(x,[0]*9))) for z in g])
det=K.det();assert det%101==54
adj=K.adjugate();aa=max(sum(abs(v) for v in adj.row(i)) for i in range(9));bb=max(abs(v) for v in adj*b)
assert 40*D0*aa<9*abs(det) and 2*bb<abs(det)
assert (10**6*D0*aa//abs(det),10**6*bb//abs(det))==(220229,470976)
assert max(sum(abs(S.diff(z,xi,xj)) for xi in x for xj in x) for z in g)==6912
print('Integer determinant, inverse bounds, residual bounds, Hessian: PASS',flush=True)
