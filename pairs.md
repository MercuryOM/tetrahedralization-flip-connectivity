# Moving the star of one endpoint

MercuryOM · Shared geometric lemmas

The [prescribed-edge family](prism/proof.md) and the [eleven-point reduction](eleven/proof.md) use these lemmas. They apply to the [full geometric model](README.md) at any size. A star here means its incident tetrahedra together with their faces. The link consists of the faces opposite the vertex and their subfaces.

## 1. A local test and a transfer

Fix two labels $p,q$ and a triangulation. A $p$-only cell contains $p$ and omits $q$. Say the **local same-side test** passes if for every $p$-only cell $pABC$,

$$
[p,A,B,C]\,[q,A,B,C]>0,
$$

and the symmetric condition holds for every $q$-only cell. Brackets are oriented homogeneous determinants. Equivalently, in each cell containing exactly one endpoint, replacing it by the other preserves orientation. This forces $pq$ to be an edge. Otherwise the open segment first leaves the star of $p$ across an opposite face separating the endpoints.

Direct each adjacency of $p$-only cells across $pAB$ toward the side containing $q$. Define the other directed graph symmetrically. Suppose the first graph has no directed cycle. Select a sink $pABC$. Relative to this cell $q$ has a positive coordinate at $p$ and at least one negative coordinate because all points are used. The visible faces, opposite the negative coordinates, contain $p$ and cannot lie on the hull. Each neighbor there contains $q$, or there would be an outgoing arc.

If there are $s$ visible faces, we now have the complete circuit side given by omitting $q$ and each of the $s$ negative positions. For $s=1,2$ flip to the other side by [the circuit rule](ten/proof.md). The new cells are $qABC$ and cells containing both endpoints. The only changed edge is incident to $p$ or $q$, as follows from the two-element sign class. The remaining $p$-only graph is induced on the unprocessed cells and all their tests still hold. For $s=3$, $p$ lies inside $qABC$ and the four cells already form its whole star. Stop without removing $p$.

An interior $p$ cannot run out of $p$-only cells, since a sphere cannot have all triangles incident to one vertex. It ends with four neighbors in at most the initial number of $p$-only cells minus one flips. A hull $p$ cannot have $s=3$. It ends with every incident cell containing $q$, at cost at most the initial number of $p$-only cells. These statements include zero-cost goals. The transfer itself needs only the test on the chosen side.

## 2. What cycles cost

Point the vertical axis from $p$ to $q$. Project the other labels perpendicular to that axis and take their azimuths about it. No zero vector or collinear pair occurs. Orient an edge $ab$ off the axis by $[p,q,a,b]>0$, choosing positive azimuth accordingly. The angle increases along its short arc by less than $\pi$.

Intersect the star at $p$ with a small sphere of directions. This gives a triangulated sphere at an interior point or a disk at a hull point. A simple directed cycle of $p$-only cells can be drawn as a simple closed dual curve, crossing one link edge at each transition. All crossed edges are oriented consistently across the curve. Indeed the sign for $ab$ tests the side of the plane $pab$ containing $q$, which is the side toward which the dual arc travels. At $q$ the convention reverses uniformly.

**Separation of poles.** A disk bounded by this curve, missing both axial directions and the boundary of the link, is impossible. It contains vertices, for each crossed edge has one endpoint inside. None of them is adjacent in the link to the direction of $q$, since such an edge cannot be crossed by the curve. At every enclosed vertex the neighbors surround it in its tangent plane. Thus edges go both in and out, by the two sides of the plane through that vertex and the axis. All edges across the cut point the same way. Following outgoing edges, or incoming ones backwards, we can stay inside and find a directed primal cycle. Its azimuth winds nontrivially, impossible in a disk where azimuth is continuous as a circle-valued function and every loop contracts.

For a hull edge $pq$, the direction of $q$ is on the boundary and the opposite pole is outside, so neither directed graph has a cycle. For an interior edge, $q$ is in the link interior at $p$. If $p$ is interior, the direction opposite $q$ is strictly inside a triangle by general position. This triangle is a source since the direction to $q$ is opposite a strictly positive combination of its rays. The curve cannot visit it. For a hull $p$ the opposite pole lies outside the disk. The preceding argument now forces separation of the two poles, with the positive pole inside the curve in the disk case.

