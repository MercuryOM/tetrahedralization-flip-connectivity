# Geometric flips: structural restrictions and a ten-site refinement

**MercuryOM · Research candidate · Not peer reviewed**

Proposed restrictions on minimal counterexamples and a single-star reduction through ten sites. General connectivity is open here. Run python -B replay.py to check the supplied finite data only.

[Proof notes and supporting materials](links/) in Chinese. References to earlier internal experiments may point outside this snapshot. No priority claim. AI systems contributed substantially to discovery, proofs, code, drafting and checks. Original work © MercuryOM. All rights reserved.

---

## Earlier work

# Geometric flips of full tetrahedralizations

MercuryOM · Research drafts with reproducible finite checks

Fix $n\ge4$ points in Euclidean three-space with no four coplanar. A state is a face-to-face tetrahedralization of their convex hull using exactly those vertices. A move replaces one complete side of a convex five-point circuit by the other ($2\leftrightarrow3$). Every intermediate state keeps every point at its original coordinates.

**These drafts do not settle [TOPP 28](https://topp.openproblem.net/p28) for arbitrary point sets. They also leave universal eleven-point connectivity unresolved.**

## Results and dependencies

| Result | Scope | Argument |
|---|---|---|
| [Connectivity through ten points](ten/proof.md) | Every such configuration with $4\le n\le10$ has a connected graph. | Radial links, placing induction, exhaustive candidate cover and sign refutations. |
| [Octahedral overlap condition](octahedra.md) | For any $n$, if distinct six-point subsets with octahedral hull share at most four labels, the graph is connected. Terminal states correspond to matchings. Diameter is at most $2\binom n2+4m$, where $m$ counts missing edges at any state admitting no edge addition. | Geometric and combinatorial proof, independent of the bounded enumeration. No emptiness assumption on octahedra. |
| [Three prescribed edges](prism/proof.md) | For every $k\ge1$ an example on $6+k$ points has exactly $k$ components when three specified vertex-disjoint edges are required. Requiring any proper subset gives a connected graph, including the unrestricted one. Between two states containing all three, any chosen one can be released at most once and restored, preserving the others. | [Endpoint transfer and replay](pairs.md), integer base cases and induction. Independent of both large computations. |
| [Local reduction at eleven points](eleven/proof.md) | If swapping a pair preserves orientation in every cell containing exactly one endpoint, at most ten flips give an interior endpoint with four neighbors or a hull endpoint whose entire star of cells contains the other. For two interior endpoints the bound is nine. | [Endpoint geometry](pairs.md) and eight short-path refutations. Later hull-star cleanup is extra. Only the resulting connection to a full regular triangulation uses the ten-point theorem. |

The eleven-point hypothesis is tested on a **state**. A pair on the same side of every plane through three other labels passes in every state, giving connectivity for that class of eleven-point sets. The proof supplies no such pair in general.

## Offline checks

With Python 3.10+ and GNU g++ supporting C++17, run from the repository root with assertions enabled.

~~~sh
python -B prism/verify.py
python -B eleven/verify.py
python -B ten/verify.py --full --jobs 3 --derive
~~~

See [reproduction and counts](REPRODUCE.md), [source and review notes](SOURCES.md) and the [SHA-256 manifest](SHA256SUMS.txt). The bounded calculation can take several minutes per hull size. The octahedron theorem requires reading the proof.

AI assistants contributed to the arguments, programs, certificates, internal checks and editing. These materials have not undergone external peer review or formal verification. No priority claim is made.