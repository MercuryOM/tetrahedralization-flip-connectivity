"""Generate all triangulated 2-spheres from the tetrahedral boundary by legal edge flips.
Canonical form: root at an ordered face, label the rest by deterministic traversal.
In a fixed order one may also check closure by counting against planar triangulations.
"""

from itertools import combinations as C, permutations as P
from collections import defaultdict, Counter


def face(*v):
    return tuple(sorted(v))


def flags(S):
    d = defaultdict(list)
    for a, b, c in S:
        d[a, b].append(c)
        d[b, c].append(a)
        d[a, c].append(b)
    return d


def canon(S):
    # Restrict possible roots according to degree, invariant under relabeling.
    d = flags(S)
    g = Counter(v for f in S for v in f)
    r = max(tuple(sorted(map(g.get, t))) for t in S)

    def root(F):
        L = list(F)
        p = {x: i for i, x in enumerate(L)}
        queue = [(0, 1), (0, 2), (1, 2)]
        seen = set(queue)
        for i, j in queue:
            for w in d[face(L[i], L[j])]:
                if w not in p:
                    p[w] = len(L)
                    L.append(w)
                k = p[w]
                for a in [face(i, k), face(j, k)]:
                    if a not in seen:
                        seen.add(a)
                        queue.append(a)
        return tuple(sorted(face(*(p[v] for v in t)) for t in S))

    return min(root(F) for t in S for F in P(t) if tuple(map(g.get, F)) == r)


def generate(n):
    S = {tuple(C(range(4), 3))}
    out = {4: S}
    for m in range(5, n + 1):
        # stellar subdivision of each face of the preceding spheres, followed by closure under flips
        A = set()
        for T in S:
            for f in T:
                A.add(canon((set(T) - {f}) | {face(*e, m - 1) for e in C(f, 2)}))
        stack = list(A)
        while stack:
            T = stack.pop()
            d = flags(T)
            for e, (u, v) in d.items():
                if face(u, v) in d:
                    continue
                U = canon(
                    (set(T) - {face(*e, u), face(*e, v)}) | {face(u, v, a) for a in e}
                )
                if U not in A:
                    A.add(U)
                    stack.append(U)
        S = A
        out[m] = S
    return out


if __name__ == "__main__":
    import sys

    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    out = generate(n)
    with open("spheres.txt", "w") as f:
        for m, S in out.items():
            print(m, len(S), flush=True)
            for T in sorted(S):
                print(m, *(sum(1 << i for i in t) for t in T), file=f)
