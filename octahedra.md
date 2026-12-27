# An overlap condition on octahedra

MercuryOM · Proof draft

Use the [fixed-point model](README.md). An **octahedron** is a six-label subset whose own convex hull has graph $K_6$ minus a perfect matching. Its three missing hull edges are its diagonals. Other points may lie inside that hull.

**Theorem.** Suppose any two distinct octahedra share at most four labels. For any number $n$ of points the full flip graph is connected. A terminal triangulation is one with no $2\to3$ move. All terminals have the same number $m$ of missing edges. They are in bijection with the matchings described in §6, and the full graph has diameter at most $2\binom n2+4m$.

The proof first follows each missing segment through cells, then compares different terminals. It uses no enumeration over point sets. Write strings of digits for sets of local labels. Write $pq\mid abc$ if the open segment pierces the relative interior of the triangle. Such a split of five labels gives the two decompositions of a convex bipyramid, as in [§2.1 of the bounded proof](ten/proof.md). A full old side suffices for a geometric flip. Each $2\to3$ adds just one edge, so every state reaches a terminal.

## 1. The six-label calculation

Let $N_M(x)$ be the positions of negative barycentric coordinates of $x$ in tetrahedron $M$. They index the visible opposite faces. If $pq$ crosses the interior of $M$, the negative sets are disjoint. Suppose both have size two. Label $M=0123$, $p=4$, $q=5$, with negative sets $01,23$ respectively. Interchange 0 and 1 so that $45$ enters across $023$.

Use homogeneous point columns with initial coordinate one. Positive rescaling of each preserves dependence signs and positive cones. In basis $0,2,3,4$ normalize using $45\mid023$ and the signs of 4 relative to $M$ to obtain

$$
5=(1,1,1,-1),\qquad 1=(-a,b,c,-1).
$$

Here $a,b,c>0$. Substitution gives $5=1+(1+a)0+(1-b)2+(1-c)3$, where the bare digits on the right denote columns. Thus $b,c>1$. Equality of $b,c$ would make $0,4,1,5$ coplanar. Relabel so $b>c$. Eliminating one label at a time gives this table.

| Omitted | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Segment | 23 | 45 | 45 | 01 | 01 | 23 |
| Triangle | 145 | 023 | 013 | 245 | 235 | 014 |

For omissions 0, 2 and 3 use the combinations $1+a\,5$, $b\,5-1$ and $c\,5-1$ of columns. No singleton side occurs. Any nonextreme point would lie in a tetrahedron of four others by Carathéodory's theorem and general position. The simplicial hull has twelve edges by Euler's formula. The three piercing pairs are excluded, so they give exactly its missing matching. Also $45$ exits $M$ across $013$. This calculation needs no mesh around $M$.

## 2. Tracing a missing edge

In a terminal, direct a missing segment from $p$ to $q$. Its first cell is $pABC$, its second $M=ABCD$. General position excludes tangencies or crossings of edges. If $D=q$ we could add $pq$. Otherwise $p$ has a negative coordinate at $D$ and at least one more, since a single negative would give $pD\mid ABC$ and an available flip. Fullness forces at least one negative for $q$. Two negatives for $q$ give §1 immediately.

If $q$ has just one negative, say at $A$, then $Aq\mid BCD$. Start again along the missing edge $Aq$, whose first cell is $M$. This process stops. With $q$ as origin, $p$ is a strictly positive combination of $A,B,C$ and $A$ of $B,C,D$. The direction cone of the first cell grows strictly from $\operatorname{pos}(A,B,C)$ to $\operatorname{pos}(B,C,D)$, since the former misses the ray of $D$. Only finitely many cells exist.

**A restart forces forbidden overlap.** At the final restart use §1 for the new first and second cells $0234,0123$ and segment $45$. Just before that restart the first cell was $6F$ where $F$ is a face of $0234$ containing 4 and $65\mid F$. Label 6 is outside $0234$ and distinct from 5. It cannot be 1, since $15$ is a hull edge of the six points.

In the basis of §1 the coefficient of 6 at 4 is positive by the piercing, so write $6=(r,s,t,1)$. The positive combination $6+\lambda5$ lying on $F$ has one of its first three entries zero and the rest positive. Hence $-1<\min(r,s,t)<0$. At least two entries are negative or the two cells adjoining $F$ could flip. General position gives $r\ne a$.

* If $r<a$, in basis $0123$ the columns of 6 and 5 are $(r-a,-1,s+b,t+c)$ and $(1+a,1,1-b,1-c)$. Each has two negatives. For $\lambda$ just above 1, $6+\lambda5$ is strictly positive. Section 1 gives octahedron $012356$.
* If $r>a$, then $s,t<0$. In basis $2345$ the columns of 6 and 1 are $(s-r,t-r,1+r,r)$ and $(a+b,a+c,-1-a,-a)$. They have two negatives each. For positivity of $6+\lambda1$ choose
  $$
  \max\{(r-s)/(a+b),(r-t)/(a+c)\}<\lambda<
  \min\{(1+r)/(1+a),r/a\}.
  $$
  Both lower bounds are below $(1+r)/(1+a)$ since $s,t>-1$ and $b,c>1$. This upper bound is smaller than $r/a$. Section 1 gives octahedron $123456$.

