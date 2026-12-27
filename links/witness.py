
"""Integer check of the two preparation distances. Separate geometry and link tests."""
import json
from itertools import combinations,permutations
from pathlib import Path
from collections import defaultdict
from math import prod
def subs(t,k):return map(frozenset,combinations(sorted(t),k))
def determinant(M):
 return sum((-1)**sum(a>b for a,b in combinations(p,2))*prod(M[j][v] for j,v in enumerate(p)) for p in permutations(range(4)))
def word(X):return ''.join(map(str,sorted(X)))
def launch(name):
 data=json.loads(Path(name).read_text())
 P=[[1]+v for v in data['P']];V=frozenset(range(len(P)))
 T=frozenset(frozenset(x for x in V if (m>>x)&1) for m in data['T'])
 D={f:determinant([P[x] for x in sorted(f)]) for f in subs(V,4)}
 assert all(D.values())
 def side(f,v):
  return (1 if D[f|{v}]>0 else -1)*(-1)**sum(x>v for x in f)
 B={f for f in subs(V,3) if len({side(f,x) for x in V-f})==1}
 H=frozenset.union(*B)
 def validate(U):
  assert frozenset.union(*U)==V and all(len(t)==4 for t in U)
  S=defaultdict(list)
  for t in U:
   for x in t:S[t-{x}].append(side(t-{x},x))
  assert {f for f,z in S.items() if len(z)==1}==B
  assert all(len(z)==1 or len(z)==2 and sum(z)==0 for z in S.values())
 def ready(U):
  good=set()
  for q in V:
   ring=[t-{q} for t in U if q in t];vertices=frozenset.union(*ring)
   bd=set().union(*(f-{q} for f in B if q in f))
   graph={i:set().union(*(t-{i} for t in ring if i in t)) for i in vertices}
   inside=set(vertices)-bd
   if q in H and len(H)==4 and len(inside)<=3:good.add(q);continue
   left=set(vertices)
   while len(left)>4:
    degree_three=[i for i in left&inside if len(graph[i]&left)==3]
    if not degree_three:break
    left.remove(max(degree_three))
   if q not in H:
    if len(left)==4:good.add(q)
   else:
    S=left&inside
    if all(sum(len(graph[v]&t) for v in t)<2*len(t) for k in range(3,len(S)+1) for t in subs(S,k)):good.add(q)
  return good
 def nextsteps(U):
  for w in subs(V,5):
   L=frozenset(x for i,x in enumerate(sorted(w)) if (-1)**i*D[w-{x}]>0)
   if len(L) not in (2,3):continue
   for X in (L,w-L):
    old={w-{x} for x in X}
    if old<=U:
     new=(U-old)|{w-{x} for x in w-X}
     validate(new)
     yield new,w-X,word(w)
 validate(T);assert not ready(T)
 first=[];same=[];two=[]
 for U,S,w in nextsteps(T):
  G=ready(U)
  first.append((w,word(S),word(G)))
  if G&S:same.append((w,G&S))
  for A,R,v in nextsteps(U):
   if R&S and (G2:=ready(A)&R&S):two.append((w,v,word(G2)))
 assert not same and any(z for w,S,z in first) and two
 print(name,'hull',word(H),'cells',len(T),'minimum_abs_minor',min(map(abs,D.values())))
 print('all first flips (support, shrinking centers, ready centers)',first)
 print('two shrinking steps (support1, support2, ready shrinking center)',two)
if __name__=='__main__':
 assert __debug__
 for j in [50,51,72,83]:
  name='wit%d.json'%j
  assert json.loads(Path(name).read_text())['T']==list(map(int,Path('all10.txt').read_text().splitlines()[j].split()[2:]))
  launch(name)
 print('PASS')

