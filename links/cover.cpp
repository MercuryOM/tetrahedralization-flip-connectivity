// Sphere catalogs from spheres.py. A configuration orbit need only be represented once.
#include<bits/stdc++.h>
#include <cassert>
using namespace std;
#define EACH(i,m) for(int rem##i=(m),i;rem##i && (i=rem##i&-rem##i);rem##i^=i)
int pc(int x){return __builtin_popcount(x);}
int id(int x){return __builtin_ctz(x);}
int low(int x){return (1<<x)-1;}
using M=vector<int>;
using U=uint64_t;
const int MAX=2048;
int N,A,H,I,h,rank2[MAX],trno[MAX],quadno[MAX],deg[12];
int remap(int t,int*m){int z=0;EACH(x,t)z|=m[id(x)];return z;}
M renamed(const M& T,int*m){M r;for(int a:T)r.push_back(remap(a,m));sort(r.begin(),r.end());return r;}
M sphere_cycle(const M& F,int a){
 int b=0,L[12]={};
 for(int f:F)if(f&a){b|=f^a;EACH(v,f^a)L[id(v)]|=f^a^v;}
 M R;int p=b;
 while(b){int j=p&-p;assert(j&& (j&b));R.push_back(j);b^=j;p=L[id(j)]&b;}
 return R;
}
bool bad_disk(const M&D,int B){
 int g[12]={},u=0;
 for(int t:D){u|=t;EACH(i,t)g[id(i)]|=t^i;}
 int S=u^B;
 for(int x=1;x;){
  x=0;EACH(j,S)if(pc(g[id(j)]&u)==3){x=j;break;}
  S^=x;u^=x;
 }
 while(S){
  int x=0;EACH(j,S)if(pc(g[id(j)]&S)<2){x=j;break;}
  if(!x)return true;
  S^=x;
 }
 return false;
}
M normalized(const M&D,int b){
 int p[12]={},fr[MAX]={};
 for(int t:D)EACH(a,t)fr[t^a]|=a;
 for(int k=0;k<b;k++)p[k]=1<<k;
 int z=b;
 while(true){
  int w=0,best=MAX;
  for(int t:D)EACH(a,t)if(!p[id(a)]){
   int y=remap(t^a,p);if(pc(y)<2)continue;
   if(pc(fr[t^a])==2&&!p[id(fr[t^a]^a)])continue;
   if(y<best)best=y,w=a;
  }
  if(!w)break;
  p[id(w)]=1<<z++;
 }
 auto R=renamed(D,p);for(int f:R)assert(pc(f)==3);return R;
}
vector<M> shapes[12],S[12];
void init(){
 int x=0,y=0,z=0; for(int t=1;t<=A;t++){
 if(pc(t)==2)rank2[t]=x++;
 if(pc(t)==3)trno[t]=y++;
 if(pc(t)==4)quadno[t]=z++;
 }
 ifstream inp("spheres.txt");int m;
 while(inp>>m){
 M F(2*m-4);for(int&t:F)inp>>t;
 if(m>N)continue;
 S[m].push_back(F);
 EACH(a,low(m)){
  auto c=sphere_cycle(F,a);int b=c.size();
  if(m-b-1<3)continue;
  M D;for(int f:F)if(!(f&a))D.push_back(f);
  int B=0;for(int i:c)B|=i;
  if(!bad_disk(D,B))continue;
  for(int k=0;k<b;k++)for(int r:{1,-1}){
   int p[12]={};for(int j=0;j<b;j++)p[id(c[(k+r*j+b)%b])]=1<<j;
   int v=b;EACH(a1,low(m)^a^B)p[id(a1)]=1<<v++;
   shapes[b].push_back(normalized(renamed(D,p),b));
  }
 }
 }
 const int count[]={0,0,0,0,1,1,2,5,14,50,233,1249};
 for(int i=4;i<=N;i++)assert(S[i].size()==count[i]);
 for(int b=3;b<=N-4;b++){
 auto&d=shapes[b];sort(d.begin(),d.end());d.erase(unique(d.begin(),d.end()),d.end());
 cerr<<"b "<<b<<" templates "<<d.size()<<"\n";
 }
}
// Each entry is a disk with boundary 0,...,b-1 and distinguished earlier
// nonboundary neighbors b,...,b+k-1. The other positions reached by walking
// the already specified boundary fans are given canonical names.
struct Template{
 short t[15]; unsigned char known,used; // local names mapped to nonprocessed labels
};
using Bucket=unordered_map<U,vector<Template>>;
map<array<int,3>,Bucket> idx;
U randtri[MAX];
int mo[12][12]; // query lists, temp only
struct Key {
 int n,bd,k;
 int r[12]={},inv[12]={};
 int take(int a){if(!r[id(a)]){r[id(a)]=1<<n;inv[n++]=a;}return r[id(a)];}
 // Tag as many unknown labels as possible by following the b marked paths.
 void trace(int mask, const M& d, int* base){
  EACH(x,mask){
   int g[12]={};int a=base[id(x)];
   for(int t:d)if(t&a)EACH(z,t^a)g[id(z)]|=t^a^z;
   int u=base[(id(x)+bd-1)%bd],v=0;
   while(true){
    int w=g[id(u)]&~v;
    if(!w)break;
    assert(pc(w)==1);take(w);v=u;u=w;
   }
  }
 }
};
Bucket& catalog(int b,int mask,int k){
 auto it=idx.find({b,mask,k});if(it!=idx.end())return it->second;
 auto&R=idx[{b,mask,k}]; R.max_load_factor(1.1f);
 for(auto&d:shapes[b]){
  int m=(d.size()+b+2)/2;if(m<b+k)continue;
  int perm[12]={};
  for(int j=0;j<b;j++)perm[j]=1<<j;
  auto rec=[&](auto&&self,int u,int left)->void{
   if(u<b+k){
    EACH(y,left){
     // allow every polarity of this edge
     
     perm[u]=y;self(self,u+1,left^y);
    }
    return;
   }
   Key p{b+k,b,k};
   for(int j=0;j<b+k;j++)p.r[id(perm[j])]=1<<j,p.inv[j]=perm[j];
   p.trace(mask,d,perm);
   // For stars of earlier nonboundary points use multiset sums with
   // unlabelled positions collapsed to a single bit. Exact check later.
   U key=0;int J=mask|(low(k)<<b);
   for(int t:d){
    int v=remap(t,p.r);
    if(v&J)key+=randtri[v]+pc(v)*U(37649);
   }
   Template E{};E.known=p.n;E.used=m;
   EACH(x,left)p.take(x);
   int l=0;for(int t:d)E.t[l++]=remap(t,p.r);
   R[key].push_back(E);
  };
  rec(rec,b,low(m)^low(b));
 }
 return R;
}
struct Choice{
 int c[12]={},J=0,b=0,mask=0,base=0;
 M disk;
};
Choice P[12];
int opp[MAX],nc,ct[MAX],links[MAX],adj[12],existsCell[MAX],top,insideCount;
int cells[64];
long long node[13],ntry[13],leaf,raw,good,rep;
int tt=0;set<M>out;
auto now0=chrono::steady_clock::now();
double secs(){return chrono::duration<double>(chrono::steady_clock::now()-now0).count();}
void push(int t){
 cells[nc++]=t;existsCell[t]=1;
 EACH(x,t){opp[t^x]|=x;ct[t^x]++;}
}
void pop(){
 int t=cells[--nc];existsCell[t]=0;
 EACH(x,t){opp[t^x]^=x;ct[t^x]--;}
}
bool core(int q){
 int u=adj[id(q)];
 while(pc(u)>=6){
  int a=0;EACH(x,u)if(pc(links[q|x]&u)==3){a=x;break;}
  if(!a)return true;
  u^=a;
 }
 return false;
}
M hull;int hpos[MAX];
bool verify(){
 // Exact checks of all faces, Euler and link core restrictions.
 int g[12]={},f[12]={};
 for(int j=0;j<nc;j++){
  int t=cells[j];EACH(x,t){if(ct[t^x]!=2-hpos[t^x])return false;g[id(x)]|=t^x;f[id(x)]++;}
 }
 int E=0;
 for(int i=0;i<N;i++){
  int d=pc(g[i]);if(d<6||f[i]!=2*d-(i<h?P[i].b+2:4))return false;E+=d;
 }
 if(E!=2*(nc+N+h-3))return false;
 fill_n(links,1<<N,0);copy_n(g,N,adj);
 for(int j=0;j<nc;j++){int t=cells[j];EACH(x,t)EACH(y,(t^x)&(x-1))links[x|y]|=t^x^y;}
 EACH(q,I)if(!core(q))return false;

 // Full link circle for interior edges: BFS on the circle graph.
 for(int i=0;i<N;i++){
  int q=1<<i;EACH(x,g[i]&(q-1)){
   int v=q|x, L=links[v], ring[12]={};
   for(int j=0;j<nc;j++)if((cells[j]&v)==v){
    int z=cells[j]^v;EACH(a,z)ring[id(a)]|=z^a;
   }
   int reached=L&-L,work=reached;
   while(work){int a=work&-work;work^=a;work|=ring[id(a)]&~reached;reached|=ring[id(a)];}
   if(reached!=L)return false;
  }
 }
 return true;
}
M canonical(){
 int best=-1,cost[12]={};M code;
 for(int i=0;i<h;i++)cost[i]=pc(adj[i])*pc(adj[i])+P[i].b;
 for(int f:hull){int z=0;EACH(x,f)z+=cost[id(x)];best=max(best,z);}
 for(int f:hull){
  int z=0;EACH(x,f)z+=cost[id(x)];if(z<best)continue;
  M v;EACH(x,f)v.push_back(x);
  do{
   int m[12]={};int t=0,L=0,d[256]={},inv[12]={};
   for(int x:v)inv[L]=x,m[id(x)]=1<<L++;
   d[t++]=f|opp[f];
   int seen[MAX]={};
   for(int j=0;j<t&&L<N;j++){
    int a=d[j];if(seen[a])continue;seen[a]=1;
    EACH(x,a)if(!m[id(x)])inv[L]=x,m[id(x)]=1<<L++;
    int y=remap(a,m);
    EACH(x,y){
     int b=inv[id(x)],w=opp[a^b]^b;
     if(w){assert(t<256||L>=N);if(t<256)d[t++]=(a^b)|w;}
    }
   }
   if(L<N){ M k(cells,cells+nc);return k; }
   M k;for(int j=0;j<nc;j++)k.push_back(remap(cells[j],m));sort(k.begin(),k.end());
   if(code.empty()||k<code)code=move(k);
  }while(next_permutation(v.begin(),v.end()));
 }
 return code;
}
void fillinside(){
 int f=0;
 for(int j=0;j<nc&&!f;j++){int t=cells[j];EACH(x,t)if(!((t^x)&H)&&ct[t^x]==1){f=t^x;break;}}
 if(!f){
  raw++;if(!verify())return;good++;
  auto k=canonical();if(!out.insert(k).second)return;
  cout<<N<<" "<<h;for(int t:k)cout<<" "<<t;cout<<"\n";rep++;return;
 }
 EACH(x,I^f){
  int t=f|x;
  if(existsCell[t])continue;
  bool ok=true;EACH(a,t)if(ct[t^a]>=2)ok=false;
  if(ok){push(t);fillinside();pop();}
 }
}
int farLeft[12],maps[12][MAX],previous[12],mode=0;
int minimum,rootFrom,rootTo,rootNo;
void search(int i,int seen,int forced,int extra){
 node[i]++;
 if(i==h){leaf++;fillinside();return;}
 auto&u=P[i];
 int q=1<<i,b=u.b,k=0;
 int used=u.base,S0=u.mask;
 // triangles containing a processed vertex are completely known
 M d;int B=0;
 for(int j=0;j<nc;j++)if(cells[j]&q){int t=cells[j]^q;d.push_back(t);B|=t;}
 int Y=(B&low(i))&~used;
 EACH(y,Y)u.c[b+k++]=y;
 Key key{b+k,b,k};
 for(int j=0;j<b+k;j++)key.r[id(u.c[j])]=1<<j,key.inv[j]=u.c[j];
 key.trace(S0,d,u.c);U sig=0;
 for(int t:d){
  int v=remap(t,key.r);sig+=randtri[v]+pc(v)*U(37649);
 }
 auto&bucket=catalog(b,S0,k);
 auto it=bucket.find(sig);if(it==bucket.end())return;
 int remain=A^low(i+1);
 for(int j=0;j<key.n;j++)remain&=~key.inv[j];
 for(auto&E:it->second){
  if(E.used-key.n>pc(remain)||E.known!=key.n)continue;
  if(h==4&&E.used<7)continue;
  if((mode&1)&&i&&E.used<minimum)continue;
  if(!i){rootNo++;if(rootNo<rootFrom||rootNo>=rootTo)continue;minimum=E.used;}
  auto rec=[&](auto&&self,int a,int free,int found)->void{
   if(a<E.used){
    EACH(x,free&(H|found|((free&I&~found)&-(free&I&~found)))){
     key.inv[a]=x;self(self,a+1,free^x,found|x);
    }
    return;
   }
   ntry[i]++;
   int c0=nc,force=forced,prev=0,touched=0;
   
   for(int t0:E.t){
    if(!t0)break;
    int t=remap(t0,key.inv);
    if(t&low(i)){
     if(!existsCell[t|q])goto done;
     prev++;
    }else{
     int w=t|q;
     EACH(x,w)if(ct[w^x]>=2)goto done;
     push(w);
     
    }
    touched|=t;
    
   }
   if(prev!=int(d.size()))goto done;
   // Euler budget on remaining tetrahedra. Counts already fixed stars.
   if(nc>N*(N-1)/2-N-h+3)goto done;
   search(i+1,found|touched,force,0);
   done: while(nc>c0)pop();
  };
  rec(rec,key.n,remain,seen);
 }
}
int main(int argc,char**argv){
 assert(argc>=3);N=atoi(argv[1]);h=atoi(argv[2]);assert(N<=10&&h>=4&&h<=N);
 A=low(N);H=low(h);I=A^H;
 rootFrom=argc>3?atoi(argv[3]):0;rootTo=argc>4?atoi(argv[4]):INT_MAX;
 mode=h==4;
 mt19937_64 rng(823);for(auto&r:randtri)r=rng();
 init();int count=0;
 for(auto&X:S[h]){
  int m[12]={},g[12]={},u=0;
  for(int f:X)EACH(x,f)g[id(x)]|=f^x;
  for(int j=0;j<h;j++){
   int best=0,pick=0;EACH(x,H^u){
    int z=pc(g[id(x)]),w=200*pc(g[id(x)]&u)+z;
    if(w>best)pick=x,best=w;
   }
   m[id(pick)]=1<<j;u|=pick;
  }
  hull=renamed(X,m);
  bool skip=false;
  for(int i=0;i<h;i++){
   auto c=sphere_cycle(hull,1<<i);auto&z=P[i];z.b=c.size();
   if(z.b>N-4)skip=true;
   z.base=z.mask=0;
   for(int j=0;j<z.b;j++){
    z.c[j]=c[j];z.base|=c[j];if(c[j]<(1<<i))z.mask|=1<<j;
   }
  }
  if(skip)continue;
  for(int f:hull)hpos[f]=1;
  rootNo=0;
  search(0,H,0,0);
  for(int f:hull)hpos[f]=0;
  cerr<<"sphere "<<++count<<" roots "<<rootNo<<" secs "<<secs()<<" nodes ";
  for(int i=0;i<=h;i++)cerr<<node[i]<<"/"<<ntry[i]<<" ";
  cerr<<" raw "<<raw<<" pass "<<good<<" rep "<<rep<<endl;
  cout.flush();
 }
 cerr<<"DONE n="<<N<<" h="<<h<<" spheres "<<count<<" total "<<rep<<" secs "<<secs()<<endl;
}