Normalize the positive combinations to recover affine intersections. Either octahedron shares five labels with $012345$. Under the theorem's hypothesis **every directed trace therefore stops immediately**.

## 3. Exactly three cells

Consider any intermediate cell $M$ crossed by $pq$. If $q$ is negative only at $z$, the next cell $N$ across $M-z$ is also the second cell along $zq$. Immediate termination gives $q\notin N$, two negatives for $q$ there and octahedron $N\cup\{z,q\}$. Also $p\notin N$, since a cell containing $p$ and meeting the open segment in its interior would have been first.

Two negatives for $p$ at $N$ give another octahedron $N\cup\{p,q\}$. A single negative must be at the new label $w\in N-M$ by visibility of the entry face. Tracing $wp$ then gives octahedron $M\cup\{w,p\}$, sharing $M\cup N$ with the first one. Both cases contradict the hypothesis. By symmetry both endpoints have two negatives at every intermediate cell. Two consecutive such cells would again give distinct octahedra sharing five labels after adjoining $p,q$. There is at least one intermediate cell because the segment cannot be added immediately.

Thus each missing edge has exactly three cells along it, supported on one octahedron $S$. Two pairs piercing the same mesh face would have supports containing the five labels of the two adjoining cells, hence identical supports. The other two diagonals are edges of the middle cell. This proves **unique piercing** of any pierced terminal face.

## 4. The three choices on a support

A support occurs when it is obtained in §3. Number it once as in §1. For a missing diagonal $d_i$ let $R_i$ list the three cells, $h_i$ the common edge of the two pierced faces, and $A_i=d_i\cup h_i$ a four-label set, also viewed as a tetrahedron. The two faces follow from the segment table and the middle cell consists of the other four labels. The signs put the two endpoints on the required sides.

| $i$ | $d_i$ | $h_i$ | $A_i$ | $R_i$ |
|---|---|---|---|---|
| 0 | 45 | 03 | 0345 | 0234, 0123, 0135 |
| 1 | 01 | 25 | 0125 | 0245, 2345, 1235 |
| 2 | 23 | 14 | 1234 | 0124, 0145, 1345 |

The permutation $(0\,2\,4)(1\,3\,5)$ cycles the rows. In $R_i$ the link of $h_i$ includes a length-three path between endpoints of $d_i$. At each $d_j$ for $j\ne i$ it includes a length-two path between endpoints of $h_j$. For row 0 these paths are $4,2,1,5$ at 03, $2,3,5$ at 01 and $4,0,1$ at 23.

Each $R_i$ together with the two $A_j$ for $j\ne i$ triangulates the six-point hull. In row 0 join $0125$ along $012,015$ and $1234$ along $123,234$. The signs in §1 put cofaces on opposite sides. Cancellation leaves the eight hull triangles taking one label from each diagonal pair. With cells positively oriented, coverage is one by counting signed face crossings from outside. Any two $A$'s thus have disjoint interiors by using the third row. Consequently $R_i$ covers $A_i$ and each of its three cells has open overlap with $A_i$, since it contains part of $d_i$ in its interior.

If $R_i$ and $A_j$ are present for $i\ne j$, two flips replace them by $R_j$ and $A_i$. For $i=0,j=1$ replace $0123,0135,0125$ by $0235,1235$ on $01235$, then $0234,0235$ by $0245,0345,2345$ on $02345$. These are complete circuit sides by §1. Cycling and reversing covers all six changes.

## 5. Comparing terminals

Suppose $T$ contains $R_i$ and terminal $U$ contains edge $d_i=pq$. Write $abc,bcd$ for the faces pierced in $T$, with $bc=h_i$. Take any face $pqy$ in $U$. If $y$ is outside $abc$, the intersection segment with $abc$ starts inside $pq$ and inside $abc$. It cannot end on $py$ or $qy$ by unique piercing in $T$. General position excludes vertex contacts and crossings of disjoint edges. Thus an edge of $abc$ pierces $pqy$. The same holds for $bcd$ when $y$ is outside it.

For $y$ outside $S$, uniqueness in **$U$** forces both edges to be $bc$. In the plane transverse to $pq$, such a $y$ projects strictly inside the sector of angle less than $\pi$ spanned by $b,c$. The link of $pq$ must wind all the way around because this diagonal is interior. It must therefore include $a$ or $d$. In the former case an edge of $bcd$ pierces $pqa$, in the latter an edge of $abc$ pierces $pqd$. The support in $U$ already has five labels of $S$, so equals $S$. It chooses a different diagonal.

Moreover, in the outside-$y$ case the support $S'$ for missing $bc$ contains $p,q,b,c,y$ and cannot contain $a$ or $d$. Apply the outside-label argument **in reverse** to $bc$ in $U$ and $bca$ in $T$. The common edge of the two faces pierced by $bc$ must pierce $bca$, hence equals $pq$. The two roles are exchanged at the same four-set.

