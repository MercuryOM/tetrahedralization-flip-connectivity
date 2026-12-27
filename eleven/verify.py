"""Independent reconstruction: use only routes and RUP records. No SAT solver."""
from itertools import combinations as C, product
from pathlib import Path
from collections import Counter
import json, subprocess, tempfile
if not __debug__:
    raise RuntimeError("Enable Python assertions")
HERE=Path(__file__).resolve().parent
SRC=HERE
V=range(11)
W=range(10)
ids={t:i for i,t in enumerate(C(V,4),1)}
cells={t:i for i,t in enumerate(C(W,4),331)}
def srt(w):return tuple(sorted(w))
def D(*w):
    return ids[srt(w)]*(-1)**sum(x>y for x,y in C(w,2))

def case(mode,left,right,exe):
    raw=[]
    def forbid(*true):
        raw.append(' '.join(str(-v) for v in true)+' 0\n')
    def must(d):forbid(-d)
    # Glue oriented triangles to each horizontal ring edge; cross-edge neighbors are intersections.
    rings=[(1,2,3),(4,5,6),(7,8,9)]
    def around(r):return list(zip(r,r[1:]+r[:1]))
    for r in rings:
        for a,b in around(r):must(D(0,10,a,b))
    owners={}
    def record(w,owner):
        assert srt((0,*w)) not in owners
        owners[srt((0,*w))]=owner
        for z in (0,10):must(D(z,*w))
    for sign,L,U,owner in [(left,*rings[:2],0),(right,*rings[1:],10)]:
        S,T=(L,U) if sign==1 else (U,L)
        nbr={x:set() for x in L+U}
        for k,x in enumerate(S):
            for y in (T[k],T[(k+1)%3]):
                must(D(0,10,x,y))
                nbr[x].add(y);nbr[y].add(x)
        for r in (L,U):
            for a,b in around(r):
                z,=nbr[a]&nbr[b]
                record((a,b,z) if r==L else (b,a,z),owner)
    if mode=='loose':record((1,3,2),0)
    if mode!='univ':record((7,8,9),10)
    for t,n in cells.items():
        if 0 in t:must(n if t in owners else -n)
    # For each signed 3-term identity choose sign of first factor in each term and the common product.
    for a,b in C(V,2):
        for c,d,e,f in C([v for v in V if v!=a and v!=b],4):
            x,y,z,t,u,v=[D(a,b,i,j) for i,j in [(c,d),(e,f),(c,e),(d,f),(c,f),(d,e)]]
            for g,i,j,k in product((-1,1),repeat=4):
                forbid(i*x,i*g*y,j*z,-j*g*t,k*u,k*g*v)
    # If one actual simplex is selected, each opposite-side label forces some other simplex.
    for f in C(W,3):
        if mode=='univ' and (0 in f or f in (rings[0],rings[2])):continue
        slots=[(D(*f,w),cells[srt((*f,w))]) for w in W if w not in f]
        for d,X in slots:
            for e,Y in slots:
                if X==Y:continue
                for sg in (-1,1):
                    if X<Y:forbid(X,Y,sg*d,sg*e)
                    forbid(X,sg*d,-sg*e,*(-Z for _,Z in slots if Z!=X))
    # Signed minor constraints for an ordered circuit, given its small side A.
    def signs(w,A,sg):
        return [sg*(1 if x in A else -1)*(-1)**i*D(*(v for v in w if v!=x))
                for i,x in enumerate(w)]
    def sides(w,A):
        return tuple({srt(set(w)-{x}) for x in w if (x in A)==q} for q in (True,False))
    def twin(t):return (*t[1:],10) if 0 in t else t
    def extend(s):
        s=set(s)
        for t,d in ids.items():
            if t[0]==0 and t[-1]!=10 and (d in s or -d in s):
                s.add(-ids[twin(t)] if d in s else ids[twin(t)])
        return s
    # Recompute the physical circuit on the original labels (10 moves from first to last).
    def inspect_last(w,old,new,S):
        cone=[t for t in old if 0 in t]
        assert len(cone)==2 and all(t in owners for t in cone)
        z,={owners[t] for t in cone}
        real=(lambda t:t) if z==0 else twin
        A=verify_step(real(w),{real(t) for t in old},S)
        assert A==({real(t) for t in old},{real(t) for t in new})
        assert extend(S)==set(S)
        before=set.intersection(*(set(t) for t in cone))-{0}
        after=set.intersection(*(set(t) for t in new if 0 in t))-{0}
        assert len(before)==len(after)==2 and not before&after
        if mode=='univ':
            assert len(before&set(rings[1]))==1
        return z
    direct=Counter()
    for w in C(W,5):
        for sg in (1,-1):
            forbid(*signs(w,(),sg))
            if w[0]!=0:continue
            for pair in C(w,2):
                a,b=sides(w,pair)
                for old,new in [(a,b),(b,a)]:
                    cones=[x for x in old if 0 in x]
                    if len(cones)!=2 or any(t not in owners for t in cones):continue
                    if len({owners[t] for t in cones})!=1:continue
                    S=extend(signs(w,pair,sg))
                    z=inspect_last(w,old,new,S)
                    direct[z]+=1
                    forbid(*S,*(cells[t] for t in old))
    tag=f'{left}_{right}'
    routes=json.loads((SRC/f'{mode}{tag}routes.json').read_bytes())
    hist=Counter();owners_used=Counter()
    for need,blocks,conditions in routes:
        assert all(0<abs(d)<=330 for d in conditions)
        S=set(conditions);assert not any(-d in S for d in S)
        active={tuple(t) for t in need}
        assert all(t in cells and (0 not in t or t in owners) for t in active)
        assert 2<=len(blocks)<=(3 if mode=='loose' else 4)
        hist[len(blocks)]+=1
        for n,B in enumerate(blocks,1):
            w=tuple(B)
            assert len(set(w))==5 and set(w)<=set(W) and w==srt(w)
            assert (0 in w)==(n==len(blocks))
            old,new=verify_step(w,active,S)
            if 0 in w:owners_used[inspect_last(w,old,new,S)]+=1
            active=active-old|new
        forbid(*S,*(cells[tuple(t)] for t in need))
    proof=SRC/f'{mode}Ev{tag}.rup'
    result=subprocess.run([str(exe),str(proof)],input=''.join(raw).encode(),
                          stdout=subprocess.PIPE,check=True)
    print(mode,tag,'direct signed',dict(direct),'lengths',dict(sorted(hist.items())),
          'final apex',dict(owners_used),result.stdout.decode().strip(),flush=True)

def verify_step(w,active,S):
    groups=[set(),set()]
    for j,x in enumerate(w):
        t=srt(set(w)-{x})
        v=ids[t]
        assert (v in S)!=(-v in S)
        groups[(j+(v in S))%2].add(t)
    assert sorted(map(len,groups))==[2,3]
    if groups[1]<=active:groups.reverse()
    assert groups[0]<=active and not groups[1]&active
    return tuple(groups)
if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as folder:
        exe = Path(folder).resolve() / "count_rup.exe"
        subprocess.run(["g++", "-std=c++17", "-O3", str(HERE/"count_rup.cpp"),
                        "-o", str(exe)], cwd=folder, check=True)
        for mode in ("univ", "loose"):
            for s,t in product((1,-1), repeat=2):
                case(mode,s,t,exe)
    print("PASS eight refutations")
