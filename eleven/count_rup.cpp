// Counts falsified occurrences, no watched literals or third-party libraries.
// Read whitespace-separated base clauses terminated by zero from stdin.
// Input certificates contain additions only.
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <array>
#include <vector>
#include <algorithm>
#include <fstream>
#include <sstream>
#include <iostream>
#include <cassert>
#include <cstdlib>
using namespace std;
constexpr int N=540;
using Row=vector<int>;
vector<Row> rows;
vector<int> hit[2*N+1];
vector<unsigned char> initial,rem;
Row root;
void add(Row x){
    sort(x.begin(),x.end());
    x.erase(unique(x.begin(),x.end()),x.end());
    assert(x.size() && x.size()<255);
    if(x.size()==1){root.push_back(x[0]);return;}
    for(int l:x) hit[N-l].push_back(rows.size());
    initial.push_back(x.size());rows.push_back(move(x));
}
bool clash(const Row& target){
    array<bool,2*N+1> truth{};
    Row trail;
    for(int v:target) trail.push_back(-v);
    trail.insert(trail.end(),root.begin(),root.end());
    rem=initial;
    for(size_t i=0;i<trail.size();++i){
        int v=trail[i];
        if(truth[N+v])continue;
        if(truth[N-v])return true;
        truth[N+v]=true;
        for(int k:hit[N+v]){
            if(--rem[k]==0)return true;
            if(rem[k]==1){
                auto &x=rows[k];
                auto pos=find_if(x.begin(),x.end(),[&](int z){return !truth[N-z];});
                assert(pos!=x.end());
                if(!truth[N+*pos])trail.push_back(*pos);
            }
        }
    }
    return false;
}
int main(int argc,char**argv){
    assert(argc==2);
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int a;Row row;int count=0;
    while(cin>>a){
        if(a){assert(a>=-N && a<=N);row.push_back(a);}
        else{add(row);row.clear();++count;}
    }
    assert(cin.eof() && row.empty() && count>0);
    ifstream in(argv[1]);string line;int n=0;bool done=false;
    while(getline(in,line)){
        if(line.empty())continue;
        assert(!done);
        istringstream src(line);
        bool ended=false;
        while(src>>a){
            assert(!ended);
            if(!a)ended=true;
            else {assert(a>=-N && a<=N);row.push_back(a);}
        }
        assert(ended && src.eof());
        ++n;
        if(!clash(row)){cerr<<"RUP fails at addition "<<n<<endl;return 1;}
        if(row.empty())done=true;else add(row);
        row.clear();
    }
    assert(done);
    cout<<"base="<<count<<" additions="<<n<<" EMPTY"<<endl;
}
