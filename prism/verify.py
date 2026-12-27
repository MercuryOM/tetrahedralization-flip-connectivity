"""Self-contained integer verifier. No libraries or prior code required."""
from itertools import combinations as C
from collections import Counter,defaultdict
if not __debug__:
    raise RuntimeError("Enable Python assertions")
A=(0,1,2);B=(3,4,5)
F=((0,1,4),(1,2,5),(0,2,3),(0,3,4),(1,4,5),(2,3,5))
CAP=((0,1,3,4),(1,2,4,5),(0,2,3,5))
G=((0,4),(1,5),(2,3))
base=[(10,0,0),(0,10,0),(-10,-10,0),(10,1,10),(-1,9,10),(-9,-10,10)]
def sample(k):
 # s=i/(k+1), u=(-1,3), v=(1,0); delta=1/10000.
 D=k+1;H=10000
 return [tuple(x*D**3*H**2 for x in t)for t in base]+[(-D*H*i*i+i**3,3*D*H*i*i,(5*D+i)*D**2*H**2)for i in range(1,D)]
def det(P,t):
 a,b,c,d=[P[i] for i in t]
 x,y,z=[b[i]-a[i] for i in range(3)]
 u,v,w=[c[i]-a[i] for i in range(3)]
 r,s,f=[d[i]-a[i] for i in range(3)]
 return (y*w-z*v)*r+(z*u-x*w)*s+(x*v-y*u)*f
def signs(P):return {t:det(P,t)for t in C(range(len(P)),4)}
def boundary(T,D):
 V=Counter()
 for t in T:
  for j in range(4):V[t[:j]+t[j+1:]]+=(-1)**j*(1 if D[t]>0 else -1)
 return {f:v for f,v in V.items()if v}
def hull(P):
 H={}
 for f in C(range(len(P)),3):
  s={(det(P,(*f,i))>0) for i in range(len(P))if i not in f}
  if len(s)==1:H[f]=-1 if True in s else 1
 return H
def mesh(k,i):
 T=list(CAP)+[(0,1,2,6),(3,4,5,k+5)]+[(*f,i)for f in F]
 for j in range(6,k+5):
  T.extend([(*e,j,j+1) for e in C(A if j<i else B,2)])
 return frozenset(tuple(sorted(x)) for x in T)
def rules(P,D):
 R=[];occ=set();pierce=defaultdict(set)
 for w in C(range(len(P)),5):
  a=set(x for i,x in enumerate(w) if D[w[:i]+w[i+1:]]*(-1)**i>0)
  b=set(w)-a
  if len(a)>len(b):a,b=b,a
  if len(a)==1:occ.add(tuple(sorted(b)));continue
  def side(s):return frozenset(tuple(v for v in w if v!=y)for y in s)
  e=tuple(sorted(a));f=tuple(sorted(b));pierce[f].add(e)
  R.append((side(a),side(b),e))
 return R,occ,pierce
def steps(T,R,guards=()):
 for a,b,e in R:
  if a<=T:yield (T-a)|b,e,2
  if b<=T and e not in guards:yield (T-b)|a,e,3
def graph(T,R,guards=()):
 Q=[T];seen={T:0}
 for t in Q:
  for u,e,i in steps(t,R,guards):
   if u not in seen:seen[u]=seen[t]+1;Q.append(u)
 return seen
def enumerate_all(P,D,H,occ,pierce):
 # Disjoint Radon sides between two empty tetrahedra preclude compatibility.
 E=list(set(D)-occ);edge={x:set(C(x,2)) for x in E}
 cut={x:set().union(*(pierce[f]for f in C(x,3)))for x in E}
 bad={t:{u for u in E if t==u or edge[t]&cut[u] or edge[u]&cut[t]}for t in E}
 adj=defaultdict(set)
 for t in E:
  for f in C(t,3):adj[f].add(t)
 def visit(T,W,Y):
  if not W:
   assert boundary(T,D)==H and len(set().union(*T))==len(P)
   yield T;return
  L=min((adj[f]&Y for f in W),key=len)
  for t in L:yield from visit(T|{t},W^set(C(t,3)),Y-bad[t])
 return list(visit(frozenset(),set(H),set(E)))
def check(P,exhaust=False):
 k=len(P)-6;D=signs(P);assert min(map(abs,D.values()))>0
 R,occ,cut=rules(P,D);H=hull(P)
 assert set(H)=={A,B,(1,3,4),(0,1,3),(0,3,5),(0,2,5),(1,2,4),(2,4,5)}
 assert not any(cut[f]for f in F)
 for r in range(6,k+5):
  for f in C(set(range(k+6))-{r,r+1},3):
   assert det(P,(*f,r))*det(P,(*f,r+1))>0
  x,y=P[r:r+2]
  def side(z):return sum(a*(b-c) for a,b,c in zip((-2,1,0),z,x))
  proj=[(side(P[v])*(y[2]-x[2])-side(y)*(P[v][2]-x[2]))for v in range(k+6)if v not in {r,r+1}]
  assert all(proj)and sum(t<0 for t in proj)==2
 for i in range(6,k+6):
  T=mesh(k,i); assert boundary(T,D)==H and T.isdisjoint(occ)
 print('k',k,'min abs determinant',min(map(abs,D.values())),'side signs and canonical states PASS')
 if k in [1,2]:
  for i in range(6,k+6):
   T=mesh(k,i);assert sorted((e,m)for t,e,m in steps(T,R))==sorted((g,3)for g in G)
 if k==2:
  for g in G:
   l,h=g;T=mesh(2,6);U=mesh(2,7)
   # Remove the guard, then change side diagonals in cyclic order.
   seq=[(g,3)]
   for i in range(3):
    v=(l+1+i)%3;seq.extend([((v,7),2),((3+v,6),3)])
   seq.append((g,2))
   t=T
   for e,m in seq:
    t,=[u for u,x,r in steps(t,R)if e==x and r==m]
    assert (0,1,2,6) in t and (3,4,5,7) in t
   assert t==U
   print('bridge',g,seq)
 if exhaust:
  allT=enumerate_all(P,D,H,occ,cut)
  assert len(allT)=={1:26,2:176,3:1675,4:19599}[k]
  print('all T',len(allT))
  assert len(allT)==len(set(allT))
  for r in range(4):
   for g in C(G,r):
    S={t for t in allT if set(g)<={e for u in t for e in C(u,2)}}
    a=len(S);comp=[]
    if k==1: assert a==[26,13,5,1][r]
    if k<=2 and r==3: assert S=={mesh(k,i) for i in range(6,k+6)}
    while S:
     t=next(iter(S));w=graph(t,R,g)
     assert set(w)<=S;S-=set(w);comp.append(len(w))
    print('fixed',g,'vertices',a,'component sizes',sorted(comp))
    assert len(comp)==(k if r==3 else 1)
  if k==2:assert graph(mesh(2,6),R)[mesh(2,7)]==8
if __name__=='__main__':
 P=base+[(0,0,5),(0,0,6)]
 D=signs(P)
 assert min(map(abs,D.values()))==10
 for f in C(range(6),3):assert det(P,(*f,6))*det(P,(*f,7))>0
 for k in [1,2]:check(P[:6+k],True)
 for k in [3,4,8,16]:check(sample(k),k<=4)
 print('PASS prism')
