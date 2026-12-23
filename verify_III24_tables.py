#!/usr/bin/env python3
"""Exact, offline checks of the integer tables in the V24 manuscript.
Python 3, standard library only. No floating-point calculations.
"""
from pathlib import Path
import itertools as it
import re
from collections import Counter, defaultdict
D=Path(__file__).resolve().parent
main='M=\\begin{pmatrix}\n 0&1&0&1&3&3\\\\3&3&1&5&2&4\\\\2&1&3&1&2&3\\\\\n 1&1&2&0&3&5\\\\5&3&2&3&2&5\\\\4&4&1&5&5&1\n \\end{pmatrix}\n取 $p=5$、$j=5\\alpha+a$，各参数如下。\n\\[\n\\begin{array}{c|rrrrrrrrrr}\n j&0&1&2&3&4&5&6&7&8&9\\\\\\hline\n u_j&0&0&1&4&2&1&3&4&3&2\\\\\n A_j&2&0&1&1&2&0&1&0&3&0\\\\\n B_j&2&3&2&1&0&2&3&0&1&0\\\\\n C_j&3&3&1&1&0&3&1&3&1&0\n\\end{array}\n当 $p=7$，取 $\\gamma=3$（其阶为6），$c_1=2,c_2=5$。长圈上的 $L$ 型非零元素依次为 $1,3,2,6,4,5$，再返回1。按照上述 $d,Z,X$ 的递推（初值均取正文指定的值）得到以下参数；以 $j=7\\alpha+a$ 编号。\n\\[\n\\begin{array}{c|rrrrrrr|rrrrrrr}\n j&0&1&2&3&4&5&6&7&8&9&10&11&12&13\\\\\\hline\n u_j&0&5&4&6&1&3&5&0&2&3&1&6&4&2\\\\\n A_j&0&1&1&0&0&1&3&3&0&1&2&2&1&2\\\\\n B_j&0&2&1&2&3&2&1&1&3&2&1&0&1&2\\\\\n C_j&1&2&2&0&0&2&2&3&0&2&0&0&2&0\n\\end{array}'
supp='\\begin{array}{rrrrrrrrrr}\n0 & 7 & 9 & 10 & 17 & 18 & 29 & 38 & 40 & 47\\\\\n53 & 59 & 60 & 70 & 77 & 80 & 87 & 91 & 92 & 99\\\\\n100 & 105 & 106 & 113 & 114 & 126 & 129 & 134 & 155 & 156\\\\\n160 & 167 & 169 & 174 & 179 & 180 & 186 & 189 & 192 & 199\\\\\n203 & 204 & 209 & 214 & 218 & 221 & 226 & 229 & 248 & 255\n\\end{array}\n以下四组并列，每组26行，共104个三元组。\n\\begin{center}\\small\\setlength{\\tabcolsep}{4pt}\n\\begin{tabular}{rrr|rrr|rrr|rrr}\\toprule\n$a$&$b$&$c$&$a$&$b$&$c$&$a$&$b$&$c$&$a$&$b$&$c$\\\\\\midrule\n0 & 1005 & 1194 & 137 & 744 & 1262 & 258 & 686 & 1097 & 377 & 603 & 1173\\\\\n13 & 699 & 1287 & 142 & 531 & 1312 & 260 & 584 & 1250 & 383 & 972 & 1432\\\\\n20 & 581 & 1277 & 144 & 650 & 1034 & 265 & 612 & 1379 & 389 & 723 & 1165\\\\\n25 & 636 & 1451 & 151 & 878 & 1291 & 271 & 991 & 1234 & 392 & 625 & 1085\\\\\n33 & 836 & 1133 & 154 & 898 & 1516 & 272 & 570 & 1418 & 401 & 617 & 1479\\\\\n39 & 911 & 1453 & 157 & 676 & 1102 & 278 & 752 & 1253 & 412 & 847 & 1461\\\\\n42 & 793 & 1485 & 160 & 552 & 1042 & 283 & 741 & 1159 & 418 & 567 & 1356\\\\\n44 & 919 & 1145 & 173 & 715 & 1364 & 285 & 886 & 1281 & 420 & 849 & 1483\\\\\n51 & 775 & 1065 & 180 & 872 & 1222 & 291 & 813 & 1438 & 425 & 869 & 1117\\\\\n53 & 546 & 1459 & 185 & 759 & 1441 & 293 & 858 & 1299 & 431 & 671 & 1384\\\\\n56 & 592 & 1061 & 194 & 1013 & 1471 & 296 & 947 & 1058 & 432 & 780 & 1344\\\\\n62 & 598 & 1030 & 197 & 953 & 1130 & 302 & 834 & 1311 & 438 & 841 & 1246\\\\\n65 & 542 & 1141 & 200 & 824 & 1426 & 305 & 590 & 1270 & 443 & 765 & 1447\\\\\n70 & 751 & 1105 & 207 & 694 & 1274 & 311 & 992 & 1265 & 445 & 961 & 1082\\\\\n75 & 549 & 1138 & 209 & 734 & 1392 & 314 & 788 & 1414 & 451 & 800 & 1150\\\\\n76 & 681 & 1336 & 214 & 658 & 1473 & 316 & 929 & 1420 & 452 & 922 & 1093\\\\\n82 & 970 & 1497 & 219 & 605 & 1391 & 327 & 891 & 1524 & 457 & 560 & 1070\\\\\n85 & 939 & 1491 & 220 & 647 & 1404 & 330 & 855 & 1090 & 462 & 940 & 1073\\\\\n88 & 893 & 1324 & 225 & 778 & 1163 & 339 & 573 & 1121 & 464 & 948 & 1428\\\\\n95 & 762 & 1202 & 230 & 880 & 1403 & 350 & 769 & 1171 & 471 & 1016 & 1380\\\\\n98 & 518 & 1528 & 235 & 985 & 1493 & 352 & 579 & 1368 & 474 & 821 & 1114\\\\\n111 & 700 & 1177 & 236 & 958 & 1465 & 358 & 980 & 1153 & 477 & 799 & 1332\\\\\n118 & 523 & 1503 & 242 & 978 & 1504 & 363 & 559 & 1214 & 487 & 786 & 1408\\\\\n123 & 653 & 1301 & 245 & 664 & 1257 & 365 & 934 & 1054 & 490 & 738 & 1110\\\\\n131 & 689 & 1126 & 248 & 867 & 1183 & 370 & 661 & 1078 & 499 & 710 & 1293\\\\\n132 & 967 & 1399 & 255 & 675 & 1226 & 372 & 640 & 1190 & 510 & 860 & 1305\\\\\\bottomrule\n\\end{tabular}'
def nums(s): return list(map(int,re.findall(r'\d+',s)))
def check_code(C,A):
    n=len(A); E=[1<<(n-1-i) for i in range(n)]
    assert len(C)==len(set(C))
    assert all(not A[i]&E[i] for i in range(n))
    assert all(bool(A[i]&E[j])==bool(A[j]&E[i]) for i,j in it.combinations(range(n),2))
    errs=set(E+A+[e^a for e,a in zip(E,A)])
    count=0
    for x,y in it.combinations(C,2):
        assert x^y not in errs
        count+=1
    return count
