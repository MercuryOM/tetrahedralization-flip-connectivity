# Connectivity of full geometric tetrahedralizations through ten points

MercuryOM · Computer-assisted proof draft

## 1. Statement and method

Let $P\subset\mathbb R^3$ be a set of $n\ge4$ points with no four coplanar. A full triangulation is a face-to-face geometric triangulation of $\operatorname{conv}P$ with vertex set exactly $P$. Vertices stay fixed throughout. Write $\mathcal F(P)$ for the graph whose only edges are geometric $2\leftrightarrow3$ flips.

**Theorem.** For every such configuration with $4\le n\le10$, the graph $\mathcal F(P)$ is connected.

This is a bounded case of [TOPP 28](https://topp.openproblem.net/p28). The argument gives no decision for arbitrary $n$. In particular, eleven is only a lower limit on the size of a possible counterexample in this model.

The starting point is [Khoury, version 2](https://arxiv.org/abs/2609.14797v2), especially Lemmas 2, 3, 5, 8 and Theorems 6, 7, 14. The radial projection and placing induction below follow that approach. We include their geometric details to specify what must be true of each object in the enumeration.

The strategy is to connect every triangulation to a full regular one. Sections 2 and 3 give a sufficient test $E$ for reducing the problem by one vertex. Section 4 lists a cover of possible failures of $E$ by matching disks at the hull vertices. Section 5 uses determinant signs to rule out any realization in which all proposed ways forward fail. At ten points a way forward may simply reduce the number of tetrahedra. Section 6 explains why this weaker conclusion suffices.

## 2. Geometric reductions

### 2.1 Circuits and regularity

For five labels $W$ in increasing order, put $[a b c d]=\det((1,p_a),(1,p_b),(1,p_c),(1,p_d))$, with columns in the displayed order. The signs of the alternating four-column minors $(-1)^i[W\setminus\{w_i\}]$, $0\le i<5$, give the two sides of the unique affine dependence. All coefficients are nonzero. If the two sign classes are $A,B$ of sizes 2 and 3, the segment joining the two points meets the relative interior of the triangle on the other three. The convex bipyramid has two decompositions, respectively omitting each member of $A$ and each member of $B$ from $W$. They give the same boundary, by coning the separating triangle to the apices, or by taking the three sectors around their joining edge. If one complete side occurs in a triangulation it fills this convex region. Replacing it is legal independently of the exterior. Each side uses all five vertices. No singleton sign class is used. With a single label on one side, the replacement would insert or remove a vertex.

Call the unique tetrahedralization on four points regular. For $n\ge5$, a full lower regular triangulation is induced by projecting strictly simplicial lower facets of a lifting to one extra coordinate, using all labels. Generic heights near the squared norms give such a triangulation, by the strict supporting tangents of the paraboloid. To keep all points active, require the height at each point to be strictly less than every convex combination of heights on other points representing it. These inequalities define an open convex set, as it suffices to check the finitely many extreme combinations. Any two full regular triangulations have generic inducing heights inside it. A generic segment between the two lifting cones in this open set crosses the circuit hyperplanes one at a time. At an effective crossing a single lower cell has five vertices. Six labels on one plane would force two different circuit equalities. Within a five-label cell the change is between the two circuit decompositions, by the signs of the alternating minors. A singleton event contradicts strict activity. The resulting path stays in the full regular graph. For a related regularity argument see [Pournin and Liebling](https://doi.org/10.1016/j.comgeo.2006.07.001).

For $n\ge5$ and a hull vertex $q$, placing form means that the cells avoiding $q$ fill $K=\operatorname{conv}(P\setminus\{q\})$ and the other cells cone $q$ to the facets of $K$ visible from $q$. From placing form a path on the smaller set may be replayed inside $K$. Its triangular hull faces are fixed and the exterior cones stay present. Once the smaller triangulation is regular, its extension is regular. Give $q$ a sufficiently large height above every lower cell plane. In a plane through the lifted $q$ and a visible facet, the barycentric coefficient of $q$ at any other old point is negative, so that plane eventually lies strictly below its lift. The resulting regular cells fill the hull. This is an induction on subproblems, with no removal of a vertex in any spatial path.

### 2.2 Shrinking a hull star

Assume $n\ge5$. Translate $q$ to the origin. Choose a linear functional $\ell$ positive on all other labels and project $p$ to $z_p=p/\ell(p)$ in the section $\ell=1$. Put $\eta_p=1/\ell(p)$. The rays from $q$ through its incident tetrahedra cut out a triangulated convex polygon $D$ in this section. The triangles of $D$ are the projections of the faces opposite $q$ in those tetrahedra. This is the geometric link disk of $q$. Taking a sufficiently small section of the original hull proves coverage, since the finitely many simplices avoiding $q$ have positive distance from it. Boundary labels are precisely the hull-edge neighbors. No three section points are collinear. Other global hull vertices can occur as interior vertices of this disk.

On a radial triangle $\sigma$ the far boundary of the $q$-star along $rz$ has radius $1/g(z)$, where $g$ interpolates $\eta$ affinely on $\sigma$. Indeed if $z=\sum_i\theta_i z_i$ then the barycentric coefficients at radius $1/g$ are $\theta_i\eta_i/g$. A label $p\ne q$ absent from the disk has $\eta_p<g(z_p)$. Its projection lies in a triangle interior by general position. A larger height would put $p$ strictly inside the corresponding spatial tetrahedron, contrary to fullness. Equality would put it in the plane of the opposite face.

An upward diagonal exchange, or the upward deletion of an interior degree-three vertex of the disk, shrinks the spatial star by exactly one new tetrahedron avoiding $q$. To see this, let $(c_i)$ be the planar affine dependence on the four affected labels. Since $p_i=z_i/\eta_i$, the spatial dependence has coefficients $c_i\eta_i$ and $c_q=-\sum c_i\eta_i$. The last coefficient is nonzero by general position. For an exchange choose $c$ positive on the new diagonal. Raising the interpolant gives $c_q<0$. The old two cones are precisely the two-cell side. For a deletion the inner point $x$ lies below the affine plane of $A,B,C$. Choose coefficients positive on $A,B,C$ and negative at $x$. Then $q,x$ are the two-point sign class and the three old cones give the three-cell side. The deleted section label remains a spatial vertex in $xABC$. All cells previously avoiding $q$ survive either move.

If $g$ is concave, the affine plane over each triangle supports $g$ from above. Extend that plane to a homogeneous linear form $L$ on space. The unused-label inequality and the support inequality give $L(p)\ge1$ for all $p\ne q$. Equality holds on just the three triangle labels by general position. These are visible facets of $K$. On each ray the displayed radius is therefore the first point of $K$. The cones fill the closure of the region outside $K$. All other cells lie in $K$ and fill it, proving placing form.

Here a strict concave lifting means vertex heights whose piecewise affine interpolant is concave with a strict bend at every interior edge. If $D$ admits such a lifting $w$, follow the upper hull along $(1-t)w+t\eta$ on its initial labels. Choose $w$ generically inside the open cone defining $D$. No two distinct planar circuit equalities then occur at once, because their rows are nonproportional and neither vanishes at $\eta$. At a change, the sign on that support moves toward the target sign, so the new interpolant **of the fixed target** is larger over the affected interior. The change is a diagonal exchange, a degree-three deletion, or an insertion. An insertion would place a currently absent section label strictly above the current target triangle, inside its spatial cone, contradicting fullness. Thus the two spatial moves above implement the entire sweep. The endpoint is concave. This argument follows Khoury's radial-link theorem.

## 3. A purely combinatorial test

At a hull vertex $q$ take the link disk $D$ and its original boundary cycle. Use either of the following tests.

1. Repeatedly erase an **interior** vertex of degree three in the disk, replacing its three triangles by the neighbor triangle. Test whether the graph induced by the remaining interior vertices is a forest. One can erase a vertex of degree zero or one *in that induced graph* repeatedly to test this last property.
2. If the spatial hull is a tetrahedron, accept whenever the original disk has at most three interior vertices.

Condition $E$ means at least one hull vertex passes at least one test. The auxiliary erasures are a lifting argument only. Adjacent interior vertices of degree three would require all four triangles of a tetrahedral sphere inside a disk, which is impossible. Consequently simultaneously available erasures commute. The process terminates and the reduced disk is independent of choices, by induction on its size.

### 3.1 Why the first test works

Work on the reduced disk. Each degree-three erasure fills the triangle bounded by the old neighbors and adds no edge between surviving vertices. At each interior vertex $v$ choose positive coefficients on all incident vectors $u-v$ summing vectorially to zero. The vectors positively span the plane, so tiny positive weights on every ray can be balanced with additional nonnegative weights. On a forest, root each component and recursively scale a child's coefficients to equal the parent's coefficient on their common edge. This gives symmetric positive edge weights $\omega_{vu}$ with equilibrium at interior vertices. Interior edges joining two boundary labels may take arbitrary positive weights.

For an oriented edge $v\to u$ with triangles on the left and right prescribe the affine-plane difference
$$
F_R(z)-F_L(z)=\omega_{vu} J(u-v)\cdot(z-v),
$$
where $J$ rotates counterclockwise by $90^\circ$. Around each interior vertex the sum is zero by equilibrium. These face-adjacency loops span the dual cycle space. Euler's formula gives dimension equal to the number of interior vertices. In a linear dependence, coefficients of neighboring interior vertices must be equal and those with an edge to the boundary vanish. Every interior component has a route to the boundary because the entire disk graph is connected. Hence the loops are independent. The planes integrate consistently, agree along the edges, and have strict concave bends, as seen by restricting to a crossing line. Reinserting an erased vertex slightly above its triangle plane preserves all other strict folds by continuity and makes the three new folds strict. Section 2.2 now applies.

### 3.2 Why the second test works

Here is a short argument using the obstruction by redundant vertices in directed planar flips. Compare [Hang Si, Theorem 16](https://wias-berlin.de/preprint/2554/wias_preprints_2554.pdf) and Khoury's Theorem 14. Normalize the section through the three other hull points so that their $\eta$ values are one. Every interior label has $\eta>1$ because its spatial point is strictly inside the tetrahedron. Subtract one from the heights. The boundary is at zero and the interior heights are positive.

Perform any raising exchanges or degree-three deletions until none is possible. This terminates by the strict addition of exterior tetrahedra. If the surface is not concave there is an interior edge with a negative fold, using the sign convention in §3.1. No fold is flat by general position. To see the local effect of a negative fold, let the edge be $xy$ with opposite vertices $a,b$. Each opposite lift is strictly above the plane through the other triangle. If the union is convex, the segment $ab$ passes above $xy$ at their projected crossing, so the diagonal exchange would raise the interpolant. Otherwise one edge endpoint, say $x$, lies inside the projected triangle $yab$. The affine difference between the plane of $yab$ and that of $xya$ vanishes on $ya$ and is positive at $b$, so it is positive at $x$ as well. Orient each negative edge **from** the reflex endpoint of the union **toward** its other endpoint. The reflex endpoint is interior and lies strictly below the plane through the other three vertices. In particular it cannot have maximum height.

Each tail has an incoming negative edge. Indeed, the signed fold coefficients at the vertex satisfy the same equilibrium as in §3.1 by telescoping gradient differences. At degree three a negative fold implies the whole central vertex is below the plane of its neighbors, allowing deletion. At larger degree an outgoing ray has adjacent angular gaps summing to more than $\pi$. At most two rays have this property and two must be consecutive, since disjoint pairs of gaps cannot both exceed $\pi$. If there were no incoming negative edge, the negative rays could be strictly separated from the remaining positive rays by a line through the vertex. For one ray all others occupy an arc of length below $\pi$ containing its opposite direction in the interior. For two rays at angles $0,\alpha$ with $0<\alpha<\pi$, all other rays lie between $\pi$ and $\pi+\alpha$, by the gap conditions. In either case equilibrium is impossible after projection onto a separating normal.

Following incoming edges therefore yields a directed cycle with at least three distinct interior tails, all strictly below the maximum. With at most three interior vertices, one of them must attain the maximum whenever any are present. This contradiction gives concavity. The entire procedure used only the two spatial moves in §2.2.

## 4. Finite covering of failures of $E$

We need only a **cover** of the triangulations failing $E$, up to relabeling. Pseudomanifolds, unrealizable candidates and duplicates in the output would be harmless. The computation must never discard an actual triangulation failing $E$ without retaining an equivalent representative.

### 4.1 Abstract two-spheres

For the single tetrahedron at four points each link is a triangle and passes the forest test. In general the hull boundary is a triangulated two-sphere on $h$ vertices. Adding a new abstract vertex coned to the cycle of a hull link disk produces another two-sphere, on at most $n$ vertices. The auxiliary cone is purely combinatorial.

The program `spheres.py` starts with the tetrahedral boundary. For each next size, it subdivides each face of every preceding sphere and closes the resulting set under abstract diagonal flips with absent new edge, up to relabeling. This is exhaustive. A triangulated sphere has a vertex of degree at most five by Euler's formula. For degree four or five, at least one neighbor of the vertex has predecessor and successor that are not joined. Otherwise all diagonals of a quadrilateral or a pentagon would be present in the complementary disk, including crossing pairs. The incident edge to that neighbor can be flipped, reducing the degree. Repeat to degree three. If there are more than four vertices the opposite triangle cannot be a face, so erase that vertex and fill the hole by the triangle. Reversing the steps proves the induction. Every canonical key is a complete relabeled face list. Limiting the roots examined in canonicalization cannot identify two nonisomorphic spheres.

| vertices | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| two-spheres generated | 1 | 1 | 2 | 5 | 14 | 50 | 233 |

### 4.2 Matching the disks

In `assemble.cpp` delete each possible vertex and its incident triangles from each sphere of order at most $n$. The link of that vertex is the boundary of the remaining disk. Retain only disks failing the forest test. For a fixed boundary length $b$, enumerate every rotation and reflection to the prescribed boundary cycle, and every injection of its other $k$ vertices into the $n-1-b$ remaining labels. Eliminate identical triangle lists. A failure of the forest test needs at least three interior vertices to contain a cycle, so no disk with $b>n-4$ can survive. Before the tetrahedral-hull test the numbers of labeled disks for a fixed ordered boundary are as follows.

| $n$ | $b=3$ | $b=4$ | $b=5$ | $b=6$ |
|---|---:|---:|---:|---:|
| 9 | 16,740 | 2,880 | 270 | 0 |
| 10 | 888,960 | 150,840 | 17,760 | 1,320 |

The injections are enumerated as length-$k$ prefixes of permutations. Reversing the increasing unused suffix makes the current permutation the last with its prefix. The next permutation therefore advances by precisely one prefix. Both the boundary orientation and the starting point on its cycle vary. A globally extreme label outside this cycle is still eligible for the disk interior.

For each abstract hull sphere $S$, label the hull vertices first in an order favoring large degrees and previously exposed neighbors. The cycle at pivot $q$ is its link in $S$. The previous lists now supply all possible disks $D_q$. If $h=4$, require at least four interior disk labels for each. At the first pivot only, relabel the globally interior labels used there to the first available interval and keep a lexicographically least labeling under their permutations. In the local order at this pivot the boundary comes first and the remaining labels follow in increasing global order. Thus the other $h-1$ hull vertices occupy the first $h-1$ positions, including any that are absent from this disk. The permitted relabeling fixes all these positions and can be applied to an entire realization at once. Other pivots are unrestricted by this symmetry choice.

Join the lists, successively testing for every previously chosen $r$ the equality
$$
\{\{x,y\}\mid rxy\in D_q\}=\{\{x,y\}\mid qxy\in D_r\}.
$$
This is equality of the tetrahedra that contain $q,r$, including when $qr$ is a non-hull edge or absent. A sum of fixed pseudorandom integer weights modulo $2^{64}$ on shared tetrahedra is used to find a bucket. In that sum each tetrahedron is counted at its first previously selected hull vertex only. The matching test then compares exact sets of pairs. Collisions may add work and cannot lose a match. For $n\le10$ the 45 possible label pairs fit into 64 bits.

For completeness, the accelerated enumeration uses an Euler bound. A geometric ball with $n$ vertices, $e$ edges, $h$ hull vertices, and $t$ tetrahedra satisfies
$$
t=e-n-h+3.
$$
Indeed $4t=2f-(2h-4)$ for the total number $f$ of triangles, and $n-e+f-t=1$. In disk $D_q$, charge each triangle $F$ the amount $1/(1+|F\cap H|)$, where $H$ is the hull label set. Subtract one per non-hull label used and one half per hull label used. Summed over all disks, the charge is the number of tetrahedra touching $H$ minus the number of edges touching $H$. By the identity it is at most
$$
\binom{n-h}{2}-n-h+3.
$$
The program scales by twelve and lower-bounds every outstanding charge by the minimum for its pivot, ignoring future compatibility restrictions. Such a lower bound can only underestimate the charge still required.

### 4.3 Filling the interior

The chosen cones specify all tetrahedra meeting the hull vertex set. A triangle on three interior labels used once must have a second coface on purely interior labels. Try each possible fourth interior label, forbidding repeated tetrahedra and triangle counts above two. Continue until no triangle on interior labels is used just once. No interior-only tetrahedra of an actual completion can be missing then. Otherwise the face-adjacency graph of its tetrahedra, connected by a generic path inside the convex body, gives an interface triangle used once. Choosing the first outstanding triangle at each node therefore suffices.

Cone $S$ to a distinguished abstract outside label. In a true completion the result is a triangulated three-sphere. Require all labels present, two cofaces per triangle, a single circle at each edge, the sphere counts at each vertex link, and the closed three-sphere Euler count. Explicitly, a link with $v$ vertices must have $2v-4$ triangles. The closed complex with $n+1$ vertices and $t^{\prime}$ tetrahedra must have $n+1+t^{\prime}$ edges since it has $2t^{\prime}$ triangular faces. The edge check traverses each component of each edge link, counting components at both endpoints. These counts must agree with the numbers of distinct neighboring vertices. None of these tests is assumed sufficient for geometric realization.

Finally use complete relabeled tetrahedron lists with the distinguished label fixed. To obtain one such labeling start at a tetrahedron through the outside label and traverse triangular faces with a known opposite coface, assigning the other vertex as necessary. Face-adjacency connectivity guarantees that this labels the entire sphere for a genuine completion. No reduction uses a hash as an isomorphism certificate. Removing the auxiliary tetrahedra gives the stored record.

**Exhaustion I.** Running this construction for $4\le n\le10$ gives no surviving record for $n\le8$ and the following lists.

| $n$ | $h=4$ | 5 | 6 | 7 | 8 | 9 | 10 | total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 52 | 0 | 0 | 0 | 0 | 0 | — | 52 |
| 10 | 73,715 | 9,855 | 1,324 | 42 | 13 | 8 | 33 | 84,990 |

## 5. Exhausting the geometry using signs

### 5.1 Necessary signs

For each increasing quadruple use a Boolean sign variable, extending to ordered quadruples by alternation. We can prescribe a positive sign for one cell by simultaneous reversal. For two cells on a shared face $f$, their opposite vertices give opposite signs of $[f,x]$ with the same face order. At a boundary face every other label gives the same sign as the unique opposite vertex. Propagate these constraints, including signs for quadruples outside the cell list. A conflict rules out a geometric realization.

For distinct labels $i,j,a,b,c,d$, consider the three products
$$
[ijab][ijcd],\quad -[ijac][ijbd],\quad [ijad][ijbc].
$$
They cannot all have the same sign. Their sum vanishes by taking the two-dimensional quotient by the span of the first two homogeneous columns and expanding the two-by-two determinant identity. General position excludes zero. There are $\binom n2\binom{n-2}4$ rows, namely 1,260 at nine and 3,150 at ten. These necessary sign conditions suffice for the exclusion argument even if they allow unrealizable systems.

### 5.2 Forbidden paths as clauses

For a current triangulation $T$ define a successful endpoint $U$ by the following rule.

* At nine points require $E(U)$.
* At ten points require $E(U)$ or $|U|<|T|$, where the size counts tetrahedra and $T$ is the **start** of the path.

Suppose a realization of the starting record admits no successful path among those tested. For a five-set $W$ let $A$ be the set of omissions of all its four-subsets currently present as cells, and $B=W\setminus A$. We use it only if $|A|\in\{2,3\}$. The required pattern of alternating minors is constant on $A$ and opposite on $B$. One present cell already has known orientation and fixes the overall sign. If a required sign contradicts known data, discard this proposed path. Otherwise record every additional required sign and replace all the old cells by the complementary side. The orientations of those new cells are now known under the recorded assumptions.

Repeat the procedure down the proposed path. Whenever the final list is a successful endpoint, at least one recorded requirement must fail in the hypothesized realization. Add the disjunction of the negations of these requirements as one clause. An empty clause is an immediate contradiction. Indeed, if all recorded requirements hold, §2.1 gives legal flips by induction in the same coordinates. Signs known initially remain fixed and each new cell has its required orientation. The hull labels used in $E$ remain unchanged throughout. There is no need to infer that any arbitrary symbolic intermediate list has a geometric realization.

For each record surviving the initial constraints the checker considers all five-sets for single steps. A support with fewer than two known cell orientations cannot contain the necessary old side because all starting cells have known signs. The supplied path files add only sequences of five-set masks. Their intermediate cells, requirements, and terminal condition are recomputed. The checker does not require that all short paths be listed.

### 5.3 The finite refutation

`refute.cpp` branches on the signs themselves. At a partial assignment use the following implications repeatedly.

* A row with two opposite determined products is already satisfied. Two equal determined products force the third to have the other sign. If one factor is unknown this fixes it. Three equal products give a conflict.
* A path clause with a true literal is satisfied. With all but one literal false the last is forced. With all false it gives a conflict.
* Otherwise choose an undecided sign and test both values, restoring all propagated values on backtracking. A node is refuted only by conflict or two refuted children. A budget overrun returns an unresolved status and fails the run.

The procedure has at most $\binom n4$ distinct signs to assign down a branch.

**Exhaustion II.** The following totals use the two supplied path files. A refutation rules out the combination of the necessary signs and failure of all tested paths. It can also occur immediately at the initial face constraints.

| $n$ | records | records with extra paths | extra paths | refuted | possible | over budget |
|---|---:|---:|---:|---:|---:|---:|
| 9 | 52 | 2 | 5 | 52 | 0 | 0 |
| 10 | 84,990 | 44 | 343 | 84,990 | 0 | 0 |

The geometric conclusion is universal. Fix any actual triangulation failing $E$. By Exhaustion I a relabeling gives a stored starting record. Its actual signs, after normalization, satisfy the necessary constraints. Exhaustion II therefore forces some successful path for those coordinates. Undo the relabeling to get the corresponding flips on the given point set. The choice of path may depend on the realization of that same record. Nothing requires a converse from abstract signs to coordinates.

## 6. Connectivity

Fix $P$ and a connected component. If the component misses $E$, choose a triangulation in it with the fewest tetrahedra. Such a minimum exists since the cells are four-subsets of a finite set. For at most eight points there is no record to represent this triangulation. At nine points a successful path reaches $E$ within the component. At ten points it either does so or stays in the component and strictly decreases the chosen minimum. This contradiction proves that every component meets $E$.

Now induct on $n$. At four points the unique tetrahedron is regular. At each subsequent size through ten, every starting triangulation can reach one satisfying $E$. Choose a passing hull vertex $q$. By §§2–3 the resulting triangulation reaches placing form there. Its restriction to $K$ uses all remaining points. By induction the restriction reaches a full regular triangulation. Section 2.1 lifts this path with the exterior cones fixed and shows that the extension of the endpoint is regular. Throughout the spatial path all coordinates and all labels of $P$ have been retained.

Thus every component meets the same connected set of full regular triangulations by §2.1. This proves the theorem.

## 7. Computational scope

Run `python verify.py --full` for the two exhaustions. The [reproduction guide](REPRODUCE.md) specifies the formats, implementation checks, expected output and optional regeneration of the path suggestions. Both exhaustions use discrete operations. No coordinate sampling, geometric tolerance or external catalogue is required.

The argument depends on the mathematical reductions, their implementation and the execution environment. The paths are suggestions whose consequences are recomputed by a branching search. The package does not contain a formal proof or a separately checkable trace of each search node. See the [project notes](../SOURCES.md) for provenance and review status.
