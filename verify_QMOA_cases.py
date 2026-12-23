import itertools as it
import numpy as np
pairs=list(it.combinations(range(5),2))
# All Gram operations use integer arithmetic in Z[z]/(z^8+1) or Z[w]/(w^2+w+1).
def mul8(a,b):
 c=np.zeros(8,dtype=np.int64)
 for i,j in it.product(range(8),repeat=2):c[(i+j)%8]+=(-1)**((i+j)//8)*a[i]*b[j]
 return c
def z(k):
 a=np.zeros(8,dtype=np.int64);a[k%8]=(-1 if (k//8)%2 else 1);return a
I=z(4);C=z(1)+z(-1);S=mul8(z(1)-z(-1),z(-4));H=z(2)+z(-2);one=z(0)
K0=[[S,-mul8(I,S),-C,-mul8(I,C)],[C,-mul8(I,C),mul8(I,S),-S],[H,mul8(I,H),-one+I,one+I]]
K1=[[S,mul8(I,S),C,-mul8(I,C)],[-C,-mul8(I,C),mul8(I,S),S],[-H,mul8(I,H),-one+I,-one-I]]
K=[K0,K1];u=[0,0,1];v=[0,1,1];alpha=[0,2,3,1]
A=np.zeros((2,3,4,4,4,8),dtype=np.int64)
for a,b,e,d in it.product(range(2),range(3),range(4),range(4)):
 sign=-1 if v[b] and e>=2 else 1
 A[a,b,e^u[b],e^d,e^alpha[d]]=sign*K[a][b][d]
assert 64*192*A.size*int(np.abs(A).max())**2<2**63
for P in pairs:
 rest=tuple(i for i in range(5) if i not in P);D=A.shape[P[0]]*A.shape[P[1]];B=A.transpose(P+rest+(5,)).reshape(D,-1,8);G=np.zeros((D,D,8),dtype=np.int64)
 for j,k in it.product(range(8),repeat=2):
  diff=j-k;G[:,:,diff%8]+=(-1 if (diff//8)%2 else 1)*(B[:,:,j]@B[:,:,k].T)
 target=np.zeros_like(G);target[:,:,0]=192*np.eye(D,dtype=np.int64)
 assert np.array_equal(D*G,target),('23444',P)
print('Exact 23444: all 10 marginals PASS')
W=np.array([[1,0],[0,1],[-1,-1]],dtype=np.int64)
def audit3(A,N,name):
 assert 4*N*A.size*int(np.abs(A).max())**2<2**63
 for P in pairs:
  rest=tuple(i for i in range(5) if i not in P);D=A.shape[P[0]]*A.shape[P[1]];B=A.transpose(P+rest+(5,)).reshape(D,-1,2);a,b=B[:,:,0],B[:,:,1]
  G0=a@a.T+b@b.T-a@b.T;G1=b@a.T-a@b.T
  assert np.array_equal(D*G0,N*np.eye(D,dtype=np.int64)) and np.all(G1==0),(name,P)
 print('Exact '+name+': all 10 marginals PASS')
A=np.zeros((3,6,8,8,8,2),dtype=np.int64)
for a,b in it.product(range(3),repeat=2):
 for x in it.product(range(2),repeat=10):
  Q=x[0]*(x[2]+x[6]+x[8]+x[9])+x[1]*x[6]+x[2]*x[5]+x[3]*(x[4]+x[7]+x[9])+x[5]*x[7]+x[6]*x[8]
  f=[0,x[5],x[0]+x[6]][a];h=[0,x[1]+x[2],x[3]][b]
  exp=(a*b+a*x[1]+b*x[4]+(a+b)*x[7])%3
  ix=lambda j:4*x[j]+2*x[j+1]+x[j+2]
  A[a,2*b+x[0],ix(1),ix(4),ix(7)]=(-1)**(Q+f+h)*W[exp]
audit3(A,9216,'36888')
A=np.zeros((2,3,3,3,6,2),dtype=np.int64)
for a,b,x,y in it.product(range(2),range(2),range(3),range(3)):
 f=((b-x)*y*y-(a+b+a*b)*y)%3
 A[a,x,y,(x+y+b)%3,3*b+(x-y+a)%3]=(-1)**(a*b)*W[f]
audit3(A,36,'23336')
