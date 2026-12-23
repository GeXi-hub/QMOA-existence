"""Exact, finite binary graph checks, not a verifier for every theorem."""
import json
from pathlib import Path
from itertools import combinations
D=json.loads(Path(__file__).with_name("binary_graph_data.json").read_text())
def check_code(C,B):
    n=len(B); E=[1<<(n-i-1) for i in range(n)]
    assert all(0<=x<1<<n for x in C)
    assert len(C)==len(set(C))
    assert all(not (b&e) for b,e in zip(B,E))
    assert all(bool(B[i]&E[j])==bool(B[j]&E[i]) for i,j in combinations(range(n),2))
    F={x for b,e in zip(B,E) for x in (e,b,b^e)}
    count=0
    for a,c in combinations(C,2):
        assert a^c not in F
        count+=1
    return count
def rankchecks(B):
    n=len(B); E=[1<<(n-i-1) for i in range(n)]
    for i,j in combinations(range(n),2):
        M=((1<<n)-1)^E[i]^E[j]
        a,b=B[i]&M,B[j]&M
        assert a and b and a!=b
    return n*(n-1)//2
B=D["nine_adjacency"]; R=D["nine_R"]
C=R+[r^D["nine_shift"] for r in R]
assert len(C)==100
n9=check_code(C,B); r9=rankchecks(B)
B=D["eleven_adjacency"]; triples=D["eleven_triples"]
E=[1<<(len(B)-i-1) for i in range(len(B))]
C=[x for a,b,c in triples for x in (a,b,c,a^b^c)]
assert len(C)==416
n11=check_code(C,B); r11=0
for a,b,c in triples:
    u,v=a^b,a^c
    assert u and v and u!=v
    BB=[b^(u^e if u&e else 0)^(v^e if v&e else 0) for b,e in zip(B,E)]
    r11+=rankchecks(BB)
assert (n9,r9,n11,r11)==(4950,36,86320,5720)
print(f"PASS: 9-qubit {n9} codeword pairs, {r9} cuts; 11-qubit {n11} codeword pairs, {r11} cuts.")
print("Data transcribed from II17 Appendix A; external codeword file identity not rechecked.")
