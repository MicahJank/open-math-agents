# Erdős 142. Tests for two staggered layers

Micah Jank, with Codex · 28 November 2026

**Follow-up.** The [complete three-grid exclusion](ThreeGridCeiling.md) shows that the identity and horizontal doubling maps give volume at most $13/80=0.1625$, throughout an open range of band separations. The single-grid calculations below also apply when the horizontal map kills every third-turn.

For the two height bands of width $9/32$ separated by $7/16$ of a turn, any admissible pair of planar footprints has combined area at most **$3/5$**. This gives a volume ceiling of **$27/160=0.16875$**. The leading-constant target from the signed planar polygon is $0.167694339958\ldots$. The single-grid bound alone leaves the numerical target within reach.

Two copies of the known polygon, independently translated, changed by invertible integer linear maps and trimmed by arbitrary measurable deletions, have volume **below 0.162610**. If the copies differ by a horizontal half-turn in the first coordinate and each is trimmed independently, the ceiling improves to **0.134418**. This last family cannot reach the existing coupled three-dimensional example at $0.152730029025\ldots$.

The finite ceiling is sharp with 25 horizontal sample points even when **every real height** in both open bands is tested. A piecewise-linear potential on 15 of those points gives the sharpness certificate. The asymptotic formula for $r_3(N)$ remains open.

Any two distinct translated fifth grids can simultaneously attain 15 occupied sites. On three grids separated by a third-turn that the horizontal map preserves, all 2,500 ways of reusing the displayed pattern by translations and band swaps fail. The follow-up tests all 15-site patterns and their independent orientations.

## Setting and benchmarks

Work on the torus of circumference one in every coordinate, with normalized area or volume. Put

$$
 I=(7/64,25/64),\qquad J=(35/64,53/64),\qquad
 U=(A\times I)\cup(B\times J).
$$

Write $s=|A|+|B|$. The volume of $U$ is $9s/32$. The certificate under test is a bounded measurable function $F$ and a constant $c>0$ satisfying, on every modular midpoint triple $X+Z=2Y$ in $U$,

$$
 F(X)+F(Z)-2F(Y)\ge c\bigl(d(\phi x,\phi z)^2+d_{\mathbb T}(t_X,t_Z)^2\bigr).
$$

Here $x,z$ are the horizontal endpoints and $d$ is the Euclidean product of circle distances. The identity and doubling of either or both horizontal coordinates are covered. More generally, the fifth-grid proof works for a fixed horizontal torus homomorphism $\phi$ that is injective on the fifth-torsion subgroup. The half-turn proof only needs the vertical term. The claims concern these certificates, with the inequalities holding for all triples in the indicated open-height set.

