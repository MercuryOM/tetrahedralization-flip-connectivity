
"""Exact enumeration of signed bracket tables for one octahedral link.
No SAT solver, no geometric realizability assumption in the pruning."""
from itertools import permutations,combinations,product
from collections import Counter,defaultdict
from functools import reduce
from operator import and_
from certificate import bits,structure,rows,gp_rows
q=64
T={sum(1<<(2*i+j) for i,j in enumerate(t))|q for t in product(range(2),repeat=3)}
outer={t^q for t in T}
A,O,L,_,_,_=structure(T)
Q=[sum(t) for t in combinations(bits(127),4)]
def constraints():
 # For each relation, precompute masks of surviving assignments.
 rules=[]
 for w,R,F in rows(7):
  s0=sum(1<<j for j,t in enumerate(F) if t in T)
  words=[]
  for v in range(1,31):
   if v&s0 not in (0,s0):continue
   v0=v if v.bit_count()<=2 else 31^v
   S=sum(x for i,x in enumerate(R) if (v0>>i)&1)
   if v0.bit_count()==1:
    if w^S in T:continue
   else:
    a,b=bits(S)
    if A[a]&b and (w^S) in O:continue
    if v0==s0 and q&(w^S):continue
   words.append(v^10)
  rules.append((F,words))
 for F in gp_rows(7):
  words=[x for x in range(64) if len({((x>>(2*i))^(x>>(2*i+1))^i)&1 for i in range(3)})>1]
  rules.append((F,words))
 return rules
rules=constraints()
nodes=0
def visit(D):
 global nodes
 nodes+=1
 while True:
  old=len(D);pick=None
  for F,words in rules:
   mask=sum(1<<j for j,x in enumerate(F) if x in D)
   pos=sum(1<<j for j,x in enumerate(F) if D.get(x)==1)
   good=[t for t in words if t&mask==pos]
   if not good:return
   if len(good)>1 and (pick is None or len(good)<pick[0]):pick=(len(good),F,good)
   u=reduce(and_,good);v=reduce(and_,map(lambda w:~w,good))
   for i,x in enumerate(F):
    if (u|v)>>i&1:D[x]=1 if (u>>i)&1 else -1
  if old==len(D):break
 if len(D)==35:
  yield D
  return
 _,F,good=pick
 for t in good:
  yield from visit(D|{x:1 if t>>i&1 else -1 for i,x in enumerate(F)})
def sign(f,x,D):return D[f|x]*(-1)**sum(a>x for a in bits(f))
def test(D):
 assert set(D)==set(Q)
 hull={f for f in map(sum,combinations(bits(63),3)) if len({sign(f,x,D) for x in bits(63^f)})==1}
 assert len(hull)==8 and Counter(i for f in hull for i in bits(f))==Counter({i:4 for i in bits(63)})
 gaps={f|x for f in outer for x in bits(63^f) if sign(f,x,D)!=sign(f,q,D)}
 assert len(gaps)==3 and len(hull&outer)==2
 cells=T|gaps
 co=defaultdict(list)
 for t in cells:
  for x in bits(t):co[t^x].append(sign(t^x,x,D))
 assert {f for f,l in co.items() if len(l)==1}==hull
 for f,l in co.items():
  if len(l)==1:assert all(sign(f,x,D)==l[0] for x in bits(127^f))
  else:assert len(l)==2 and sum(l)==0
 old_axes=[]
 for g in gaps:
  F=[f for f in outer if f&g==f]
  assert len(F)==2
  e=F[0]&F[1];old_axes.append(e)
  w=q|g;X={t^w for t in cells if t&w==t}
  P={x for i,x in enumerate(bits(w)) if D[w^x]*(-1)**i>0}
  assert X==set(bits(w^e)) and len(X)==3 and (P==X or P==set(bits(e)))
  assert len([f for f in hull if f&g==f])==2
 assert sum(old_axes)==63 and all(a&b==0 for a,b in combinations(old_axes,2))
 # Number of fully labeled link-equivalent signatures modulo orientation reversal.
 def normalize(p):
  signs=[]
  for u in combinations(p,4):
   signs.append(D[sum(u)]*(-1)**sum(x>y for x,y in combinations(u,2)))
  return tuple(k*signs[0] for k in signs)
 return min(normalize([1<<(2*perm[i//2]+((i%2)^z[i//2])) for i in range(6)]+[q]) for perm in permutations(range(3)) for z in product(range(2),repeat=3))
if __name__=='__main__':
 assert __debug__
 hist=Counter(test(D) for D in visit({min(T):1}))
 print('PASS signs',sum(hist.values()),'branches including root',nodes,'orbits',len(hist),'sizes',sorted(hist.values()))
 for k,v in sorted(hist.items()):print(v,''.join('+' if x>0 else '-' for x in k))


 from witness import determinant
 import json;from pathlib import Path
 samples=json.loads(Path('octa-integers.json').read_text())
 assert len(samples)==len(hist)
 for k in hist:
  word=''.join('+' if x>0 else '-' for x in k)
  X=samples[word]
  assert len(X)==7 and all(len(y)==3 and all(type(z)==int for z in y)for y in X)
  det=[determinant([[1]+X[i] for i in u]) for u in combinations(range(7),4)]
  assert all(a*b>0 for a,b in zip(det,k))
  assert test(dict(zip(Q,k)))==k
  print('integer witness checked, minimum absolute minor',min(map(abs,det)))

