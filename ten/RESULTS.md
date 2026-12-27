# Local reproduction results

This table records earlier offline runs of the bounded project on a clean copy of the same programs and inputs. The [combined replay guide](../REPRODUCE.md) gives the current command. The environment was Windows with CPython 3.13.7 and MSYS2 UCRT64 g++ 16.2.0, using C++17, optimization level 3 and assertions enabled. No external data or Python packages were used. See the [reproduction guide](REPRODUCE.md) for command scope.

## Coverage and supplied paths

~~~text
python verify.py --full --jobs 3
~~~

The two-sphere totals for sizes four through ten were 1, 1, 2, 5, 14, 50 and 233. All 28 pairs of point count and hull size were checked. Every regenerated list agreed with the corresponding expected list after sorting, including multiplicities.

| points | hull 4 | 5 | 6 | 7 | 8 | 9 | 10 | all |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 0 | — | — | — | — | — | — | 0 |
| 5 | 0 | 0 | — | — | — | — | — | 0 |
| 6 | 0 | 0 | 0 | — | — | — | — | 0 |
| 7 | 0 | 0 | 0 | 0 | — | — | — | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| 9 | 52 | 0 | 0 | 0 | 0 | 0 | — | 52 |
| 10 | 73,715 | 9,855 | 1,324 | 42 | 13 | 8 | 33 | 84,990 |

Normalized record hashes follow in file order.

~~~text
9 records 52 normalized sha256 33497dad83f85af134e0ed9f878b3c5864da174049cd67f8734e01aa11d3823d
10 records 84990 normalized sha256 b5ad87c90caceaf11ef00a67399eb65db3640a36bf261226940b31d6aa129b83
~~~

| points | refuted | possible | capped | search nodes | largest search |
|---|---:|---:|---:|---:|---:|
| 9 | 52 | 0 | 0 | 612 | 215 |
| 10 | 84,990 | 0 | 0 | 447,838 | 15,719 |

Final output was `PASS full enumeration connectivity`.

## Regenerated paths

~~~text
python verify.py --derive
~~~

The supplied refutations repeated with the same counts. Removing the supplements left two records at nine points and 44 at ten. Fresh proposals for these records were then checked from the beginning.

| points | supplied proposals | fresh proposals | refuted with fresh paths | possible | capped | search nodes | largest search |
|---|---:|---:|---:|---:|---:|---:|---:|
| 9 | 5 | 468 | 52 | 0 | 0 | 426 | 71 |
| 10 | 343 | 257,588 | 84,990 | 0 | 0 | 434,962 | 7,695 |

Final output was `PASS supplied lists connectivity and regenerated paths`.

The second run reuses the candidate lists and sign engine. These figures document the finite computation. The [mathematical argument](proof.md) still requires scrutiny of the covering, sign implications and geometric reductions.