def check_graph(A):
    n=len(A); E=[1<<(n-1-i) for i in range(n)]
    for i,j in it.combinations(range(n),2):
        mask=((1<<n)-1)^E[i]^E[j]; x=A[i]&mask;y=A[j]&mask
        assert x and y and x!=y
    return n*(n-1)//2
def clique_flip(A,u,v):
    n=len(A); E=[1<<(n-1-i) for i in range(n)]
    return [x ^ ((u^e) if u&e else 0) ^ ((v^e) if v&e else 0) for x,e in zip(A,E)]
R=nums(supp.split(r'\begin{array}{rrrrrrrrrr}')[1].split(r'\end{array}')[0])
A9=[6,5,48,72,67,35,387,285,158]
A11=[1,1,3,17,9,5,130,66,34,284,2016]
assert len(R)==50
C9=R+[x^386 for x in R]; assert len(C9)==100
print('9 qubits:',check_code(C9,A9),'codeword pairs;',check_graph(A9),'rank checks')
part=supp.split('以下四组并列，每组26行')[1].split(r'\end{tabular}')[0].split(r'\midrule')[1]
V=nums(part); C=[]; checks=0
assert len(V)==312
for a,b,c in zip(V[::3],V[1::3],V[2::3]):
    C += [a,b,c,a^b^c]
    checks+=check_graph(clique_flip(A11,a^b,a^c))
