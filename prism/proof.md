# Three prescribed edges and arbitrarily many components

MercuryOM · Computer-assisted proof draft

For a set $H$ of edges let $F_H$ be the induced subgraph of the [full flip graph](../README.md) on states containing every edge of $H$. Other edges may occur.

**Theorem.** For each integer $k\ge1$ there are $6+k$ points in general position and three vertex-disjoint edges $G$ such that $F_G$ has exactly $k$ connected components and every $F_H$ with $H\subsetneq G$ is connected. For any two states of $F_G$ and any chosen $g\in G$, a path can preserve the other two throughout and delete $g$ at most once, restoring it before the end of the path or on its last step.

The unrestricted graph in this construction is connected. The proof uses [the endpoint lemmas](../pairs.md) and small integer checks. It requires neither the ten-point enumeration nor the eleven-point refutations.

## 1. A twisted triangular prism

Use the following outer labels.

~~~text
0  (10,0,0)    1  (0,10,0)    2  (-10,-10,0)
3  (10,1,10)   4  (-1,9,10)   5  (-9,-10,10)
~~~

Write $A=012$, $B=345$, $G=\{04,15,23\}$. For fixed $0<s_1<\cdots<s_k<1$ take sufficiently small $\delta>0$ and interior labels

$$
z_i=(\delta s_i^2 u+\delta^2 s_i^3 v,\ 5+s_i),
\qquad u=(-1,3),\quad v=(1,0).
$$

One may take rational parameters and scale to integers. The reference configuration adds $6=(0,0,5)$ and $7=(0,0,6)$. [The verifier](verify.py) checks that its minimum absolute four-point determinant is 10 and every plane through three outer labels puts 6 and 7 on the same side. Its hull facets are $012,345,134,013,035,025,124,245$.

With at most two interior labels the determinant signs are those of the reference in height order. Indeed on the unperturbed axis, determinants with one interior label are affine in its height and have the same sign at both ends. With two interior labels they are proportional to the height difference. Strict signs persist for small perturbations.

For one outer label and three interior labels, expansion along the horizontal coordinates gives leading term $\delta$ times the Vandermonde product of the three parameters times the planar determinant of the outer horizontal vector with $u$, up to the fixed ordering sign. This follows from the columns of functions $1,s,s^2$ on the three inner rows. All six planar factors are nonzero. For four inner labels the functions are $1,s,s^2,s^3$ and the factor is $\delta^3\det(u,v)$ up to sign. Thus general position and all these sign rules hold simultaneously for a sufficiently small choice at each fixed finite size.

Any two consecutive interior labels in **any remaining subsequence** lie on the same side of every plane through three other remaining points, since exchanging one for the other preserves its order among those points. Through this pair take the plane equating $\phi(x,y)=-2x+y$ to its linear interpolation in height at the pair. Only outer labels 0 and 3 lie on the negative side for small $\delta$. The inner values $5\delta s^2-2\delta^2s^3$ are strictly convex in $s$, so every remaining inner label outside the interval lies above the extended chord. There are finitely many pairs to accommodate. Thus [Sections 1–3 of the endpoint lemmas](../pairs.md) give a transfer to four neighbors at one endpoint while preserving all prescribed outer edges.

## 2. Standard states and finite checks

Put

$$
\mathcal S=\{014,125,023,034,145,235\},
\qquad \mathcal C=\{0134,1245,0235\}.
$$

In state $T_i$ use $\mathcal C$ and cone all six side triangles $\mathcal S$ to the active label $z_i$. Start the two end regions with $Az_i$ and $Bz_i$. Insert $z_{i-1},\ldots,z_1$ in descending order, each time subdividing the cell on base $A$. Similarly insert $z_{i+1},\ldots,z_k$ in ascending order at $B$.

For one inner label the resulting eleven positive cells have exactly the oriented boundary of the hull by the integer check below. Their coverage count is one. Both base projections strictly contain the origin. Hence on the axis every lower inner label lies strictly in $Az_i$ and every higher one in $Bz_i$, also at subsequent insertions. The signs persist under perturbation. Insertions define states, and each end filling is regular by [§4 of the endpoint lemmas](../pairs.md).

The following finite facts suffice.

* With only label 6 added, the graph has 26 states. Requiring any one, any two or all three edges leaves respectively 13, 5 or 1 states. All eight graphs are connected. The sole state with all three is the standard one.
* With one or both reference inner labels, the only flips from each standard state are the three deletions in $G$. No segment pierces any triangle of $\mathcal S$.
* For the two-label reference, a bridge from the lower to the upper active state uses the following edge additions and deletions when $g=04$.

