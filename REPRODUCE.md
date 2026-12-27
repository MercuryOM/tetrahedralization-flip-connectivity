# Reproduction and expected results

Use an unpacked copy with Python 3.10+ and GNU g++ on the executable search path. The bounded checker needs C++17 and GNU headers including `bits/stdc++.h`. Use a writable temporary directory and keep assertions enabled. No network, Python packages, SAT solver or external data are needed. A failed assertion, error exit, missing final line or interrupted calculation leaves the corresponding check unfinished.

## 1. Prescribed edges

Run `python -B prism/verify.py`. [The integer checker](prism/verify.py) constructs its inputs in memory. It enumerates states independently of reachability, visits the flip graph for all eight edge subsets, and checks each of the three bridges step by step. See [the construction and coverage proof](prism/proof.md).

| Inner labels | Total states | Sizes of components requiring all three edges |
|---:|---:|---|
| 1 | 26 | 1 |
| 2 | 176 | 1, 1 |
| 3 | 1675 | 1, 3, 3 |
| 4 | 19599 | 3, 3, 14, 14 |

Every proper subset gives one component in each run. The first two rows use the axial reference. Rows three and four use integer-scaled perturbations with $s_i=i/(k+1)$ and $\delta=1/10000$. At 8 and 16 inner labels only sign, plane and standard-state checks run. These are finite checks. The argument for arbitrary $k$ uses a sufficiently small perturbation for each fixed input. Expect `PASS prism`.

## 2. Local reduction

Run `python -B eleven/verify.py`. The [driver](eleven/verify.py) builds [the RUP checker](eleven/count_rup.cpp) in a temporary directory. It reconstructs clauses, checks each proposed route in physical labels and streams the clauses to the checker. Each row in [the proof table](eleven/proof.md) must end with `EMPTY`. The final line is `PASS eight refutations`.

* File prefixes `univ` and `loose` mean all endpoint types and two interior endpoints respectively. A tag such as `1_-1` means lower band positive, upper band negative. Each case pairs a route list such as [univ1_-1routes.json](eleven/univ1_-1routes.json) with additions such as [univEv1_-1.rup](eleven/univEv1_-1.rup).
* A JSON entry is a triple of initially required cells, ordered five-label supports, and signed determinant IDs. IDs 1–330 index increasing quadruples of 0 through 10 lexicographically. Positive means positive determinant. Cell variables 331–540 index quadruples of 0 through 9 in the same order. In a recorded upper cone the placeholder 0 represents 10. Each RUP line contains signed literals terminated by 0. The last line consists of 0 alone.
* The uniform check has 72 supplemental routes and 5,094 proof additions. The two-interior check has 23 routes and 1,914 additions. Signed direct-step cases are generated separately. The checker enumerates 48 per uniform case and 72 per two-interior case, counting sign patterns rather than distinct realizable flips.

## 3. Through ten points

Run `python -B ten/verify.py --full --jobs 3 --derive`. Reduce the job count if needed. Expect `PASS full enumeration connectivity and regenerated paths`. The arithmetic and inputs are described in the [bounded guide](ten/REPRODUCE.md). See [counts and normalized record hashes](ten/RESULTS.md). The 52 and 84,990 records are abstract candidates at nine and ten points. The full run rebuilds all 28 size and hull-size groups, checks the supplied paths, then checks alternative proposals for the records needing supplements at each size. Without `--full` the run assumes the supplied cover. Without `--derive` it still checks the supplied refutations.

## 4. Integrity and scope

From the root run `sha256sum -c SHA256SUMS.txt` with GNU coreutils or use PowerShell.

~~~powershell
Get-Content -LiteralPath SHA256SUMS.txt | ForEach-Object {
    $digest, $name = $_ -split '  ', 2
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $name).Hash -ne $digest) {
        throw "Checksum mismatch for $name"
    }
}
~~~

The [manifest](SHA256SUMS.txt) covers every other distributed file by byte content. Line-ending conversion changes hashes. The [octahedron proof](octahedra.md) and the geometric arguments in all manuscripts require mathematical review beyond the computations. See [sources and status](SOURCES.md).