assert len(C)==416
assert not any(x^y==3 for x,y in it.combinations(C,2))
print('11 qubits:',check_code(C,A11),'codeword pairs;',checks,'rank checks; 104 groups; Z10 Z11 compression zero')
# Exact integer-pair arithmetic for the six-dimensional Bell construction.
M0=nums(main.split(r'M=\begin{pmatrix}')[1].split(r'\end{pmatrix}')[0])
assert len(M0)==36
M=[M0[i:i+6] for i in range(0,36,6)]
roots=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c+b*d
def conj(x): return x[0]+x[1],-x[1]
def N(b,c,j,x):
    if (b-c-j+x)%6:return (0,0)
    z=(0,0)
    for p in range(6):
        z=add(z,roots[(M[p][(x-j)%6]+p*(c-x))%6])
    return z
pairs=list(it.product(range(6),repeat=2))
for T in [(0,1),(0,2),(0,3)]:
    U=[i for i in range(4) if i not in T]; mat=[]
    for a in pairs:
        row=[]
        for b in pairs:
            x=[0]*4
            for i,t in enumerate(T): x[t]=a[i]
            for i,t in enumerate(U): x[t]=b[i]
            row.append(N(*x))
        mat.append(row)
    for i in range(36):
        for j in range(36):
            z=(0,0)
            for a,b in zip(mat[i],mat[j]): z=add(z,mul(a,conj(b)))
            assert z==((36,0) if i==j else (0,0))
    print('q=6 partition',T,': 1296 exact inner products')
