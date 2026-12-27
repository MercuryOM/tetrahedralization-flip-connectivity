
from certificate import *
from witness import determinant,subs
def classify():
 import sys
 sys.path.insert(0,'../Audit1/tmp/pysat')
 from pysat.solvers import Solver
 import certificate
 certificate.Solver=Solver
 d={}
 for i,(n,h,T) in enumerate(loadfile('all10.txt')):
  result=obtain(n,T,0,True)
  if result:d[str(i)]=result
 Path('excluded.json').write_text(json.dumps(d,separators=(',',':')))
 print('excluded',len(d))
def geometry(P,TR):
 T={frozenset(i for i in range(10) if m>>i&1) for m in TR}
 assert all(len(t)==4 for t in T) and frozenset.union(*T)==frozenset(range(10))
 assert len(P)==10 and all(len(p)==3 and all(type(i)==int for i in p) for p in P)
 D={t:determinant([[1]+P[j] for j in sorted(t)]) for t in subs(range(10),4)}
 assert min(map(abs,D.values()))>0
 S=defaultdict(list)
 for t in T:
  for x in t:
   f=t-{x}
   S[f].append((1 if D[t]>0 else -1)*(-1)**sum(i>x for i in f))
 B=set()
 for f in subs(range(10),3):
  sides={(1 if D[f|{x}]>0 else -1)*(-1)**sum(i>x for i in f) for x in set(range(10))-f}
  if len(sides)==1:B.add(f)
 assert {f for f,z in S.items() if len(z)==1}==B
 assert all(len(z)==1 or len(z)==2 and sum(z)==0 for z in S.values())
 return min(map(abs,D.values()))
if __name__=='__main__':
 assert __debug__
 if '--make' in sys.argv:classify()
 else:
  ds=json.loads(Path('excluded.json').read_text())
  xs=json.loads(Path('realized.json').read_text())
  records=set();C=Counter();count=0
  for i,(n,h,T) in enumerate(loadfile('all10.txt')):
   assert not pivot(T)
   key=canon(T);assert key not in records;records.add(key)
   if str(i) in ds:
    d,s,j,proof=ds[str(i)];assert d==0 and s==1
    cnf,l=formula(n,T,d,s);assert not l
    if j:cnf+=gp(n)
    replay(cnf,proof,n)
    count+=len(proof);C[h,'excluded']+=1
   else:
    geometry(xs[str(i)],T)
    C[h,'real']+=1
  assert len(ds)+len(xs)==len(records)==152
  for i in range(4,11):print('hull',i,'realized',C[i,'real'],'excluded',C[i,'excluded'])
  print('PASS',len(xs),'realizations,',len(ds),'exclusions via',count,'RUP steps')

