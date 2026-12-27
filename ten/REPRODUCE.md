# Reproducing the connectivity calculation

Read the [proof](proof.md) for the reductions and the [run summary](RESULTS.md) for the measured counts. Run the commands below from the `ten` directory of an unpacked copy. All files in the directory are part of one version. Keep the numbered records in their supplied order.

## Commands

Python 3.10+ with its standard library and GNU g++ on the executable search path suffice. The compiler needs C++17 and `bits/stdc++.h`. Leave Python and C++ assertions enabled. Use a writable temporary directory with enough space to build and run the executables. The driver removes its temporary files on normal exit.

| Command | What is checked |
|---|---|
| `python verify.py` | Both supplied record lists and the sign refutations. Assumes coverage. |
| `python verify.py --full` | Also rebuilds the entire record cover from the tetrahedral boundary, including all empty cases. |
| `python verify.py --derive` | Also builds fresh path lists from the supplied records and runs the sign checker again on those lists. Assumes coverage. |
| `python verify.py --full --derive` | Combines the two optional steps. |

During reconstruction, `--jobs N` runs at most N hull sizes concurrently. The default is two. Use one on a memory-constrained machine. A nonzero exit, failed assertion, incomplete run, possible sign assignment or exhausted search budget does not certify the result. Only rely on the final PASS line for the scope requested. In particular, `PASS supplied lists` leaves coverage unchecked.

## Data

* [meshes9.txt](meshes9.txt) and [meshes10.txt.gz](meshes10.txt.gz) contain one record per line after decompression. Each line starts with the number of points and the number of hull vertices. Each remaining integer encodes a tetrahedron. A subset of labels is stored as the sum of $2^i$ over its members, starting at label zero. For example, 15 represents labels 0, 1, 2 and 3. Recover hull labels from triangles incident to exactly one cell. Canonical relabeling can change their order.
* [paths9.txt](paths9.txt) and [paths10.txt](paths10.txt) contain additional proposals. Each line starts with a **one-based** record number followed by one five-label support mask per move. For example, `30 372 309` refers to record 30 at nine points. Its supports are {2, 4, 5, 6, 8} and {0, 2, 4, 5, 8}. The checker deduces the old side from the current cells at each step. The masks alone do not guarantee that a path is legal for a specific configuration.
* Single moves are tested on the fly. Multiple suggestions for the same record are alternatives. At ten points the endpoint may decrease the number of tetrahedra relative to the starting record even if the test still fails. The lengths of the proposals give no bound here on the total path to a regular triangulation.

## From the proof to the code

1. In [spheres.py](spheres.py), `generate` performs face subdivisions and closes under diagonal flips. The output key of `canon` is a full relabeled face list. The driver checks the sphere counts in §4.1.
2. In [assemble.cpp](assemble.cpp), `prepare` and `forest` generate labeled disks. Then `initRows`, `cost` and `match` join them using the Euler bound from §4.2. Hashes select buckets. The exact pair masks returned by `signature` must agree. Finally `fill`, `manifold` and `canon` implement §4.3. The driver compares sorted lists with multiplicity, then uses the original file order for path references.
3. In [refute.cpp](refute.cpp), `seed` propagates face orientations. Its parity convention places the opposite label first. Moving it to the end changes both signs in a face comparison by the same factor. In `step`, the alternating cofactor sign uses the number of smaller labels in the support. It records the **negations** of newly required signs. The entire path shares one assignment. In `ends`, mode 0 means nine points and mode 1 enables descent at ten. The test `easy` works on adjacency masks since degree-three erasure adds no new edge.
4. The same file implements the three-product rows in `prepare` and `Engine::gp`. Branching and rollback are in `Engine::prove`. Status 0 means refuted, 1 means possible and 2 means capped. The [driver](verify.py) sets a limit of one million nodes per record and requires complete refutation. A possible assignment need not be realizable.
5. The optional [derive.cpp](derive.cpp) first reruns the checker with single moves only. For each surviving record it enumerates sign-consistent proposals up to depth two at nine points and three at ten, stopping a branch at its first successful endpoint. It never reads the supplied path files. The driver verifies the resulting larger files with the same checker, then discards them. This reproduces sufficient paths without reproducing the selection of the compact lists. Shared code limits the independence of this test.

## File integrity

The [manifest](../SHA256SUMS.txt) covers the original bytes of every other distributed file. Run the following integrity checks from the **repository root**. On systems with GNU coreutils use `sha256sum -c SHA256SUMS.txt`. On Windows the following PowerShell command checks the same files.

```powershell
Get-Content -LiteralPath SHA256SUMS.txt | ForEach-Object {
    $digest, $name = $_ -split '  ', 2
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $name).Hash -ne $digest) {
        throw "Checksum mismatch for $name"
    }
}
```

Automatic line-ending conversion can change a file hash. The normalized record digests in the run summary use ASCII, one LF per decompressed record, including the last.
