
"""Recheck all certificates; --rebuild regenerates the abstract covering in ./rebuild.
The external old lists are read only on explicit --old. No computer algebra or SAT imports."""
import argparse,os,sys,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
here=Path(__file__).resolve().parent
def main():
 assert __debug__
 p=argparse.ArgumentParser()
 p.add_argument('--rebuild',action='store_true')
 p.add_argument('--old',action='store_true')
 p.add_argument('--jobs',type=int,default=4)
 p.add_argument('--catalog-only',action='store_true')
 opt=p.parse_args()
 os.chdir(here)
 py=[sys.executable,'-B','-X','utf8']
 if opt.rebuild:
  new=here/'rebuild'
  new.mkdir(exist_ok=True)
  if new.resolve()!=new:raise ValueError('Expect a regular subdirectory')
  env=dict(os.environ,TEMP=str(new),TMP=str(new),TMPDIR=str(new))
  subprocess.run(py+[str(here/'spheres.py'),'10'],cwd=new,env=env,check=True)
  cmd=['g++','-std=c++17','-O3','-march=native',str(here/'cover.cpp'),'-o',str(new/'cover.exe')]
  subprocess.run(cmd,cwd=new,env=env,check=True)
  def run(item):
   n,h=item
   stem='cover-%d-%d'%(n,h)
   with (new/(stem+'.txt')).open('wb') as out,(new/(stem+'.log')).open('wb') as err:
    subprocess.run([str(new/'cover.exe'),str(n),str(h)],env=env,cwd=new,stdout=out,stderr=err,check=True)
   print('rebuilt',stem,flush=True)
  with ThreadPoolExecutor(max_workers=opt.jobs) as pool:
   list(pool.map(run,[(n,h) for n in range(10,6,-1) for h in range(4,n+1)]))
 flags=(['--old'] if opt.old else [])+(['--rebuild'] if opt.rebuild else [])
 subprocess.run(py+['compare.py']+flags,check=True)
 if opt.catalog_only:return
 for f in ['witness.py','local.py','octa.py','identify.py','certificate.py']:
  print('checking',f,flush=True)
  subprocess.run(py+[f],check=True)
 print('PASS all finite checks')
if __name__=='__main__':main()

