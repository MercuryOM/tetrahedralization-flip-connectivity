# A local reduction at eleven points

MercuryOM · Computer-assisted proof draft

**Theorem.** In a full triangulation of eleven fixed points in general position in three dimensions, suppose two distinct labels $p,q$ pass the following test. In every tetrahedron containing exactly one of them, replacing that endpoint by the other preserves the orientation determinant. Then at most ten geometric $2\leftrightarrow3$ flips suffice to reach one of these goals.

1. An interior endpoint has exactly four neighbors.
2. Every cell incident to a hull endpoint contains the other endpoint.

Both hull and interior endpoints are allowed. If both are interior, nine flips suffice. Further moves to placing form in case 2 and the path to regularity in either case are outside these bounds.

The local bounds use [the endpoint lemmas](../pairs.md) and the finite refutations below. Only the corollary in §5 uses [connectivity through ten points](../ten/proof.md).

## 1. Counting the two sides

Use the two directed graphs of single-endpoint cells in [§1 of the endpoint lemmas](../pairs.md). Put $m=|M|$ for the number of vertices of the link of $pq$ and $a,b$ for the numbers of extra neighbors of $p,q$ outside the edge link and the endpoints. By the disjointness argument there, $m+a+b\le9$.

First take an interior edge $pq$. In the link at $p$ there are $1+m+a$ vertices and $m$ triangles containing $q$. The sphere formula $2v-4$ and the disk formula $2v-d-2$ with boundary length $d$ give respectively $m+2a-2$ and $m+2a-d$ triangles for the $p$-only cells. The transfer budget is this count minus one at an interior endpoint, or the count itself on the hull. It is at most $m+2a-3$ since $d\ge3$. The budgets sum to at most 12. A cyclic side needs at least six units of budget by the winding argument, including the fact that an interior endpoint has a further source triangle at its opposite pole. Unless both graphs have cycles, an acyclic side can therefore finish in at most six moves.

For a hull edge the link is a path with $m-1$ double-endpoint cells. Both sides are acyclic. Each disk now has at most $m+2a-2$ or $m+2b-2$ single-endpoint triangles. The budgets sum to at most 14, so the cheaper side needs at most seven moves.

## 2. The only shape with two cycles

Assume both graphs have cycles. The three disjoint winding sets force $m=a=b=3$. Each side has exactly a six-triangle band visited by its cycle. An interior endpoint has one additional triangle at the far pole, and a hull endpoint has boundary length three.

Indeed the two walks recording the ends of crossed edges each make exactly three steps, so each is a triangle. The far one uses all three extra vertices. These lie on the far side of the simple curve, so the near walk uses the three vertices of $M$. Every visited triangle has one ring edge and two edges joining the rings. The remaining far triangle is either the polar face or the boundary of the disk. If a walk made two successive steps, a fixed vertex on the other ring would have three consistently oriented crossed edges to all three vertices of the first ring. Those three directions would lie in a single open semicircle, contradicting winding. Thus the walks advance alternately and in the same cyclic sense.

Label $p=0,q=10$. In increasing azimuth label the three rings from low to high $123,456,789$, with $456=M$. Write $l_i,u_i$ for the lower and upper vertices in a band, indices modulo three. An arrow $x\to y$ means $[0,10,x,y]>0$. The band between the first two rings uses apex 0 and that between the last two uses apex 10. After cyclic shifts of the starting labels, alternation and the uniform direction across each cycle give the following table.

| Type | Arrows | Ordered triangles positive after either apex |
|---|---|---|
| $+$ | $l_i\to u_i,u_{i+1}$ | $(l_i,l_{i+1},u_{i+1})$, $(u_{i+1},u_i,l_i)$ |
| $-$ | $u_i\to l_i,l_{i+1}$ | $(l_i,l_{i+1},u_i)$, $(u_i,l_{i+1},u_{i+1})$ |

To see the orientation, traverse a lower ring edge in positive azimuth. The positive axial ray is on its positive side, and the adjacent band triangle lies toward that side. For an upper edge reverse the traversal. The third vertex is the unique common cross-ring neighbor. The same-side hypothesis transfers the signs between apices. After fixing the middle ring by the first band, we can still rotate the last ring independently. Thus there are four cases. Each vertex has exactly two cross-ring neighbors **within each incident band**.

## 3. Finite exclusion of a blocked band

We seek a short path consisting of flips avoiding both endpoints followed by one flip changing two cones of a single endpoint. Its two old link triangles must be replaced by two on the other diagonal. On the last five-set, all four triples off the apex must put 0 and 10 on the same side. This suffices for the new single-endpoint cells to pass the local test. The double-endpoint cells stay fixed.

### What the Boolean variables describe

Use 330 signs on increasing quadruples of $0,\ldots,10$, extended by alternation, and 210 cell indicators on quadruples of $0,\ldots,9$. In the uniform calculation (Sections 3 and 4, mode `univ`), record all actual cells avoiding both apices and precisely the twelve band cones, writing 0 for the upper apex 10 **only in cell indices**. All other indicators containing 0 are false by definition. Double-endpoint cells and possible polar cones are omitted. The sign variables for the two apices stay distinct.

