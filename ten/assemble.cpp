#ifdef NDEBUG
#error Assertions must remain enabled
#endif
#include <bits/stdc++.h>
#include <cassert>
using namespace std;
using U = uint64_t;
#define EACH(i, m)                                                             \
  for (int tmp##i = (m), i; tmp##i && ((i = tmp##i & -tmp##i), 1); tmp##i ^= i)
int pc(int x) { return __builtin_popcount(x); }
int id(int x) { return __builtin_ctz(x); }
int N, H; // input size, hull size
using Mesh = vector<int>;
int total(int n) { return (1 << n) - 1; }
int sumset(const Mesh &T) {
  int a = 0;
  for (int x : T)
    a |= x;
  return a;
}
bool forest(const Mesh &D, int B) {
  int g[12] = {}, a = sumset(D), s = a ^ B;
  if (pc(s) < 3)
    return true;
  for (int t : D)
    EACH(x, t) g[id(x)] |= t ^ x;
  bool again = true;
  while (again) {
    again = false;
    EACH(x, s) if (pc(g[id(x)] & a) == 3) {
      s ^= x;
      a ^= x;
      again = true;
    }
  }
  again = true;
  while (again) {
    again = false;
    EACH(x, s) if (pc(g[id(x)] & s) < 2) {
      s ^= x;
      again = true;
    }
  }
  return !s;
}
vector<Mesh> spheres[12], disk[12];
Mesh cycle(const Mesh &S, int q) {
  int g[12] = {};
  int B = 0;
  for (int t : S)
    if (t & q) {
      B |= t ^ q;
      EACH(x, t ^ q) g[id(x)] |= t ^ q ^ x;
    }
  Mesh c;
  int x = B & -B;
  while (x) {
    c.push_back(x);
    B ^= x;
    int z = g[id(x)] & B;
    x = z & -z;
  }
  assert(!B);
  return c;
}
Mesh renameFaces(const Mesh &D, const int *m) {
  Mesh R;
  R.reserve(D.size());
  for (int t : D) {
    int v = 0;
    EACH(x, t) v |= m[id(x)];
    R.push_back(v);
  }
  sort(R.begin(), R.end());
  return R;
}
void prepare() {
  ifstream in("spheres.txt");
  assert(in.good());
  int n;
  while (in >> n) {
    Mesh S(2 * n - 4);
    for (int &t : S)
      in >> t;
    spheres[n].push_back(S);
    if (n > N)
      continue;
    EACH(q, total(n)) {
      Mesh D;
      for (int t : S)
        if (!(t & q))
          D.push_back(t);
      auto c = cycle(S, q);
      int b = c.size(), k = n - b - 1;
      int B = 0;
      for (int x : c)
        B |= x;
      if (k < 3 || forest(D, B))
        continue;
      Mesh interior;
      EACH(x, total(n) ^ B ^ q) interior.push_back(x);
      int m[12] = {};
      // Arbitrary embedding of a boundary cycle into a fixed cyclic order
      // and arbitrary injection of the other k vertices.
      for (int dir : {-1, 1})
        for (int start = 0; start < b; start++) {
          for (int j = 0; j < b; j++)
            m[id(c[j])] = 1 << ((start + dir * j + b) % b);
          Mesh p;
          for (int j = b; j < N - 1; j++)
            p.push_back(1 << j);
          do {
            for (int j = 0; j < k; j++)
              m[id(interior[j])] = p[j];
            disk[b].push_back(renameFaces(D, m));
            reverse(p.begin() + k, p.end());
          } while (next_permutation(p.begin(), p.end()));
        }
    }
  }
  for (int b = 3; b <= N - 4; b++) {
    auto &d = disk[b];
    sort(d.begin(), d.end());
    d.erase(unique(d.begin(), d.end()), d.end());
    cerr << "boundary " << b << " bad disks " << d.size() << endl;
  }
}
const int MAXX = 1 << 12;
int mp[12][12], bdeg[12];
U weights[MAXX]; // indexing only. Collisions are checked by exact equality
struct Row {
  U hash;
  int ind;
  int cost;
  bool operator<(const Row &r) const {
    return hash != r.hash ? hash < r.hash : cost < r.cost;
  }
};
int low[12], budget;
// Twelve times (#tetrahedra touching the hull - #edges touching the hull)
// distributed across hull vertices. See the Euler bound in the proof.
int cost(const Mesh &D, int j) {
  int sum = 0, seen = 0;
  for (int t : D) {
    int a = 0;
    EACH(x, t) a |= mp[j][id(x)];
    sum += 12 / (1 + pc(a & total(H)));
    seen |= a;
  }
  return sum - 12 * pc(seen) + 6 * pc(seen & total(H));
}
vector<Row> rows[12];
Mesh chosen[12], hull;
int freq[MAXX];
long long visits[12], completeCount, raw, uniqueCnt;
int pairindex[MAXX];
U signature(const Mesh &D, int q) {
  U ans = 0;
  for (int t : D)
    if (t & q)
      ans |= 1ULL << pairindex[t ^ q];
  return ans;
}
void initRows(int j) {
  auto c = cycle(hull, 1 << j);
  int b = bdeg[j] = c.size(), a = total(N) ^ (1 << j);
  for (int x : c)
    a ^= x;
  EACH(x, a) c.push_back(x);
  for (int r = 0; r < N - 1; r++) {
    mp[j][r] = c[r];
  }
  auto &d = disk[b];
  auto &R = rows[j];
  R.clear();
  // first pivot: use symmetry among interior labels only
  for (int i = 0; i < (int)d.size(); i++) {
    if (H == 4 && pc(sumset(d[i])) <= 6)
      continue;
    if (!j) {
      int k = pc(sumset(d[i]) & ~total(H - 1));
      if ((sumset(d[i]) & ~total(H - 1)) != (total(k) << (H - 1)))
        continue;
      int m[12];
      for (int l = 0; l < N - 1; l++)
        m[l] = 1 << l;
      bool ok = true;
      while (next_permutation(m + H - 1, m + H - 1 + k))
        if (renameFaces(d[i], m) < d[i]) {
          ok = false;
          break;
        }
      if (!ok)
        continue;
      R.push_back({0, i, cost(d[i], j)});
    } else {
      U h = 0;
      for (int t : d[i]) {
        int y = 1 << j;
        EACH(x, t) y |= mp[j][id(x)];
        if (y & total(j))
          h += weights[y];
      }
      R.push_back({h, i, cost(d[i], j)});
    }
  }
  sort(R.begin(), R.end());
  low[j] = 100000;
  for (auto r : R)
    low[j] = min(low[j], r.cost);
}
set<Mesh> outputs;
int edgeg[MAXX][12], faceg[MAXX];
bool manifold(const Mesh &T) {
  // T is closed after coning the boundary to bit (1<<N).
  int V = 1 << (N + 1);
  int used = 0;
  int ec = 0;
  int neighbors[12] = {}, triangles[12] = {}, edge_count[12] = {};
  for (int t : T) {
    used |= t;
    EACH(x, t) {
      faceg[t ^ x] |= x;
      neighbors[id(x)] |= t ^ x;
      triangles[id(x)]++;
      EACH(y, t ^ x) {
        int e = t ^ x ^ y;
        edgeg[e][id(x)] |= y;
      }
    }
  }
  bool ok = used == V - 1;
  for (int t : T)
    EACH(x, t) {
      int f = t ^ x;
      if (faceg[f]) {
        if (pc(faceg[f]) != 2)
          ok = false;
        faceg[f] = 0;
      }
      EACH(y, t ^ x) {
        int e = t ^ x ^ y;
        if (!edgeg[e][id(x)])
          continue;
        ec++;
        EACH(w, e) edge_count[id(w)]++;
        int a = x;
        while (a) {
          int z = a & -a;
          a ^= z;
          a |= edgeg[e][id(z)];
          edgeg[e][id(z)] = 0;
        }
      }
    }
  // all actual closed spheres have one circle per edge and Euler characteristic
  // zero.
  for (int j = 0; j <= N; j++)
    if (2 * pc(neighbors[j]) != triangles[j] + 4 ||
        edge_count[j] != pc(neighbors[j]))
      ok = false;
  return ok && ec == (int)T.size() + N + 1;
}
Mesh canon(const Mesh &T) {
  // T contains a distinguished apex N. Start with an ordered tetrahedron
  // through N and label by a deterministic traversal across shared triangles.
  for (int t : T)
    EACH(x, t) faceg[t ^ x] |= x;
  Mesh best;
  int g[12] = {};
  for (int t : T)
    EACH(x, t) g[id(x)]++;
  int mx = 0;
  for (int f : hull) {
    int z = 0;
    EACH(x, f) z += g[id(x)] * g[id(x)];
    mx = max(mx, z);
  }
  for (int f : hull) {
    int z = 0;
    EACH(x, f) z += g[id(x)] * g[id(x)];
    if (z != mx)
      continue;
    int p[12] = {};
    int j = 0;
    EACH(x, f) p[j++] = x;
    do {
      int m[12] = {};
      m[N] = 1 << N;
      int L = 0;
      for (int k = 0; k < 3; k++)
        m[id(p[k])] = 1 << L++;
      // Grow only by a triangle with exactly one already known coface.
      while (L < N) {
        int pick = INT_MAX, add = 0;
        for (int t : T)
          EACH(x, t) {
            if (m[id(x)])
              continue;
            int v = t ^ x, w = v | (faceg[v] ^ x), r = 0;
            EACH(y, w) r |= m[id(y)];
            if (pc(r) != 4)
              continue;
            int k = r * MAXX + (r ^ m[id(faceg[v] ^ x)]);
            if (k < pick) {
              pick = k;
              add = x;
            }
          }
        if (!add)
          break;
        m[id(add)] = 1 << L++;
      }
      if (L == N) {
        auto R = renameFaces(T, m);
        if (best.empty() || R < best)
          best = move(R);
      }
    } while (next_permutation(p, p + 3));
  }
  for (int t : T)
    EACH(x, t) faceg[t ^ x] = 0;
  return best;
}
void fill(Mesh &T) {
  int f = 0;
  for (int t : T) {
    EACH(x, t) if (!(total(H) & (t ^ x)) && freq[t ^ x] == 1) {
      f = t ^ x;
      break;
    }
    if (f)
      break;
  }
  if (!f) {
    raw++;
    for (int a : hull)
      T.push_back(a | (1 << N));
    if (manifold(T)) {
      auto R = canon(T);
      if (!R.empty() && outputs.insert(R).second) {
        ++uniqueCnt;
        cout << N << " " << H;
        for (int t : R)
          if (!(t & (1 << N)))
            cout << " " << t;
        cout << "\n";
      }
    }
    T.resize(T.size() - hull.size());
    return;
  }
  EACH(x, total(N) ^ total(H) ^ f) {
    int t = x | f;
    bool ok = true;
    EACH(y, t) if (freq[t ^ y] >= 2) ok = false;
    if (!ok || find(T.begin(), T.end(), t) != T.end())
      continue;
    EACH(y, t) freq[t ^ y]++;
    T.push_back(t);
    fill(T);
    T.pop_back();
    EACH(y, t) freq[t ^ y]--;
  }
}
void match(int j, int used) {
  visits[j]++;
  if (j == H) {
    completeCount++;
    Mesh T;
    for (int k = 0; k < H; k++)
      for (int f : chosen[k])
        if (!(f & total(k)))
          T.push_back(f | (1 << k));
    fill(T);
    return;
  }
  U h = 0;
  for (int k = 0; k < j; k++)
    for (int f : chosen[k])
      if ((f & (1 << j)) && !(f & total(k)))
        h += weights[f | (1 << k)];
  auto &R = rows[j];
  int allowance = budget - used;
  for (int k = j + 1; k < H; k++)
    allowance -= low[k];
  auto range = make_pair(lower_bound(R.begin(), R.end(), Row{h, 0, INT_MIN}),
                         upper_bound(R.begin(), R.end(), Row{h, 0, allowance}));
  for (auto it = range.first; it != range.second; it++) {
    auto D = renameFaces(disk[bdeg[j]][it->ind], mp[j]);
    bool ok = true;
    for (int k = 0; k < j; k++)
      if (signature(D, 1 << k) != signature(chosen[k], 1 << j)) {
        ok = false;
        break;
      }
    if (!ok)
      continue;
    for (int f : D)
      if (!(total(H) & f))
        if (++freq[f] > 2)
          ok = false;
    if (ok) {
      chosen[j] = D;
      match(j + 1, used + it->cost);
    }
    for (int f : D)
      if (!(total(H) & f))
        --freq[f];
  }
}
int main(int argc, char **argv) {
  assert(argc >= 2);
  N = atoi(argv[1]);
  assert(4 <= N && N <= 10);
  prepare();
  mt19937_64 rng(18488);
  int j = 0;
  for (int i = 0; i < MAXX; i++) {
    weights[i] = rng();
    if (pc(i) == 2)
      pairindex[i] = j++;
  }
  for (H = 4; H <= N; H++) {
    if (argc > 2 && H != atoi(argv[2]))
      continue;
    int nh = 0;
    outputs.clear();
    for (auto S : spheres[H]) {
      int m[12] = {};
      int a = 0;
      bool ok = true;
      for (int i = 0; i < H; i++) {
        int best = 0, p = 0;
        EACH(x, total(H) ^ a) {
          int d = 0;
          for (int f : S)
            if (f & x)
              d |= f ^ x;
          int w = 100 * pc(d & a) + pc(d);
          if (pc(d) > N - 4)
            ok = false;
          if (w > best) {
            p = x;
            best = w;
          }
        }
        m[id(p)] = 1 << i;
        a |= p;
      }
      if (!ok)
        continue;
      hull = renameFaces(S, m);
      fill_n(visits, 12, 0);
      uniqueCnt = completeCount = raw = 0;
      for (int i = 0; i < H; i++)
        initRows(i);
      budget = 12 * ((N - H) * (N - H - 1) / 2 - N - H + 3);
      match(0, 0);
      cout.flush();
      cerr << "H=" << H << " #" << ++nh << " visits";
      for (int k = 1; k <= H; k++)
        cerr << " " << visits[k];
      cerr << " raw " << raw << " unique " << uniqueCnt << " time "
           << clock() / double(CLOCKS_PER_SEC) << endl;
    }
  }
  return 0;
}
