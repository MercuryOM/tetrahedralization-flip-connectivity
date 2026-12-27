"""Check the connectivity certificates, optionally rebuilding coverage and paths."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
HULLS = {9: {4: 52}, 10: {4: 73715, 5: 9855, 6: 1324, 7: 42, 8: 13, 9: 8, 10: 33}}


def records(n):
    if n == 9:
        data = (ROOT / "meshes9.txt").read_bytes()
    else:
        data = gzip.decompress((ROOT / "meshes10.txt.gz").read_bytes())
    return data.decode("ascii").splitlines()


def build(name, temp):
    exe = temp / (name + ".exe")
    sp.run(["g++", "-std=c++17", "-O3", "-o", str(exe), str(ROOT / (name + ".cpp"))],
           cwd=temp, check=True)
    return exe


def rebuild(temp, jobs):
    sp.run([sys.executable, str(ROOT / "spheres.py"), "10"], cwd=temp, check=True)
    spheres = (temp / "spheres.txt").read_text(encoding="ascii").splitlines()
    assert Counter(int(s.split()[0]) for s in spheres) == dict(
        zip(range(4, 11), [1, 1, 2, 5, 14, 50, 233]))
    exe = build("assemble", temp)

    def part(h):
        p = sp.run([exe, str(n), str(h)], cwd=temp, capture_output=True, check=True)
        lines = p.stdout.decode("ascii").splitlines()
        assert len(lines) == HULLS.get(n, {}).get(h, 0), (n, h, len(lines))
        print("generated", n, h, len(lines), flush=True)
        return lines

    for n in range(4, 11):
        with ThreadPoolExecutor(jobs) as pool:
            rows = [row for group in pool.map(part, range(4, n + 1)) for row in group]
        target = records(n) if n >= 9 else []
        assert sorted(rows) == sorted(target), (n, len(rows))
        print("reconstructed", n, len(rows), flush=True)


def load(n):
    rows = records(n)
    assert len(set(rows)) == len(rows)
    assert Counter(int(s.split()[1]) for s in rows) == HULLS[n]
    for line in rows:
        size, h, *tets = map(int, line.split())
        assert size == n and 4 <= h <= n and tets and len(set(tets)) == len(tets)
        assert all(0 < t < 1 << n and t.bit_count() == 4 for t in tets)
    raw = ("\n".join(rows) + "\n").encode("ascii")
    print(n, "records", len(rows), "normalized sha256", hashlib.sha256(raw).hexdigest(),
          flush=True)
    return raw, len(rows)


def check(exe, temp, n, raw, count, paths, supplied):
    ids = set()
    lines = paths.read_text(encoding="ascii").splitlines()
    for line in lines:
        assert re.fullmatch(r"[1-9][0-9]*( [1-9][0-9]*)+", line)
        i, *moves = map(int, line.split())
        assert 1 <= i <= count and 2 <= len(moves) <= (2 if n == 9 else 3)
        assert all(0 < w < 1 << n and w.bit_count() == 5 for w in moves)
        ids.add(i)
    if supplied:
        assert (len(ids), len(lines)) == {9: (2, 5), 10: (44, 343)}[n]
    print(n, "supplemented records", len(ids), "paths", len(lines), flush=True)
    p = sp.run([exe, str(n), str(int(n == 10)), str(paths), "1000000"],
               input=raw, cwd=temp, capture_output=True)
    print(p.stderr.decode("ascii"), end="", flush=True)
    if p.stdout:
        print(p.stdout[:500].decode("ascii", errors="replace"), flush=True)
    p.check_returncode()
    assert not p.stdout
    assert p.stderr.splitlines()[-1].startswith(
        f"cases {count} refuted {count} possible 0 capped 0 ".encode("ascii"))


def main():
    if not __debug__:
        raise RuntimeError("Python assertions are required. Disable optimization.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="also regenerate the candidate cover")
    parser.add_argument("--jobs", type=int, default=2, help="parallel hull sizes during reconstruction")
    parser.add_argument("--derive", action="store_true", help="also derive fresh path lists and check them")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    with tempfile.TemporaryDirectory() as d:
        temp = Path(d)
        if args.full:
            rebuild(temp, args.jobs)
        exe = build("refute", temp)
        derive = build("derive", temp) if args.derive else None
        for n in [9, 10]:
            raw, count = load(n)
            check(exe, temp, n, raw, count, ROOT / f"paths{n}.txt", True)
            if derive:
                fresh = temp / f"fresh{n}.txt"
                with fresh.open("wb") as out:
                    sp.run([derive, str(n)], input=raw, stdout=out, cwd=temp, check=True)
                print("Checking regenerated paths", flush=True)
                check(exe, temp, n, raw, count, fresh, False)
    print("PASS", "full enumeration" if args.full else "supplied lists",
          "connectivity", "and regenerated paths" if args.derive else "")


if __name__ == "__main__":
    main()
