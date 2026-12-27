
"""Cross-check generated lists by an explicit isomorphism invariant, with optional legacy audit."""
from base import *
from certificate import pivot
import gzip,sys
assert __debug__
existing=list(loadfile('all10.txt'))
assert len(existing)==152
record={canon(T) for n,h,T in existing}
assert len(record)==152
combined=set()
for n in range(7,11):
 for h in range(4,n+1):
  f=('rebuild/' if '--rebuild' in sys.argv else 'catalog/')+'cover-%d-%d'%(n,h)
  K=list(loadfile(f+'.txt'))
  last=Path(f+'.log').read_text().splitlines()[-1]
  assert last.startswith('DONE n=%d h=%d spheres '%(n,h)) and ' total %d secs '%len(K) in last
  for m,g,T in K:
   assert (m,g)==(n,h) and not pivot(T)
   combined.add(canon(T))
  print('cover',n,h,len(K))
assert combined==record
print('PASS all 152 records by relabeling')
if '--old' in sys.argv:
 for n in [9,10]:
  C=Counter();legacy=set()
  book=gzip.open('../Audit1/old/meshes10.txt.gz','rt') if n==10 else open('../Audit1/old/meshes9.txt')
  with book:
   for line in book:
    m,h,*T=map(int,line.split())
    assert m==n
    y=bool(pivot(T));C[y]+=1
    if not y:legacy.add(canon(T))
  print('legacy',n,'ready',C[True],'remaining',C[False])
  assert (not legacy if n==9 else legacy==record)
 print('PASS archived cover difference empty')

