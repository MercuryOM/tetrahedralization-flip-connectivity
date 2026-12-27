
"""Universal three-centre obstructions. Independent of full-ball enumeration."""
from certificate import bits,rows,structure,replay,gp
from itertools import product
from pathlib import Path
from collections import Counter
import json,sys
def patterns():
 # Axis path times a four-cycle. Only the two END centres need blocking.
 yield 'chain',9,{(1<<k)|(1<<((k+1)%4))|(3<<(4+i)) for k in range(4) for i in range(4)},(1<<5)|(1<<7)
 # Actual triangle of central vertices 0,2,4. Block just 0,2.
 yield 'triangle',8,{sum(1<<(2*i+j) for i,j in enumerate(t)) for t in product(range(2),repeat=4) if 0 in t[:3]},1|4
def cnf(n,T,block):
 a,op,lk,H,h,b=structure(T)
 C=[[min(T)]]
 for w,R,F in rows(n):
  L=sum(1<<j for j,x in enumerate(F) if x in T)
  for s in range(32):
   v=s^10
   B=v if v.bit_count()<=2 else v^31
   S=sum(x for j,x in enumerate(R) if B>>j&1)
   bad=not B or (L&v not in (0,L))
   if B.bit_count()==1:bad |= w^S in T
   if B.bit_count()==2:
    i,j=bits(S)
    bad |= bool((a[i]&j) and w^S in op)
    if L==B and (w^S)&block:bad=True
   if bad:C.append([-x if (s>>j)&1 else x for j,x in enumerate(F)])
 # H is the patch boundary, not the hull. No hull clauses here!
 return C+gp(n)
def main():
 assert __debug__
 for name,n,T,B in patterns():
  C=cnf(n,T,B)
  path=Path(name+'.json')
  if '--make' in sys.argv:
   sys.path.insert(0,'../Audit1/tmp/pysat')
   from pysat.solvers import Solver
   with Solver('glucose4',bootstrap_with=C,with_proof=True) as so:
    assert not so.solve()
    proof=[]
    for r in so.get_proof():
     if r.startswith('d'):continue
     row=list(map(int,r.split()))
     assert row.pop()==0
     proof.append(row)
     if not row:break
    if not proof or proof[-1]:proof.append([])
    path.write_text(json.dumps(proof,separators=(',',':')))
  proof=json.loads(path.read_text())
  replay(C,proof,n)
  print('PASS',name,'labels',n,'cells',len(T),'blocked centres',[i for i in range(n) if (B>>i)&1],'clauses',len(C),'RUP steps',len(proof))
if __name__=='__main__':main()

