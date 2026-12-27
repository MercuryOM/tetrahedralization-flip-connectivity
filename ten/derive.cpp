// Optional path generator. Uses the same sign engine as the checker.
// It never opens either supplied path file. Only the final recheck is evidence.
#define PATH_GENERATOR
#include "refute.cpp"

void extend(int index, const Mesh &start, const Mesh &current, int H,
            const int *ori, vector<int> &path, int depth) {
  for (int w : five) {
    int signs[M];
    copy(ori, ori + M, signs);
    Mesh next = current;
    Clause unused;
    if (!step(next, w, signs, unused))
      continue;
    path.push_back(w);
    if (ends(next, start, H, n == 10)) {
      if (path.size() >= 2) {
        cout << index;
        for (int mask : path)
          cout << " " << mask;
        cout << "\n";
      }
    } else if (depth > 1) {
      extend(index, start, next, H, signs, path, depth - 1);
    }
    path.pop_back();
  }
}

int main(int argc, char **argv) {
  assert(argc == 2);
  n = atoi(argv[1]);
  assert(n == 9 || n == 10);
  V = (1 << n) - 1;
  prepare();
  string line;
  int index = 0, selected = 0;
  while (getline(cin, line)) {
    ++index;
    istringstream in(line);
    int z, h, t, nodes = 0;
    in >> z >> h;
    assert(in && z == n);
    Mesh start;
    while (in >> t) {
      assert(t > 0 && t <= V && pc(t) == 4);
      start.push_back(t);
    }
    assert(!start.empty());
    int status = check(start, h, {}, nodes, n == 10, 1000000);
    if (status == 0)
      continue;
    assert(status == 1);
    ++selected;
    Engine e;
    int H;
    bool consistent = seed(start, e, H);
    assert(consistent && pc(H) == h);
    vector<int> path;
    extend(index, start, start, H, e.value, path, n == 9 ? 2 : 3);
  }
  cerr << n << " records requiring supplements " << selected << endl;
  assert(index == (n == 9 ? 52 : 84990));
  assert(selected == (n == 9 ? 2 : 44));
  return 0;
}
