#ifdef NDEBUG
#error Assertions must remain enabled
#endif
#include <bits/stdc++.h>
#include <cassert>
using namespace std;
// Labels are bits. The variable with index m is the sign of the determinant
// of the four homogeneous columns in m in increasing label order.
#define EACH(i, m)                                                             \
  for (int tmp##i = (m), i; tmp##i && ((i = tmp##i & -tmp##i), 1); tmp##i ^= i)
constexpr int M = 1024;
int pc(int x) { return __builtin_popcount(x); }
using Mesh = vector<int>;
using Clause = vector<int>;
using GP = array<int, 6>;
int n, V;
vector<GP> rows;
vector<int> rowAt[M];
vector<int> four, five;
int det(int a, int b, int c, int d) {
  int k = (a > b) + (a > c) + (a > d) + (b > c) + (b > d) + (c > d);
  return (a | b | c | d) * (k % 2 ? -1 : 1);
}
void prepare() {
  for (int t = 1; t <= V; t++) {
    if (pc(t) == 4)
      four.push_back(t);
    if (pc(t) == 5)
      five.push_back(t);
    if (pc(t) != 2)
      continue;
    int i = t & -t, j = t ^ i;
    for (int w = 1; w <= V; w++)
      if (!(w & t) && pc(w) == 4) {
        int a = w & -w, b = (w ^ a) & -(w ^ a), c = (w ^ a ^ b) & -(w ^ a ^ b),
            d = w ^ a ^ b ^ c;
        GP r{det(i, j, a, b), det(i, j, c, d), -det(i, j, a, c),
             det(i, j, b, d), det(i, j, a, d), det(i, j, b, c)};
        for (int x : r)
          rowAt[abs(x)].push_back(rows.size());
        rows.push_back(r);
      }
  }
}
struct Engine {
  int value[M] = {};
  vector<int> trail;
  vector<Clause> rules;
  int sign(int x) { return x < 0 ? -value[-x] : value[x]; }
  bool fix(int x) {
    if (sign(x))
      return sign(x) > 0;
    value[abs(x)] = (x < 0 ? -1 : 1);
    trail.push_back(abs(x));
    return true;
  }
  // Two complete opposite products already satisfy the GP relation.
  // At most one unknown sign left: a common sign of the two complete
  // products forces the third product to be opposite. Otherwise do nothing.
  bool gp(const GP &r) {
    int known = 0, lone = 0;
    for (int j = 0; j < 6; j += 2) {
      int a = sign(r[j]), b = sign(r[j + 1]);
      if (a * b) {
        if (known == -a * b)
          return true;
        known = a * b;
      } else {
        if (lone || (!a && !b))
          return true;
        lone = a ? r[j + 1] * a : r[j] * b;
      }
    }
    return lone && fix(-known * lone);
  }
  // 0 = refutation, 1 = possible sign assignment, 2 = budget exhausted
  int nodes = 0, cap = 5000;
  int prove(int cur = 0) {
    if (++nodes > cap)
      return 2;
    int choice = 0;
    while (true) {
      while (cur < (int)trail.size()) {
        int x = trail[cur++];
        for (int j : rowAt[x])
          if (!gp(rows[j]))
            return 0;
      }
      int best = 100;
      choice = 0;
      for (const auto &c : rules) {
        int count = 0, last = 0;
        for (int x : c) {
          if (sign(x) > 0) {
            count = -1;
            break;
          }
          if (!sign(x)) {
            last = x;
            count++;
          }
        }
        if (count == 0)
          return 0;
        if (count == 1) {
          if (!fix(last))
            return 0;
        } else if (count > 1 && count < best) {
          best = count;
          choice = last;
        }
      }
      if (cur == (int)trail.size())
        break;
    }
    if (!choice) {
      for (int x : four)
        if (!value[x]) {
          choice = x;
          break;
        }
      if (!choice)
        return 1;
    }
    for (int x : {choice, -choice}) {
      bool ok = fix(x);
      assert(ok);
      int result = prove(cur);
      while ((int)trail.size() > cur) {
        value[trail.back()] = 0;
        trail.pop_back();
      }
      if (result)
        return result;
    }
    return 0;
  }
};
// A disk is easy if its peeled interior graph is a forest, or Khoury's small
// tetrahedral-hull test applies.
bool easy(const Mesh &T, int H) {
  EACH(q, H) {
    int g[M] = {}, B = 0, A = 0;
    for (int t : T)
      if (q & t) {
        int d = t ^ q;
        A |= d;
        EACH(x, d) {
          g[x] |= d ^ x;
          g[d ^ x]++;
        }
      }
    EACH(x, A) EACH(y, A ^ x) if (g[x | y] == 1) B |= x | y;
    int I = A ^ B;
    if (pc(I) < 3 || (pc(H) == 4 && pc(I) <= 3))
      return true;
    bool changed = true;
    while (changed) {
      changed = false;
      EACH(x, I) if (pc(g[x] & A) == 3) {
        I ^= x;
        A ^= x;
        changed = true;
      }
    }
    changed = true;
    while (changed) {
      changed = false;
      EACH(x, I) if (pc(g[x] & I) < 2) {
        I ^= x;
        changed = true;
      }
    }
    if (!I)
      return true;
  }
  return false;
}
int parity(int f, int x) { return pc(f & (x - 1)) % 2 ? -1 : 1; }
bool seed(const Mesh &T, Engine &E, int &H) {
  int opp[M] = {};
  for (int t : T)
    EACH(x, t) opp[t ^ x] |= x;
  E.fix(T[0]);
  H = 0;
  for (int rep = 0; rep < (int)T.size(); rep++) {
    bool change = false;
    for (int t : T)
      if (E.value[t]) {
        EACH(x, t) {
          int f = t ^ x, ys = opp[f] ^ x;
          assert(pc(ys) <= 1);
          int k = E.value[t] * parity(f, x);
          if (!ys) {
            ys = V ^ t;
            H |= f;
          } else
            k = -k;
          EACH(y, ys) {
            if (!E.value[f | y])
              change = true;
            if (!E.fix((f | y) * k * parity(f, y)))
              return false;
          }
        }
      }
    if (!change)
      break;
  }
  for (int t : T)
    assert(E.value[t]);
  return true;
}
// For a proposed support of a move, check the entire old side. If the move
// is legal, its Radon signs are precisely old vs new, up to simultaneous sign.
// The orientation of one old cell fixes the simultaneous sign.
bool step(Mesh &T, int w, int *ori, Clause &c) {
  int old = 0;
  for (int t : T)
    if ((t & w) == t)
      old |= w ^ t;
  if (pc(old) < 2 || pc(old) > 3)
    return false;
  int x0 = old & -old;
  int k = ori[w ^ x0] * parity(w, x0);
  assert(k);
  EACH(x, w) {
    int t = w ^ x, need = k * parity(w, x) * ((old & x) ? 1 : -1);
    if (ori[t] && ori[t] != need)
      return false;
    if (!ori[t]) {
      ori[t] = need;
      c.push_back(-t * need);
    }
  }
  EACH(x, old) T.erase(find(T.begin(), T.end(), w ^ x));
  EACH(x, w ^ old) T.push_back(w ^ x);
  return true;
}
bool ends(const Mesh &U, const Mesh &T, int H, int mode) {
  return (mode == 1 && U.size() < T.size()) ||
         easy(U, H);
}
using Paths = vector<vector<int>>;
int check(Mesh T, int h, const Paths &P, int &nodes, int mode, int limit) {
  Engine E;
  int H;
  if (!seed(T, E, H))
    return 0;
  assert(pc(H) == h && !easy(T, H));
  for (int w : five) {
    int count = 0;
    EACH(x, w) if (E.value[w ^ x]) count++;
    if (count < 2)
      continue;
    int ori[M];
    copy(E.value, E.value + M, ori);
    Clause c;
    Mesh U = T;
    if (step(U, w, ori, c) && ends(U, T, H, mode))
      E.rules.push_back(c);
  }
  // Additional suggested paths are completely rechecked.
  for (auto &path : P) {
    int ori[M];
    copy(E.value, E.value + M, ori);
    Mesh U = T;
    Clause c;
    bool possible = true;
    for (int w : path) {
      assert(w > 0 && w <= V && pc(w) == 5);
      if (!step(U, w, ori, c)) {
        possible = false;
        break;
      }
    }
    if (possible) {
      assert(ends(U, T, H, mode));
      E.rules.push_back(c);
    }
  }
  E.cap = limit;
  int result = E.prove();
  nodes = E.nodes;
  return result;
}
#ifndef PATH_GENERATOR
int main(int argc, char **argv) {
  if (argc < 3)
    return 2;
  n = atoi(argv[1]);
  assert(n == 9 || n == 10);
  V = (1 << n) - 1;
  prepare();
  int mode = atoi(argv[2]);
  assert(mode == (n == 10));
  int limit = argc > 4 ? atoi(argv[4]) : 5000;
  map<int, Paths> additions;
  if (argc > 3) {
    ifstream in(argv[3]);
    assert(in.good());
    string l;
    while (getline(in, l)) {
      istringstream a(l);
      int i, w;
      a >> i;
      vector<int> p;
      while (a >> w)
        p.push_back(w);
      additions[i].push_back(p);
    }
  }
  long long total = 0;
  int maxn = 0, c[3] = {}, idx = 0;
  string l;
  while (getline(cin, l)) {
    istringstream a(l);
    int z, h, t;
    a >> z >> h;
    assert(z == n);
    Mesh T;
    while (a >> t) {
      assert(t > 0 && t <= V && pc(t) == 4);
      T.push_back(t);
    }
    int nodes = 0;
    idx++;
    int status = check(T, h, additions[idx], nodes, mode, limit);
    total += nodes;
    maxn = max(maxn, nodes);
    c[status]++;
    if (status)
      cout << idx << " " << status << " " << nodes << " " << l << "\n";
    if (idx % 10000 == 0)
      cerr << idx << " " << c[1] << " " << c[2] << " time "
           << clock() / double(CLOCKS_PER_SEC) << endl;
  }
  cerr << "cases " << idx << " refuted " << c[0] << " possible " << c[1]
       << " capped " << c[2] << " nodes " << total << " max " << maxn
       << " time " << clock() / double(CLOCKS_PER_SEC) << endl;
  return c[1] || c[2] ? 1 : 0;
}
#endif
