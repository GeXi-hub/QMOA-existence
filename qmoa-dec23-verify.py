from itertools import combinations, product
from math import gcd

def mul(a,b,d):
    if d in (2,3): return a*b%d
    poly={4:7,8:11}[d]; c=0
    while b:
        if b&1:c^=a
        b>>=1;a<<=1
        if a&d:a^=poly
    return c
def add(a,b,d):return a^b if d in (4,8) else (a+b)%d
def dot(a,b,d):
    r=0
    for x,y in zip(a,b):r=add(r,mul(x,y,d),d)
    return r
def rank(A,d):
    A=[list(r) for r in A];r=0
    for j in range(len(A[0])):
        p=next((i for i in range(r,len(A)) if A[i][j]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r]
        v=next(b for b in range(1,d) if mul(A[r][j],b,d)==1)
        A[r]=[mul(x,v,d) for x in A[r]]
        for i in range(r+1,len(A)):
            v=A[i][j]; v=v if d in (4,8) else -v%d
            A[i]=[add(x,mul(v,y,d),d) for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r
def cuts(n,k):
    for T in combinations(range(n),k):yield T,tuple(i for i in range(n) if i not in T)
def bip(B):return [[0 if (i<3)==(j<3) else B[i][j-3] if i<3 else B[j][i-3] for j in range(6)] for i in range(6)]
G4=bip([[1,1,1],[1,2,3],[1,3,2]])
G8=bip([[6,7,2],[5,2,7],[1,3,4]])
U={4:[1,0,1,1,0,2],8:[1,1,1,0,0,0]}
V={4:[3,1,0,0,1,2],8:[0,0,0,1,1,1]}
G={4:G4,8:G8}
for d in G:
    assert all(rank([[G[d][i][j] for j in T] for i in C],d)==3 for T,C in cuts(6,3))
    assert all(rank([[G[d][i][j] for j in T]+[U[d][i],V[d][i]] for i in C],d)==4 for T,C in cuts(6,2))
def span(a):
    s={0}
    for x in a:s|={y^x for y in s}
    return s
def sym(a,b):return (((a&127)&(b>>7))^((b&127)&(a>>7))).bit_count()%2
S={4:[11994,2378,8290,5698],8:[11989,10760,8549,12968]}
F={4:S[4]+[10509,3055,9330],8:S[8]+[7183,2928,3446]}
rows4=[
([15823,8532,8238,13926],[1]),([5314,2267,11522,13856],[1]),([14872,8735,5834,8495],[12]),([7560,10774,5704,14121],[6]),([15226,11208,4679,9056],[11]),([9125,2637,10772,4300],[133]),([9303,2637,4974,8424],[8]),([15533,11289,5991,9768],[3]),([1717,3777,9196,4804],[1]),([6589,8400,1633,12354],[265]),([4058,11660,8865,5736],[11]),([354,10589,1366,13123],[130]),([6552,12160,8801,14112],[9]),([14146,2881,10584,4198],[14]),([2007,11354,13953,869],[1,263])]
rows8=[
([13831,9425,11782,12771],[6]),([114,11846,9197,13483],[263]),([8471,10442,1770,14146],[10]),([4013,9617,13964,995],[1]),([10773,9553,13444,10215],[5]),([10855,3163,12931,608],[257]),([11283,2378,8419,5957],[8]),([7867,11144,13833,5097],[6]),([12398,2767,11093,5696],[259]),([12316,10459,13217,13506],[514]),([6779,9873,13635,12578],[7]),([6665,8477,10220,12707],[5]),([12289,10511,3538,1889],[386]),([5561,11796,13960,13540],[1]),([2500,9114,9067,13967],[1])]
def trace(a,d):
    r=0
    for _ in range(d.bit_length()-1):r^=a;a=mul(a,a,d)
    return r
def errors(d):
    labels=[[mul(h&3,x,d)^mul(h>>2,y,d) for x,y in zip(U[d],V[d])] for h in range(16)]
    E=set()
    for T,C in cuts(6,3):
        inv={tuple(dot([G[d][i][j] for j in T],s,d) for i in C):s for s in product(range(d),repeat=3)}
        allowed=sum(1<<(j-3) for j in T if j>=3)
        for h,l in enumerate(labels):
            s=inv[tuple(l[i] for i in C)]
            z=sum(trace(dot(s,[labels[1<<j][i] for i in T],d),d)<<j for j in range(4))
            for ax,az in product(range(8),repeat=2):
                if (ax|az)&~allowed==0:E.add(h|(ax<<4)|((z|(az<<4))<<7))
    return E
aux=[(a<<4)|(b<<11) for a,b in product(range(8),repeat=2) if 0<(a|b)<7]
def stabilizer(a):
    assert len(span(a))==2**len(a)
    assert all(sym(x,y)==0 for x,y in combinations(a,2))
    assert all(any(sym(x,e) for x in a) for e in aux)
for d,rows in [(4,rows4),(8,rows8)]:
    E=errors(d)
    assert len(E)=={4:3559,8:2632}[d]
    stabilizer(S[d]);stabilizer(F[d])
    assert span(S[d])&E=={0}
    Vd=(span(F[d])&E)-{0}; covered=set()
    for a,rots in rows:
        stabilizer(a)
        targets=a[:len(rots)]
        assert (span(a)&E)-{0}==set(targets)
        support=span(a)
        for w,b in zip(targets,rots):
            assert b&((7<<4)|(7<<11))==0
            assert sym(w,b)==1 and all(sym(t,b)==0 for t in targets if t!=w)
            new={x^b for x in support if sym(x,b)}
            assert not new&E
            support|=new
        assert not covered&set(targets)
        covered.update(targets)
    assert covered==Vd
    print(d,len(E),len(Vd),len(aux),'all checks passed')
H6=[[0,1,1,1,0,0],[1,0,1,2,1,1],[1,1,0,2,2,0],[1,2,2,0,1,2],[0,1,2,1,0,1],[0,1,0,2,1,0]]
H7=[[0,0,0,1,0,2,1],[0,0,0,1,1,1,0],[0,0,0,0,1,2,1],[1,1,0,0,2,1,0],[0,1,1,2,0,1,2],[2,1,2,1,1,0,0],[1,0,1,0,2,0,0]]
A=[[0,2,2,0,0,1],[2,0,2,1,2,0],[2,2,0,0,0,0],[0,1,0,0,1,1],[0,2,0,1,0,0],[1,0,0,1,0,0]]
u=[1,0,1,2,0,1];v=[0,0,1,0,2,2]
for H in (H6,H7):
    assert all(rank([[H[i][j] for j in T] for i in C],3)==3 for T,C in cuts(len(H),3))
assert all(rank([[A[i][j] for j in T]+[u[i],v[i]] for i in C],3)==4 for T,C in cuts(6,2))
assert all(rank([[A[i][j] for j in T] for i in C]+[[u[j] for j in T],[v[j] for j in T]],3)==3 for T,C in cuts(6,3))
C={0:0,**{n:n//2 for n in range(8,33,2)},**{n:n for n in (9,11,13,15)},**{n:(n+9)//2 for n in (17,19,21,23)}}
B={a+3*b+9*c for a,b,c in product(C,repeat=3) if C[a]+C[b]+C[c]<=16}
S0={0}
for _ in range(4):S0={a+b for a in S0 for b in B}
assert len(B)==144 and set(range(8,949))<=S0
assert len(set(range(8,1153))-(S0|set(range(72,1153,9))))==111
assert len({8*(a+3*b+9*c) for a,b,c in product(range(5),repeat=3) if 1<=a+b+c<=4})==26
allowed={m for m in range(8,129) if 4*m<=16*gcd(m,32)}
assert allowed=={8,12,16,24,32,48,64,96,128}
print('ternary and integer checks passed')

# Explicit witnesses using the published graph rank criterion.
from itertools import combinations

def cuts_for_blocks(lengths):
    blocks=[]; offset=0
    for n in lengths:
        blocks.append(tuple(range(offset,offset+n)));offset+=n
    for chosen in combinations(range(7),3):
        T=tuple(j for i in chosen for j in blocks[i])
        C=tuple(j for j in range(offset) if j not in T)
        yield T,C

def good(rows,p,lengths):
    N=sum(lengths)
    for T,C in cuts_for_blocks(lengths):
        if p==2:
            mask=sum(1<<j for j in T)
            basis={}
            for i in C:
                v=rows[i]&mask
                while v:
                    j=v.bit_length()-1
                    if j not in basis:
                        basis[j]=v;break
                    v^=basis[j]
                if len(basis)==len(T):break
            if len(basis)!=len(T):return False
        else:
            A=[[rows[i]//p**j%p for j in T] for i in C]
            r=0
            for j in range(len(T)):
                k=next((k for k in range(r,len(A)) if A[k][j]),None)
                if k is None:continue
                A[r],A[k]=A[k],A[r]
                u=pow(A[r][j],-1,p)
                A[r]=[x*u%p for x in A[r]]
                for k in range(r+1,len(A)):
                    u=A[k][j]
                    if u:A[k]=[(x-u*y)%p for x,y in zip(A[k],A[r])]
                r+=1
                if r==len(A):break
            if r!=len(T):return False
    return True

WITNESSES = [
    (2, (3, 4, 4, 4, 5, 5, 5), [545459466, 403021341, 928276402, 478065747, 581658542, 636687892, 191853832, 888122132, 978670805, 1233078, 537098623, 231531655, 218974062, 661441752, 47595348, 395979402, 838604275, 78169849, 165771726, 1011071192, 723632940, 1029120248, 103639532, 638044337, 808826980, 818995540, 15382700, 3938634, 53051790, 62465461]),
    (2, (4, 4, 4, 4, 5, 5, 5), [1332721076, 1954498508, 32488323, 1654598962, 1975471497, 886095241, 896395138, 1607865463, 1826515583, 1216535878, 1992108795, 949499708, 820980389, 1857428845, 963445586, 1595802213, 1598182495, 1339929503, 1186133471, 118676831, 1680780730, 680817751, 100880871, 1059471292, 1015791829, 13608073, 1642046963, 832826241, 1770118386, 498105722, 337094555]),
    (2, (5, 4, 4, 4, 5, 5, 5), [888081780, 4113667332, 2883856827, 1214093284, 2194657189, 870238941, 1425255977, 3074265404, 2408631967, 1075325304, 2256195931, 3197313909, 3798049930, 666950212, 221062448, 2331391482, 2850969819, 2943192177, 3100360893, 2568439481, 2494074858, 4233352391, 539473021, 320186741, 277569958, 1686289844, 707947971, 1412417804, 2847672547, 1449605287, 706744906, 272604566]),
    (2, (6, 4, 4, 4, 5, 5, 5), [1287934952, 254630416, 7791799608, 4867924853, 2462163534, 6169785741, 254398233, 642491169, 137172205, 8326993115, 854897508, 8564994118, 3649695523, 5433007292, 6053501543, 5382149848, 4442094582, 1743522472, 3029050671, 4568027622, 1465935392, 659686766, 8434476693, 21494833, 1085419618, 4772211962, 6617958627, 3858848099, 6482042388, 4435889832, 4451400229, 4769192468, 4132039212]),
    (2, (7, 4, 4, 4, 5, 5, 5), [7191973282, 14650624541, 7931552594, 6015472930, 15582457126, 14930468249, 682122500, 1810779681, 9019320957, 11170637190, 15849968377, 13425562099, 9487592552, 1704907540, 16340201471, 5951023407, 2806439188, 8678893442, 12293218731, 7275425019, 7935946498, 15821753571, 10494362292, 6145505277, 12154794914, 13902119048, 10798723081, 1655981031, 9720043300, 9846766843, 11707670702, 5456610837, 10783083583, 6298165042]),
    (2, (3, 3, 3, 3, 4, 4, 4), [11940756, 5237772, 3672539, 2763766, 3855309, 4327304, 7687068, 12458877, 7942909, 3924473, 7874594, 1979598, 6318481, 13344523, 135762, 7676434, 11969346, 617147, 10062019, 6696862, 4558805, 9017309, 1619298, 2433153]),
    (2, (4, 3, 3, 3, 4, 4, 4), [18638172, 16327268, 9942563, 19744193, 30600609, 5999126, 32347787, 13747800, 31642649, 22885606, 9251805, 19674160, 20900676, 8789527, 7344537, 17764852, 12617454, 15774004, 5815885, 10788459, 23483063, 26892618, 9913330, 23799254, 11574105]),
    (2, (5, 3, 3, 3, 4, 4, 4), [10722162, 48919589, 5026618, 19352596, 25315085, 29056199, 41850273, 10951264, 25210965, 53666965, 26315386, 4187305, 36209127, 5245702, 36538938, 49897285, 27970729, 66390779, 23218380, 26335334, 59420256, 38263531, 61251654, 5998003, 39782200, 24302146]),
    (3, (0, 1, 1, 1, 1, 1, 1), [69, 218, 460, 512, 267, 144]),
    (3, (1, 1, 1, 1, 1, 1, 1), [579, 883, 2167, 510, 1237, 965, 345]),
    (3, (2, 1, 1, 1, 1, 1, 1), [3846, 5437, 6511, 739, 2453, 102, 4424, 1564]),
]
for p,lengths,rows in WITNESSES:
    N=sum(lengths)
    assert len(rows)==N and all(0<=r<p**N for r in rows)
    assert all(rows[i]//p**i%p==0 for i in range(N))
    assert all(rows[i]//p**j%p==rows[j]//p**i%p for i,j in combinations(range(N),2))
    assert good(rows,p,lengths)
print("literature comparison graph witnesses passed")