The limiting area of the signed planar polygon $P$ is $\rho=(17-6\sqrt2)/28$. Beating its contribution per coordinate in the shell construction requires $s>(32/9)\rho^{3/2}=0.596246542074\ldots$. Beating the reported three-dimensional example requires $s>0.543040103200\ldots$. The latter uses an outer half interval and a quarter interval. Its fixed-lower-section ceiling applies to its own geometry. This note uses the limiting polygon $P$ as a containing shape; any trimming needed for a bounded potential is permitted. [Published construction and transfer](https://arxiv.org/abs/2406.12290) · [Signed polygon](https://github.com/CubeJerry/open-math-agents/blob/50e0981c35948e12cbb9f77a06b22bf19d5eb27f/research/erdos142-20261128/round2/signed-six-width-continuation.md) · [Coupled example and ceiling](https://github.com/eilamc14/open-math-agents/blob/415efc94b8540ca5a627289220effe92b2768a44/research/erdos142/ThreeDimensionalBlock.md)

## A universal fifth-grid test

The footprints must be disjoint. At a shared horizontal point the four heights $7/40,15/40,23/40,31/40$ would all be present. They are four consecutive sites of a translated cyclic group of order five. Every one is a midpoint of two distinct others. At a point of maximum $F$ this contradicts the strictly positive vertical cost.

Fix an arbitrary horizontal translate of $H=(\tfrac15\mathbb Z/\mathbb Z)^2$. Label a site by its footprint, or leave it empty. A finite subset in which every point is a modular midpoint of two distinct points of that subset is impossible. Taking a point of maximum $F$ proves this because the horizontal map is injective on $H$. To test for this obstruction, repeatedly delete sites that have no such endpoint pair in the current set. A nonempty remainder is a certificate of impossibility. Choices made during deletion do not affect the remainder.

Three sets of heights make the enumeration small. The first uses the four heights above, corresponding to the indices $0,1$ for $A$ and $2,3$ for $B$ on the translated fifth grid. On the sixteenth grid the indices are $2,\ldots,6$ and $9,\ldots,13$. On the eightieth grid they are $9,\ldots,31$ and $44,\ldots,66$. All these heights are strictly interior. The earlier two samples are subsets of the last.

All 32 colour assignments on a full horizontal affine line of five points already have a midpoint obstruction on the first sample. The program then enumerates each horizontal support of the specified size that contains no full line. The affine group of the horizontal plane has 12,000 elements. It preserves all midpoint equations. Swapping the colours also preserves each finite test by reflecting its height set. For the eightieth grid, the reflection is $j\mapsto 75-j$ modulo 80.

| Occupied columns | Supports without a full line | Affine support orbits | Colourings after the line tests | Colourings still possible after all heights sampled |
|---:|---:|---:|---:|---:|
| 16 | 28,375 | 6 | 295 | 0 |
| 15 | 252,600 | 26 | 2,539 | 33 |
| 14 | 961,500 | 92 | 15,974 | 3,185 |

The final two columns count colourings of the chosen representatives with one colour fixed. Further stabilizers can identify multiple entries. For the 16-column row, five colourings pass the entire fifth-height test and the sixteenth-height test eliminates all five. The separate Python audit regenerates that row from scratch by enumerating nine-point complements and deleting points in parallel rounds.

Every translate of $H$ therefore has at most 15 occupied sites. Larger supports would contain a 16-site restriction. Integration over the normalized quotient gives $25s\le 15$. If $p$ is the fraction of translates with 15 occupied sites, the other translates have at most 14. Thus

$$
 p\ge 25s-14.
$$

An improvement over the planar leading constant requires **more than 90.6163%** of all translates to have 15 occupied sites. The exact lower threshold for $p$ is $25(32/9)\rho^{3/2}-14$.

## What happens to the signed polygon

Let $\mathcal M_k$ be the family of masks of a **single** colour that occur in the surviving $k$-site patterns after all affine images and both colour choices are restored. The two family sizes are 239,000 for $k=15$ and 1,316,100 for $k=14$. Every genuinely admissible $k$-site configuration must occur among the survivors.

For a fixed copy of $P$, let $q_k$ be the fraction of fifth-grid translates on which the complete mask of $P$ is in $\mathcal M_k$. Exact rational cell enclosures give

$$
 q_{15}\le1292/16384,\qquad q_{14}\le15161/16384.
$$

Both bounds are invariant under translating $P$ or applying an invertible integer linear change of coordinates. Such a map preserves Haar measure and sends $H$ bijectively to itself. The finite mask families include all affine relabelings.

If $A=P$, a 15-column configuration can be reduced to 14 by deleting a site of the other colour. Both colours occur since a single-colour 15-column survivor never appears in the enumeration. Therefore $25s\le13+q_{14}+q_{15}$. This also holds if the first footprint agrees with $P$ up to a null set, under the stated pointwise certificate assumption.

If $A\subseteq P$, write $a=|A|$. The proportion of translates where the footprint mask differs from that of $P$ is at most $25(\rho-a)$, by its expected number of deleted sites. Hence

$$
25s-14\le p\le q_{15}+25(\rho-a).
$$

At the leading-constant target, a cropped first footprint must lose more than $0.03309224$ in area, and the second footprint must have area greater than **0.32524169**. A horizontal slice makes the second footprint an admissible planar block in its own right. It would already improve the cited planar benchmark.

If the second footprint has area at most $\rho$, then $\rho-a\le2\rho-s$. If both footprints are cropped copies of $P$, apply the same mask inequality separately to each and average. These arguments yield the following strict, upward-rounded volume bounds.

| Footprint restrictions | Certified volume upper bound |
|---|---:|
| One complete signed polygon, any other footprint | 0.157548 |
| One cropped copy, other footprint of area at most $\rho$ | 0.164721 |
| Two independently transformed and cropped copies | 0.162610 |
| Two copies separated by the first-coordinate half-turn, independently cropped | 0.134418 |

The enclosure checker divides a fundamental fifth-grid square into $128^2$ cells. The complete torus mesh has $640^2$ cells. Each polygon edge is enclosed over the entire primary-coordinate interval using rational interval arithmetic, including an integer-square-root enclosure of $\sqrt2$. At most $1292$ fundamental cells can produce a 15-site side mask, allowing every undecided site in each cell either membership. Boundary lines have area zero. The checker uses the factor $1/2$ in the signed polygon's upper-arc trim. [Polygon definition and attribution](https://github.com/eilamc14/open-math-agents/blob/415efc94b8540ca5a627289220effe92b2768a44/research/erdos142/WeightedTorusShell.md)

## Convex planar footprints

Any footprint which is a single Euclidean convex polygon in the unit square has area at most $1/4$. Restrict its potential to a horizontal slice at a fixed height. On each primitive rational circle, a subset of length $b>1/2$ intersects its reflection about every one of its points in length at least $2b-1$. In these intersections one can choose endpoints with projected distance uniformly bounded below. Indeed the horizontal map has finite kernel, and the preimage of a sufficiently small neighbourhood of zero under the endpoint-difference map on that circle has arbitrarily small measure. At a point near the supremum of the potential on the circle, the uniform positive midpoint gain is impossible.

If the interiors of the planar polygon and a nontrivial translate by the lattice $(1/2)\mathbb Z^2$ intersect in the plane, its convexity and openness give a line segment of length strictly greater than half a primitive rational period in the polygon. The circle argument rules this out. Hence the interiors of all translates in this lattice are disjoint, and the polygon has area at most the fundamental area $1/4$. Polygon boundaries have zero area. Two such footprints have volume at most $9/64=0.140625$ in the staggered layout. This supplies a quick preliminary test before searching polygon parameters.

## The rejected half-turn candidate

The two uncut footprints $P$ and $P+\tau$, with $\tau=(1/2,0)$, are disjoint and have combined area $2\rho=0.60819418755\ldots$. Disjointness follows by aligning the lower and upper primary sections of the signed polygon. The positive upper arc begins at the right end of the lower arc, and the negative upper arc ends at or below its left end. The apparent volume $0.17105461524\ldots$ exceeds the target.

Here is the obstruction. Put $v=(1/4,0)$. Four points $x+jv$, $0\le j<4$, cannot have consecutive footprint labels $A,A,B,B$. At any height in $I$, average the two potential values in columns 0 and 1. At any height in $J$, average them in columns 2 and 3. Call the resulting vertical function $g$. For a vertical midpoint triple, select the lower or upper column index within the midpoint's pair. If the endpoint labels agree, use the same choice in both endpoint pairs. If they differ, use the opposite choice in both. The horizontal index sum equals twice the midpoint index modulo four in both cases. Averaging retains the positive vertical cost in $g$. The four-height order-five obstruction above is then a contradiction.

For any $A\subseteq P$ and $B\subseteq P+\tau$, put $E=A\cap(B-\tau)$. The four translates $E+jv$ are pairwise disjoint. An overlap at difference $v$ or $3v$ gives the forbidden pattern. An overlap at difference $2v$ contradicts disjointness of $A,B$. Also $s\le\rho+|E|$. Using the outer cell enclosure for $P$, the four translates of $P$ together cover at most $284804/409600$ of the torus. It follows that

$$
 |U|\le(9/32)\bigl(\rho+284804/(4\cdot409600)\bigr)<0.134418.
$$

The same four-position argument gives $s\le1/2$ for an exact pair $A,A+\tau$ of arbitrary shape, for any nonzero horizontal half-turn $\tau$ and any quarter-turn root $v$ with $2v=\tau$.

## Sharpness on one grid and a continuous example

The file `fifteen-columns.json` lists nine columns of colour $A$, six of colour $B$, and integer knot values of a potential $g_p$ on each closed height band. Heights are measured in units of $1/64$, and each function is linearly interpolated between its 19 knots. Verification uses integer arithmetic.

Each function has nonnegative second differences. For every horizontal triple with distinct endpoints, every vertical carry which occurs for the original **open** intervals is tested. In each linearity region the possible pair of endpoint heights forms a rectangle intersected by a strip whose boundary has the form $t_x+t_z=2k+64j$ in knot units. Every vertex has integer endpoint heights. A midpoint can fall halfway between knots, in which case its doubled potential is the sum of the two adjacent entries. An affine function achieves its minimum at a vertex. All 9,347 endpoint-knot checks give a cross-column gap of at least 960. A carry that only touches a boundary and cannot occur in the open intervals is omitted.

Adding $2t^2$ to $g_p(64t)$, for physical height $t$, supplies strict vertical curvature on a single column. Every same-column vertical midpoint is ordinary because its band has width less than $1/2$. Across columns the gap of 960 absorbs the bounded quadratic correction. This certifies all real vertical heights on those 15 horizontal sites. It also proves that tests confined to one translate of the 25 horizontal sites cannot lower its occupancy ceiling below 15.

For an explicit pair of disjoint **continuous polygonal sets**, thicken each listed horizontal site $p/5$ to an open square of side $1/10$, centered there modulo one. A midpoint triple of actual points induces a midpoint triple of their square centers. Indeed the errors in each coordinate of $x+z-2y$ have magnitude strictly below $1/5$, and the center discrepancy is an integer multiple of $1/5$. The local square offsets $u_x,u_y,u_z$ then obey the ordinary midpoint equation. Use

$$
 F(x,t)=g_p(64t)+2t^2+2\lVert u_x\rVert_2^2.
$$

For equal centers the quadratic terms supply the squared distance. For distinct centers the gap of 960 dominates the correction and the squared torus distance. The resulting volume is $27/640=0.0421875$. Its purpose is to validate all continuous midpoint cases for the sharp finite pattern. The larger three-dimensional benchmark remains $0.152730029025\ldots$ in the cited work.

## Two and three translated grids

For any **two** prescribed, distinct fifth-grid cosets, one can realize 15 occupied sites on each with a common potential for every real height. Translate the first coset to $H$ and write the second as $r+H$. The two endpoints of any midpoint triple must lie in the same coset. If they were in different cosets, the middle point would belong to one of those two and the equation in the quotient would make them equal. If $2r\notin H$, the middle point must also belong to the same coset, so put the certified pattern independently on both. If $2r\in H$, choose $h\in H$ with $2h=2r$, possible since $H$ has odd order. Then $\tau=r-h$ has order two. Copy the pattern from $H$ to $\tau+H$ and pull the potential back from $H$ along the projection that forgets $\tau$. Every midpoint triple projects to a midpoint triple. Its endpoints lie in one coset, so their horizontal difference and vertical separation are preserved. This proves the simultaneous assertion on the specified grids.

Now choose a nonzero horizontal shift $\delta$ of order three with $\phi(\delta)\ne0$. The 75-site group $H+\langle\delta\rangle$ consists of three fifth grids. Proving that these 75 sites cannot contain 45 occupied sites for *any* configuration would give, by averaging all translations of this group,

$$
 |U|\le (9/32)(44/75)=33/200=0.165.
$$

The [complete test](ThreeGridCeiling.md) now proves this 44-site ceiling. The argument here gives the earlier restricted exclusion. Use the 15-site pattern in `fifteen-columns.json` on each grid. Allow independent translations by $H$ and allow either band assignment on every grid. A common translation and a simultaneous band interchange normalize the first copy. Each other copy then has 25 shifts and two band choices, giving 2,500 ordered cases.

The four sample heights from the fifth-grid test suffice to exclude all 2,500. In each case they give 90 points in the product of the three-grid group with the translated vertical fifth grid. Delete any point with no distinct endpoints having it as a midpoint. At least **87 of the 90 points** remain in every case. A maximum of the potential on the remainder contradicts the midpoint inequality. The horizontal map is injective on this group because its restrictions to $H$ and to $\langle\delta\rangle$ are injective, with coprime image orders. The check uses exact modular arithmetic. It does not assume other candidate patterns have this orientation or these colours.

The condition on $\delta$ matters. If $\phi(\delta)=0$, put the same pattern on each of the three grids and pull its potential back from $H$. The projection preserves all measured horizontal differences and all heights, so this really is a 45-site example on the sampled horizontal group, valid at all real heights. The verifier recovers these identical copies as the only case surviving the four sampled heights among the 2,500 choices for this metric. The usual identity and horizontal doubling maps preserve every nonzero third-turn.

## Reproduction

Use a C++20 compiler and Python 3. The polygon enclosure alone uses NumPy. The scripts run locally without network access.

```sh
c++ -O3 -std=c++20 -Wall -Wextra -pedantic check_grids.cpp -o check_grids
./check_grids tables
python3 audit_ceiling.py
python3 verify_height.py
python3 verify_three_grids.py
python3 verify_polygon.py tables
```

The finite and geometric conclusions are computer-assisted mathematical results with replayable integer or rational checks. The [full 75-site test and its verifier](ThreeGridCeiling.md) settle the question for arbitrary maximizing patterns and orientations.