In the two-interior calculation (mode `loose`), additionally record the lower polar cone with ordered triangle $(1,3,2)$ and upper one with $(7,8,9)$. Their directions surround the respective far poles, giving the reversed lower and positive upper order. The test supplies both apex signs. In this case we really can identify 10 with 0 in the cell chain. The outer hull stays fixed. Double-endpoint cells collapse, all other cells keep positive orientation, and the boundary chain still equals the hull boundary since identification commutes with the simplicial boundary operator, with degenerate cells zero. Positive coverage is therefore one, as seen by crossing faces from outside along a generic line. Overlaps or duplicates are impossible, and general position forces face-to-face contact. In particular a point of a face interior cannot end at a different coplanar triangle, and any transverse interior crossing would force overlap. Interior vertices cannot occur solely in collapsed cells since their spherical links would be cones. This justifies all face constraints on the identified mesh.

### Necessary conditions

[The Python checker](verify.py) generates clauses from scratch. To forbid a simultaneous list of literals it takes the disjunction of their negations.

1. Require the ring and cross-ring arrows, oriented triangles and apex indicators above. For each five-set among 0 through 9 forbid the alternating minors from having one common sign, since affine dependence coefficients sum to zero.
2. For each pair $a,b$ and four other labels, the terms in
   $$
   [abcd][abef]-[abce][abdf]+[abcf][abde]=0
   $$
   cannot all have equal sign. This follows by expanding the two-dimensional determinant identity after quotienting by the first two columns. Enumerate both common product signs and both signs of each first factor.
3. In uniform mode consider triangles avoiding 0, skipping $123$ and $789$. All possible cofaces of a considered triangle are recorded. Collapsed cells have no such face, and each omitted polar cone could only contribute its ring. For a recorded upper cone the same-side test gives the correct side using apex 0. Forbid two selected cofaces on the same side. If a coface is selected and some label lies on the opposite side, require another coface since the face is internal. Testing opposite labels only among 0 through 9 is sufficient for necessity. In two-interior mode apply these rules to every triangle of the identified mesh.

### Negating the short routes

For each possible direct last step, try every two-versus-three split and overall sign on its five labels. Require a complete old side with exactly two cones of a common physical apex. Any third old cell avoids both endpoints. Require sign agreement after apex substitution on all four off-axis triples. The checker recomputes the physical circuit as well. In increasing order moving 10 from the first position to the last of a quadruple changes its sign three times. Therefore the extra sign for each increasing $0abc$ has the opposite polarity on $abc\,10$. The old and new sides must correspond exactly, and the two old and two new link triangles have disjoint diagonals. Forbid the conjunction of these signs and old cells under the assumption that no direct step succeeds.

For each supplied route the checker starts with only its required cells. Every support before the last lies among labels 1 through 9. Using one sign assignment throughout, compute both circuit sides by the alternating minors. Require the complete old side and replace it with the new one. On the last step apply the same physical checks as for direct steps. Unlisted cells cannot interfere, since a complete old side already fills the bipyramid. Thus a real state satisfying the initial cells and signs admits the whole sequence. Forbid this joint premise as well. The proposal list need only suffice for contradiction.

### Checking the contradictions

For each row below, [the C++ checker](count_rup.cpp) starts with these clauses. For every proof addition it assumes the negation of each literal in that clause and propagates unit clauses until a contradiction is required. This is reverse unit propagation (RUP). Each verified addition is a consequence of the previous clauses. The final addition must be the empty clause. Retaining all derived clauses allows deletion hints to be omitted. The [reproduction guide](../REPRODUCE.md) gives the filenames and commands.

| Mode | Lower, upper | Routes of lengths 2 / 3 / 4 | Base clauses | RUP additions |
|---|---|---:|---:|---:|
| Uniform | ++ | 14 / 16 / 3 | 121926 | 1714 |
| Uniform | +− | 2 / 0 / 0 | 121895 | 810 |
| Uniform | −+ | 3 / 0 / 0 | 121896 | 799 |
| Uniform | −− | 14 / 17 / 3 | 121927 | 1771 |
| Two interior | ++ | 9 / 1 / 0 | 126719 | 767 |
| Two interior | +− | 2 / 0 / 0 | 126711 | 252 |
| Two interior | −+ | 2 / 0 / 0 | 126711 | 228 |
| Two interior | −− | 8 / 1 / 0 | 126718 | 667 |

All eight end in contradiction. No sufficiency of abstract sign constraints for realization is assumed.

## 4. Why the last step breaks the obstruction

In uniform mode the two cones are in one band. Their common link edge joins the two rings because each ring edge occurs in only one triangle of that band. The last step swaps the diagonal. The double-endpoint cells fix $M$, and the vertex sets of both sides are unchanged. Each endpoint of the removed diagonal loses a cross-ring neighbor and the inserted diagonal misses both. Two cycles would require two such neighbors again by §2. This is impossible.

In two-interior mode the last move may also use a polar face. In the identified link the degrees on the three rings are $4,6,4$ respectively, counting two ring neighbors and two neighbors per incident band. The diagonal exchange on a single physical side also exchanges a diagonal in this link, since both the old and the resulting mesh admit identification. The four affected vertices now have odd degree. Two cycles would force all degrees even again.

In either case a side is now acyclic, the test still holds and §1 costs at most six more moves. The first stage took at most four moves in uniform mode and at most three with two interior endpoints. This proves both local bounds.

## 5. Corollary and limit

By [the replay and placing arguments](../pairs.md), either goal lets us follow a smaller path. **Using the ten-point theorem**, the smaller state reaches a full regular triangulation and the lifted endpoint is regular. Thus any eleven-point state passing the local test for some pair lies in the component containing all full regular triangulations. If a pair lies on the same side of every plane through three other labels, every state passes and the graph of that particular point set is connected.

For arbitrary eleven-point sets we have no argument that every component contains a state with such a local pair. The refutations only cover the four band arrangements after the test has passed. They cannot establish universal eleven-point connectivity.