$$
-04,\ +17,\ -46,\ +27,\ -56,\ +07,\ -36,\ +04.
$$

Cycle $012$ and $345$ together to obtain the lists for $15,23$. Each list is checked at the actual coordinates. The two end cells $0126,3457$ survive every step. Therefore each bridge works between consecutive $T_i,T_{i+1}$ with 6 and 7 replaced by $z_i,z_{i+1}$. All local signs agree and the remaining points refine only the two unchanged end cells.

### How to check the finite facts

Run [verify.py](verify.py) as in the [reproduction guide](../REPRODUCE.md). It computes integer determinants and the five-point partitions by alternating minors. A singleton side excludes a tetrahedron containing an input point. Two surviving tetrahedra conflict if one contains the segment and the other the pierced triangle of a partition. Such a pair cannot coexist. Conversely any intersection beyond their common face produces a circuit by cancelling common barycentric weights and taking minimal support, exactly as in [§7 of the octahedron proof](../octahedra.md). This elementary argument needs no overlap hypothesis.

Starting with all hull facets as frontier, take a frontier triangle with the fewest compatible candidate cells. Branch over them, toggling the four faces of each added cell and excluding that cell and its conflicts. In any true completion exactly one further cell must cover the chosen triangle. If the frontier empties, no omitted part of a true completion could remain because the cell adjacency graph is connected by generic interior paths. The program checks full vertex use and equality of oriented boundary chains. For positive tetrahedra, counting crossings along a generic line from outside gives coverage one inside and zero outside. With compatible cells this proves a triangulation. Duplicate states are checked explicitly.

For each prescribed subset, search by both directions of every complete two-against-three circuit, skipping forbidden deletions. This counts components without assuming reachability from one starting state. The bridge check separately requires the specified flip at each step, the end cells and the exact target. The larger examples in the guide are supplementary.

## 3. Every component contains a standard state

Fix $H\subseteq G$. Induct on $k$ from the one-label check. From an arbitrary state, use any consecutive pair and §1 to obtain a four-neighbor inner label $z_j$. Suppress it in the smaller problem. The surviving subsequence satisfies the same construction hypotheses. By induction there is an $H$-preserving path to a smaller standard state with some active $z_i$. Replay it with $z_j$ inserted throughout by [the replay lemma](../pairs.md).

The extra insertion at that endpoint lies in one of the two end regions. Its current and standard fillings are both regular, since both arose by successive insertions. Connect them inside that end by full regular flips. The end boundary stays fixed and no edge of $H$ runs through the end interior. This reaches $T_i$.

## 4. The first possible change of a side cone

Now prescribe all of $G$ and start at $T_i$. Allow arbitrary prior rearrangement inside the ends. We show that no first change of the exterior cells or side cones can occur.

No pair pierces a triangle of $\mathcal S$ by the checks in §2, since a segment uses at most two inner labels. Every edge of these triangles is a hull edge or prescribed. A $2\to3$ removing one of these faces would require a piercing segment. A $3\to2$ removing one would delete an edge of it. Thus these triangles stay. The remaining faces of $\mathcal C$ are hull faces. Each exterior tetrahedron is empty and all its faces are fixed, so it remains a cell.

With the side cones unchanged, the residual regions $Az_i,Bz_i$ meet only at $z_i$. The connected open interior of any remaining cell must lie in one of them. Consider the first flip using a side cone.

* A deletion removes an edge of that cone. An outer pair is protected. An edge from $z_i$ to an outer vertex already has three side cones and at least one end cell incident to it, ruling out degree three.
* An addition across two side cones is excluded by the one-inner-label circuit check. An addition across an exterior cell would pierce a protected face. Across an end cell the common face uses $z_i$ and a base edge. The opposite endpoint there can only be the third base vertex or an inner point on that end. The former is the single-label test. The latter gives exactly the adjacent pair at that base edge in one of the two reference standard states, according to height order. Neither admits the flip.

This proves invariance even after arbitrary end changes. Distinct active labels give distinct side cones, so §3 yields exactly $k$ components.

## 5. Releasing one edge

For $H\subsetneq G$ choose $g\in G-H$. The bridges connect all standard states while preserving the other guards, and §3 connects every state to one of them. For endpoints in $F_G$, first use paths keeping all three to their respective standard states. Traverse consecutive bridges monotonically between the two indices, reversing as needed. At a shared standard state the final restoration of $g$ and the next deletion are inverse flips, since the incident cells determine the only possible deletion at that edge. Cancel each such pair. The path now needs at most one deletion and one restoration of the selected edge.
