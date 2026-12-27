
from itertools import combinations,permutations
from collections import defaultdict, Counter
from pathlib import Path
def bits(t):
 while t:
  a=t&-t; yield a;t-=a
def structure(T):
 adj=defaultdict(int);opp=defaultdict(int);lk=defaultdict(int)
 for t in T:
  for i in bits(t):
   adj[i]|=t^i;opp[t^i]|=i
   for j in bits(t^i):lk[i|j]|=t^i^j
 b={f:a for f,a in opp.items() if a.bit_count()==1}
 H=0;hull=defaultdict(int)
 for f in b:
  H|=f
  for x in bits(f):hull[x]|=f^x
 return adj,opp,lk,H,hull,b
def summary(T):
 adj,opp,lk,H,hull,b=structure(T)
 for x in adj:
  if H&x:continue
  u=adj[x]
  while u.bit_count()>4:
   y=next((y for y in bits(u) if (lk[x|y]&u).bit_count()==3),None)
   if not y:break
   u^=y
  if u.bit_count()<6:return 0
 forced=0;es=[]
 for e,r in lk.items():
  if r.bit_count()!=3: continue
  x,y=bits(e)
  if hull[x]&y:continue
  if not e&~H:return 1
  es.append(e)
  if e&H:
   if forced&e:return 2
   forced|=e&~H
 while True:
  nxt=forced
  for e in es:
   if e&forced:nxt|=e&~H
  if nxt==forced:break
  forced=nxt
 if sum(bool(e&forced) for e in es)>forced.bit_count():return 3
 return 4
def canon(T):
 adj,opp,lk,H,hull,b=structure(T)
 def key(p):
  m={x:1<<j for j,x in enumerate(p)}
  Q=[sum(p)+b[sum(p)]];seen=set(Q)
  for t in Q:
   for x in bits(t):m.setdefault(x,1<<len(m))
   for x in sorted(bits(t),key=m.get):
    w=opp[t^x]^x
    if w and w|(t^x) not in seen:
     seen.add(w|(t^x));Q.append(w|(t^x))
  assert seen==set(T)
  return tuple(sorted(sum(m[x] for x in bits(t)) for t in T))
 return min(key(p) for t in b for p in permutations(bits(t)))
def loadfile(path):
 for l in Path(path).read_text().splitlines():
  n,h,*T=map(int,l.split())
  yield n,h,T
if __name__=='__main__':
 import gzip
 a=Counter();R=set()
 for l in gzip.open('../Audit1/old/meshes10.txt.gz','rt'):
  n,h,*T=map(int,l.split());s=summary(T);a[h,s]+=1
  if s==4:R.add(canon(T))
 for h in range(4,11):print(h, [a[h,s] for s in range(5)])
 K={canon(T) for h in range(4,11) for _,_,T in loadfile('ten%d.txt'%h)}
 print('representatives',len(R),len(K),'missing',len(R-K),'extra',len(K-R))
 assert R==K

