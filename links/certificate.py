
"""Check short, fixed-center paths to reducible links. Pure Python, no SAT library."""
from base import *
from functools import lru_cache
from itertools import combinations
def pivot(T):
 adj,opp,lk,H,hull,b=structure(T)
 ok=0
 for x in adj:
  u=adj[x];I=u&~hull[x]
  while u.bit_count()>4:
   a=next((y for y in bits(I) if (lk[x|y]&u).bit_count()==3),None)
   if not a:break
   u^=a;I^=a
  if H&x:
   while I:
    a=next((y for y in bits(I) if (lk[x|y]&I).bit_count()<2),None)
    if not a:break
    I^=a
   if not I or (H.bit_count()==4 and (adj[x]&~hull[x]).bit_count()<=3):ok|=x
  elif u.bit_count()<6:ok|=x
 return ok
@lru_cache(None)
def rows(n):
 data=[]
 for R in combinations([1<<i for i in range(n)],5):
  w=sum(R);F=tuple(w^i for i in R)
  data.append((w,R,F))
 return data
def gp_rows(n):
 for Z in combinations([1<<i for i in range(n)],6):
  for P in combinations(Z,2):
   p=sum(P);a,b,c,d=bits(sum(Z)^p)
   yield p+a+b,p+c+d,p+a+c,p+b+d,p+a+d,p+b+c
def setup(T,n):
 adj,opp,lk,H,hull,b=structure(T)
 rules=[]
 for w,R,F in rows(n):
  A=sum(1<<i for i,f in enumerate(F) if f in T)
  ok=[]
  for s in range(1,31):
   if s&A not in (0,A):continue
   two=s if s.bit_count()<=2 else 31^s
   S=sum(R[i] for i in range(5) if two>>i&1)
   if S.bit_count()==1:
    if w^S in T or S&H:continue
   else:
    x,y=bits(S)
    if y&adj[x] and w^S in opp:continue
    if hull[x]&y:continue
   if any(((s>>i)^(s>>j))&1==0 and w^R[i]^R[j] in b for i,j in combinations(range(5),2)):continue
   ok.append(s^10)
  rules.append([F,ok])
 return rules
def paths(T,n,depth,shrink):
 # A condition is a pair of raw 5-set sign words, exchanged by total sign reversal.
 seen=set()
 def rec(L,d,p,cond):
  if d and p & pivot(L):
   yield cond;return
  if d==depth:return
  for j,(w,R,F) in enumerate(rows(n)):
   if not p&w:continue
   if j in seen:continue
   s=sum(1<<i for i,f in enumerate(F) if f in L)
   if s.bit_count() not in (2,3):continue
   q=p
   if shrink:q&=w^sum(R[i] for i in range(5) if s>>i&1)
   if not q:continue
   seen.add(j)
   yield from rec(L.symmetric_difference(F),d+1,q,cond+[(j,s^10)])
   seen.remove(j)
 yield from rec(set(T),0,(1<<n)-1,[])

from itertools import product
import json,sys
@lru_cache(None)
def gp(n):
 clauses=[]
 for F in gp_rows(n):
  for a,b,c,d in product((1,-1),repeat=4):
   clauses.append([a*F[0],a*d*F[1],b*F[2],-b*d*F[3],c*F[4],c*d*F[5]])
 return clauses
def formula(n,T,d,s):
 T=set(T);assert not pivot(T)
 cnf=[[min(T)]]
 for f,R in setup(T,n):
  for m in set(range(32))-set(R):
   cnf.append([-x if (m>>j)&1 else x for j,x in enumerate(f)])
 nr=0
 for p in paths(T,n,d,s):
  nr+=1
  for Z in product((0,31),repeat=len(p)):
   clause={(-x if (m^z)>>j&1 else x) for (k,m),z in zip(p,Z) for j,x in enumerate(rows(n)[k][2])}
   if not any(-x in clause for x in clause):cnf.append(sorted(clause))
 return cnf,nr
def replay(base,proof,n):
 # Watched-literal RUP verification. Never delete a learned clause.
 N=1<<n
 watch=[[] for _ in range(2*N)]
 units=[]
 def add(C):
  if len(C)<2:units.append(C[0])
  else:
   c=C[:];watch[c[0]].append(c);watch[c[1]].append(c)
 def contradicted(C):
  fix=[0]*N
  todo=units+[-x for x in C]
  for x in todo:
   k=abs(x)
   if fix[k]==-x:return True
   if fix[k]:continue
   fix[k]=x
   L=watch[-x];i=0
   while i<len(L):
    row=L[i]
    if row[0]==-x:row[1],row[0]=row[0],row[1]
    assert row[1]==-x
    a=row[0]
    if fix[abs(a)]==a:i+=1;continue
    for j in range(2,len(row)):
     b=row[j]
     if fix[abs(b)]!=-b:
      row[1],row[j]=b,-x;watch[b].append(row)
      L[i]=L[-1];L.pop();break
    else:
     if fix[abs(a)]==-a:return True
     todo.append(a);i+=1
  return False
 assert proof and not proof[-1]
 for row in base:add(row)
 for row in proof:
  assert all(0<abs(t)<N for t in row)
  assert len(set(row))==len(row)
  assert contradicted(row),row
  if not row:return
  add(row)
 raise ValueError('missing contradiction')
def obtain(n,T,d,s):
 cnf,np=formula(n,T,d,s)
 for j in [0,1]:
  if j:cnf+=gp(n)
  with Solver('glucose4',bootstrap_with=cnf,with_proof=True) as sol:
   if sol.solve():continue
   proof=[]
   for row in sol.get_proof():
    if row.startswith('d'):continue
    clause=list(map(int,row.split()));assert clause.pop()==0
    proof.append(clause)
    if not clause:break
   if not proof or proof[-1]:proof.append([])
   return [d,int(s),j,proof]
 return None
def generate(n,T):
 p=obtain(n,T,1,True)
 if p:return [p]
 return [obtain(n,T,1,False),obtain(n,T,2,True)]
if __name__=='__main__':
 assert __debug__
 fn=Path('proofs.json')
 produce='--make' in sys.argv
 if produce:
  sys.path.insert(0,'../Audit1/tmp/pysat')
  from pysat.solvers import Solver
  data={}
 else:data=json.loads(fn.read_text())
 hist=Counter();count=0
 for i,(n,h,T) in enumerate(loadfile('all10.txt')):
  if produce:
   data[str(i)]=generate(n,T)
   fn.write_text(json.dumps(data,separators=(',',':')))
  proofs=data[str(i)]
  assert [(x[0],x[1]) for x in proofs] in ([(1,1)],[(1,0),(2,1)])
  for d,s,j,cert in proofs:
   cnf,np=formula(n,T,d,s)
   if j:cnf+=gp(n)
   replay(cnf,cert,n)
   hist[d,s,j]+=1
   count+=len(cert)
   print(i,h,d,s,j,np,len(cnf),len(cert),'OK',flush=True)
 assert i==151
 print('PASS',i+1,'records',count,'RUP steps',sorted(hist.items()))