Every alternative $j$ can occur in some comparison terminal. Start with the tetrahedron on the endpoints of the two diagonals other than $d_j$. Insert remaining labels successively by coning visible hull facets for exterior points or subdividing the containing tetrahedron for interior points. All existing edges survive. Add edges to a terminal. It contains $d_i$ when $j\ne i$, forcing occurrence of $S$ by comparison. Only $d_j$ can be absent. This constructs a comparison object without assuming reachability.

## 6. Which changes are possible?

Match each occurring support to its chosen four-set $A_i$, called occupied. This set cannot itself be a cell since $d_i$ is missing. Two supports cannot occupy the same set. Each of their triples covers it and each cell meets its interior openly. Choosing points in those overlaps off all mesh faces forces identical triples and thus identical supports.

For an unchosen $j$, **$A_j$ is a cell precisely when unoccupied**. Compare with a terminal choosing $j$. If the current link of $d_j$ has a vertex outside $S$, §5 gives an occupant with reversed roles. Otherwise this link lies entirely on $S$. Any additional cell on $S$ compatible with $R_i$ must be one of the two remaining tetrahedra of §4. They meet only in an edge, so the connected open interior of such a cell lies in one of them, and extremality of all six points forces equality. Closing the length-two link path at $d_j$ requires $A_j$.

The two flips of §4 into a vacancy leave a terminal with the same supports. The only missing edge changed is $d_i$ replaced by $d_j$. Each disappearing old face is internal to the four-cell region and its cofaces together have five labels of $S$. Any other missing edge piercing it would have the same support, impossible. Thus every other missing edge retains both pierced faces. The new missing edge also pierces two faces. A single edge addition removes only one face, so none is available. The two faces and endpoints determine each unchanged support.

An occupant blocks **at most one currently unchosen option**. If it blocks an option with diagonal $pq$ and common edge $bc$, it has missing $bc$ and common edge $pq$ by §5 and occupancy uniqueness. In the circular link of $pq$ the occupant contributes a length-three path from $b$ to $c$. Every blocked support contributes a length-two path there. A simple circle has only two simple paths between those vertices, fixing the intermediate label of that shorter path. Any two blocked supports would share this label and $p,q,b,c$, hence coincide. Within one support the diagonal determines the option.

## 7. Reconfiguration and the graph bound

Start with the $m$ supports of one terminal. Each has two unchosen options. Draw a waiting arrow to the occupant of each blocked option. Every indegree is at most one. A vacancy is reachable from each support, since otherwise a reachable set of size $s$ would have $2s$ internal arrows. Reverse a simple path to a vacancy to free the starting position. To take a specific blocked option of $S$, start at its occupant and avoid $S$. Failure would force $2s\le s+1$ for the reachable set excluding $S$. The singleton case is impossible since there are no loops and $S$ cannot block twice. Thus any one choice can be realized while preserving the family.

Given a target matching covering all supports, direct each incorrect support to its target's current occupant or to a vacancy. Targets are distinct, so the arrows form paths and cycles and cannot enter a correct support. Fill paths from their vacant ends. For a cycle, find a shortest waiting path from the cycle as a whole to a vacancy. Its internal objects are outside the cycle. Move them backwards into free positions, move the starting support temporarily to its third option, fill the cycle backwards and move the start to its target. Restore the borrowed objects in reverse order of their moves. Every change was to a vacancy.

After filling the paths, plan these detours in the same waiting graph. Distinct cycles have disjoint reachable object sets by indegree at most one, as traced backwards. A common vacant endpoint may be reused since it is restored. Each finished cycle only permutes its occupied positions. A cycle of length $l$ borrowing $b$ outside objects takes $l+1+2b$ changes. Path lengths counted in moved objects plus cycle lengths total at most $m$. Since borrowed objects are disjoint and outside the cycles, all extra costs total at most $2m$. This gives at most $3m$ changes or $6m$ flips.

Finally compare arbitrary terminals. If one has support $S$ missing $e$ and the other contains $e$, §5 forces $S$ in both. If both miss $e$, change the choice of the second terminal's support for $e$, preserving its family. Now compare again. Symmetry gives identical families, so we can match their choices.

Equal choices give equal edge sets, which determine the triangulation. Otherwise two different cells from the two triangulations have overlapping interiors. Subtract the barycentric representations there, cancel shared weights and normalize the positive and negative parts separately to sum to one. An extreme solution with these sign restrictions has support at most five by the three coordinate equations and two normalizations. General position forces five. A singleton side contradicts fullness, and a two-against-three split would pierce a face by an edge of its own mesh since the edge sets agree. Both are impossible.

Each initial ascent uses at most $\binom n2-m$ flips. Join the terminals and reverse the second ascent. This proves the theorem, including the claimed bound. The matching changes need not describe shortest paths through nonterminals.