Let $M$ be the vertices of the link of the edge $pq$. For an interior edge they form a circle winding around the axis, with at least three vertices. On each side of the dual curve record successively the endpoint of every crossed edge on that side. Consecutive entries agree or are joined by an edge in the intervening triangle. Each of the two walks has the winding of the curve. Indeed one can push the curve onto that walk inside the visited triangles, which avoid the poles. Each walk thus needs at least three distinct vertices and three steps. At each triangle exactly one walk takes a step. The cycle uses **at least six triangles**. The far walk, on the side away from $q$, uses no vertex of $M$, since each is joined to $q$ by an uncrossed edge.

## 3. Why the two sets of extra vertices are disjoint

Denote the neighbors of $p$ outside $M\cup\{q\}$ by $L$ and those of $q$ outside $M\cup\{p\}$ by $U$. Use the same upward coordinate at both ends. At fixed azimuth normalize a direction to horizontal length one. Its vertical coordinate is its slope. The triangles of the link at $p$ containing $q$ fill the interval from the polygonal chain of $M$ upward to the pole at each azimuth. At $q$ they fill from the lower pole up to its own chain of $M$. This follows by taking positive combinations of the two successive rays of $M$ and the axial ray. For a boundary edge the same description holds over the angular sector of the link path. Its two boundary rays come from hull facets, so all other azimuths are strictly inside the sector.

In the chart from $p$, vertices of $L$ lie strictly below the chain. We show that vertices of $U$ still lie strictly above it when measured from $p$. Starting at $q$, follow the meridian from the chain up to such a vertex. There are no gaps because the direction domain is a convex cone intersected with a vertical line at fixed horizontal vector. Every traversed triangle above the chain is from a $q$-only cell.

Move the observation point along the axis from $q$ to $p$. On any crossed edge the two coefficients giving the fixed horizontal vector are independent of this motion. For each triangle the lower and upper intersections cannot exchange order. Coincidence would give a dependence of its three rays, whereas the cell determinant is affine in the observation point and has the same nonzero sign at both ends. An unbounded interval keeps its infinite end, since a positive combination with zero horizontal part keeps its vertical sign by the same determinant condition. The final segment ending at the vertex also keeps positive length, since no other vertex has its azimuth and the vertex cannot cross the opposite edge. Thus this chain of intervals still rises from the chain of $M$ measured at $p$. This proves $L\cap U=\varnothing$ without requiring the hull to survive identification of endpoints.

If both directed graphs have cycles, $M,L,U$ therefore contain three disjoint sets each winding around the axis in projection. Each contains three labels whose projected open triangle contains the origin by planar Carathéodory and noncollinearity of pairs with the origin. In particular **a plane through the axis with no other point on it and at most two on one open side precludes two cycles**. At least one side then admits §1.

## 4. Replaying a smaller path

An interior point with four neighbors subdivides their tetrahedron into its four cones. Indeed its link is a tetrahedral sphere and its directions surround the point. Suppress it only to reason on a smaller set. In each smaller state there is a unique containing cell by general position. Reinsert the point by coning its faces.

A smaller flip whose bipyramid misses the point works unchanged. Otherwise the two reinserted local states are full regular triangulations of the six labels of this bipyramid. For each original five-point side choose heights strictly realizing it by choosing the sign of its single circuit relation. Give the inserted point height just below the supporting plane of its containing cell. At equality it is strictly above all other lower cell planes. A sufficiently small decrease keeps these inequalities and subdivides just that cell into the cones, as seen by pivoting its plane about each face. This argument also proves that repeated such insertions preserve regularity.

By [regular connectivity, §2.1](ten/proof.md), interpolate generically between the local full liftings. Every flip uses all six points and fixes the boundary, so the rest of the mesh stays put. Prescribed edges avoiding the inserted label and present throughout the smaller path survive. Within a changed bipyramid every old edge common to its two decompositions is on its boundary. This proves the replay claim. A full regular smaller endpoint extends to a full regular one by the same insertion.

For a hull endpoint whose incident cells all contain the other endpoint, a positive planar section of its star is a triangulated convex polygon with all triangles incident to one center. All other vertices lie on the boundary since their links are paths. The center may be on the boundary. Height one there and zero elsewhere gives a strictly concave upper lifting, since each opposite boundary edge supports the polygon and all other boundary labels lie strictly on the interior side. The [radial argument, §2.2](ten/proof.md) now gives placing form. The smaller path replays inside the smaller hull with the visible cones fixed by §2.1 there. These further flips are separate from the cost of §1.