# Phase tables p=5,7 from text
for p,mark in [(5,'取 $p=5$、$j=5'),(7,'当 $p=7$，取 $\\gamma=3$')]:
    t=main.split(mark)[1].split(r'\end{array}')[0]
    tab=[]
    for lab in ['u_j','A_j','B_j','C_j']:
        vals=nums(t.split(lab+'&')[1].split(r'\\')[0]); assert len(vals)==2*p
        tab.append(vals)
    u,A,B,C=tab
    for vals in [u,[(x-j%p)%p for j,x in enumerate(u)],[(x+pow(2,-1,p)*(j%p))%p for j,x in enumerate(u)]]:
        assert Counter(vals)==Counter({i:2 for i in range(p)})
    for k in range(2):
        groups=[defaultdict(list) for _ in range(3)]
        for j in range(2*p):
            a=j%p; kap=(j//p)^k
            groups[0][(a+kap)%p].append((B[j]+C[j]*kap)%4)
            groups[1][u[j]].append((A[j]+C[j]*kap)%4)
            groups[2][(u[j]-a)%p].append((A[j]+(1-2*k)*B[j]+(1-k)*C[j])%4)
        for g in groups:
            assert len(g)==p
            for l in g.values(): assert len(l)==2 and (l[0]-l[1])%4==2
    print('q=',2*p,': balance and',6*p,'pair congruences passed')
h=[0,7,3,7,1,7,3,7]; B=16
ms={8*(h[r]+j+1)-r for r in range(8) for j in range(B-h[r])}
assert ms==set([8,12,16,20,24])|set(range(26,55,2))|set(range(56,129))
assert len(ms)==93
print('Corollary 5.9: 93 distinct parameters, 28 undecided by corollary.')

# Five- and seven-qubit graphs and the projected error criterion.
from functools import reduce
from operator import xor
C5=[int(x,2) for x in ('00000','11010','01101','10110','01011','10101')]
diffs={x^y for x in C5 for y in C5}
for n,edges,a in [
    (5,[(i,(i+1)%5) for i in range(5)],[16,8,4,2,1]),
    (7,[(int(e[0])-1,int(e[1])-1) for e in ('13','16','26','27','37','45','47','56')],[16,8,4,2,1,16,4])]:
    adj=[0]*n; b=[0]*n
    for i,j in edges:
        adj[i]|=1<<(n-1-j); adj[j]|=1<<(n-1-i)
        b[i]^=a[j]; b[j]^=a[i]
    assert all(x not in diffs for x in a+b+[x^y for x,y in zip(a,b)])
    print(n,'qubits: projected one-party error condition;',check_graph(adj),'rank checks')
# Public 408-dimensional code: graph-only check, not the codeword set.
A408=[3,33,6,80,136,514,133,69,280,1312,1560]
assert A408[0]==3
print('408-dimensional code graph:',check_graph(A408),'rank checks; first vertex has neighbours 10,11; no codeword verification')
# Exercise the general mod-4 construction for all primes 7 through 199.
def prime(p): return p>=2 and all(p%d for d in range(2,p))
count=0
for p in range(7,200):
    if not prime(p): continue
    g=next(g for g in range(2,p) if g not in (2,6) and len({pow(g,j,p) for j in range(p-1)})==p-1)
    c1=2; c2=2*pow(2-g,-1,p)%p
    L=lambda a:(int(a==1),a)
    R=lambda a:(1-int(a==1),a)
    pairs=[(alpha,a) for alpha in range(2) for a in range(p)]
    u={L(a):c1*a%p for a in range(p)}|{R(a):c2*a%p for a in range(p)}
    z0=lambda a:int(a%p!=0 and a%p%2==0)
    z={(alpha,a):z0(a+alpha) for alpha,a in pairs}
    d={L(1):0}
    a=1
    for _ in range(p-1):
        l=L(a); rr=R(c1*pow(c2,-1,p)*a%p); a=g*a%p; lnext=L(a)
        d[rr]=d[l]; v=(d[rr]+z[rr]+z[lnext])%2
        if lnext in d: assert d[lnext]==v
        d[lnext]=v
    D={j:2*d[j] if j[1] else 1 for j in pairs}
    Z={(0,0):0}
    a=0
    for _ in range(p):
        nxt=(a+2)%p; val=(Z[0,a]+D[0,a]-D[1,(a+1)%p])%4
        if (0,nxt) in Z: assert Z[0,nxt]==val
        Z[0,nxt]=val; a=nxt
    Z.update({(1,a):(Z[0,(a+1)%p]-2)%4 for a in range(p)})
    X={L(0):0,R(0):2,L(1):0}; a=1
    for _ in range(p-1):
        l=L(a); rr=R(c1*pow(c2,-1,p)*a%p); a=g*a%p; lnext=L(a)
        X[rr]=(X[l]+2)%4; val=(X[rr]+2+Z[lnext]-Z[rr])%4
        if lnext in X: assert X[lnext]==val
        X[lnext]=val
    C={(al,a):(-1)**al*D[al,a]%4 for al,a in pairs}
    A={(al,a):(X[al,a]-al*C[al,a])%4 for al,a in pairs}
    B={(al,a):(Z[al,a]-al*C[al,a])%4 for al,a in pairs}
    for t in (0,-1,pow(2,-1,p)):
        assert Counter((u[j]+t*j[1])%p for j in pairs)==Counter({i:2 for i in range(p)})
    for k in range(2):
        groups=[defaultdict(list) for _ in range(3)]
        for j in pairs:
            al,a=j; kap=al^k
            groups[0][(a+kap)%p].append((B[j]+C[j]*kap)%4)
            groups[1][u[j]].append((A[j]+C[j]*kap)%4)
            groups[2][(u[j]-a)%p].append((A[j]+(1-2*k)*B[j]+(1-k)*C[j])%4)
        for group in groups:
            assert len(group)==p and all(len(l)==2 and (l[0]-l[1])%4==2 for l in group.values())
    count+=1
print('General mod-4 construction:',count,'primes from 7 through 199 passed.')
print('All included checks passed.')
