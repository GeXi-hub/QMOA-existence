from sympy import factorint,mobius,divisors
from collections import Counter
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
import csv
def test(ds,k):
 ps=set().union(*(factorint(d) for d in ds));bal=True;ag=True;score=F(0)
 for p in ps:
  es=[factorint(d).get(p,0) for d in ds];L=sum(es)
  bal&=(2*sum(sorted(es,reverse=True)[:k])<=L)
  for e,n in Counter(x for x in es if x).items():
   cap=p if e==1 else sum(int(mobius(j))*p**(e//j) for j in divisors(e))//e
   ag&=n<=cap
  for T in combinations(range(len(ds)),k):
   score+=F(p)**(2*sum(es[i] for i in T)-L-1)
 return bool(bal),bool(bal and ag),bool(score<1)
families=[]
for q,ms in [(12,set(range(6,91,3))|{8,96}|set(range(12,73,4))),(18,set(range(6,163,2))|{9}|set(range(168,217,6)))]:
 for m in ms:families.append(('015',2,(m,q,q,2*q,3*q)))
for d in [(2,3,4,4,4),(3,6,8,8,8),(2,3,3,3,6),(2,8,9,12,12)]:families.append(('016',2,d))
families.append(('017',2,(3,3,4,4,4)))
for m in {8,12,16,20,24}|set(range(26,55,2))|set(range(56,129)):families.append(('034',3,(m,16,16,16,32,32,32)))
for m in range(2,17):families.append(('036',3,(m,4,4,4,4,4,4)))
for q,ms in [(6,set(range(2,25))|{27}),(10,range(2,66))]:
 for m in ms:families.append(('037',3,(m,)+(q,)*6))
out=[]
for rid,k,ds in sorted(families):
 bal,ag,f20=test(ds,k)
 known='Shi2026同维' if rid in ('036','037') and len(set(ds))==1 else ''
 if rid=='037' and ds[1]==10 and ds[0]<=25:known='旧稿文献母态张量推导'
 out.append((rid,k,','.join(map(str,ds)),bal,ag,f20,known))
for rid in sorted(set(x[0] for x in out)):
 R=[x for x in out if x[0]==rid]
 print(rid,len(R),'balance',sum(x[3] for x in R),'AG',sum(x[4] for x in R),'Feng20',sum(x[5] for x in R),'other known',sum(bool(x[6]) for x in R))
with (Path(__file__).parent/'finite-coverage-v106.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['record','k','dimensions','prime_layer_balance','rational_AG','Feng20','other_known']);w.writerows(out)
