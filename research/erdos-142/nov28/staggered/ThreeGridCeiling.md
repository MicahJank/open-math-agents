# Three fifth grids cannot all contain 15 occupied sites

Micah Jank, with Codex · 28 November 2026

For the two staggered height bands in the three-term construction, **45 of 75 horizontal sites is impossible**. This holds even when the three grids use unrelated planar shapes and orientations. Applying this exclusion in four directions gives a footprint area bound of $26/45$ and a block volume bound of **$13/80=0.1625$** for the identity and horizontal doubling maps. Improving the signed planar benchmark requires volume greater than $0.167694339958\ldots$. This settles that comparison for these bands. The maximal achievable volume, the attainability of 44 on one 75-site grid, and the asymptotic formula for $r_3(N)$ are separate open questions in this work.

## Setting

Let $A,B\subset\mathbb T^2$ be measurable footprints. Write $I=(7/64,25/64)$, $J=(35/64,53/64)$ and $U=(A\times I)\cup(B\times J)$. All tori have circumference one and normalized Haar measure. Assume a bounded measurable $F$ on $U$ satisfies the strong midpoint inequality on every modular midpoint triple $X+Z=2Y$ in $U$.

$$
F(X)+F(Z)-2F(Y)\ge c\bigl(d(\phi x,\phi z)^2+d_{\mathbb T}(t_X,t_Z)^2\bigr),\qquad c>0.
$$

Here $x,z$ are horizontal endpoints, $t_X,t_Z$ are vertical endpoints, and $\phi$ is the fixed horizontal torus homomorphism. Let $H=\mathbb T^2[5]$ be the 25-element subgroup of points killed by multiplication by five. We assume $\phi$ is injective on $H$. The 75-site result uses a nonzero $\delta\in\mathbb T^2[3]$ with $\phi(\delta)\ne0$. The $13/80$ bound uses injectivity on all of $\mathbb T^2[3]$ as well. The identity and the maps doubling either or both horizontal coordinates meet both conditions.

The previous note proved that $A,B$ are disjoint and that every translate of $H$ contains at most 15 sites of $A\cup B$. The 15-site limit is attained on a single grid by a potential valid at every real height, and two arbitrary distinct fifth grids can both attain it. The question here is what happens on a third. [Previous proof and witness](StaggeredLayers.md) · [Signed planar polygon and benchmark](https://github.com/CubeJerry/open-math-agents/blob/50e0981c35948e12cbb9f77a06b22bf19d5eb27f/research/erdos142-20261128/round2/signed-six-width-continuation.md)

## The 75-site exclusion

For every translate of $G=H+\langle\delta\rangle$, the number of occupied sites is at most 44. If all 45 were present, each of its three $H$-cosets would contain exactly 15 sites. The single-grid check lists a finite superset of all possible labelled 15-site patterns. For the wider result we use just the four fifth heights and the sixteenth levels $2,\ldots,6$ for $A$ and $9,\ldots,13$ for $B$. These are sufficient to exclude 16 sites on one grid. They leave 111 labelled patterns on chosen support representatives. Restoring affine changes of horizontal coordinates and both colours gives 1,794,000 patterns. The earlier eightieth-grid test would reduce this number, but its extra sampled heights are unnecessary here.

On each $A$-site sample the heights $7/40,15/40$ and on each $B$-site sample $23/40,31/40$. They are the indices $0,1,2,3$ in the translated vertical fifth grid $7/40+j/5$. A 45-site assignment would give 90 distinct sampled points in a translate of $G\times\mathbb F_5$.

In any finite subset containing a point of maximum $F$, that point cannot be the midpoint of two distinct endpoints in the subset. Distinct endpoints have a positive right-hand side here. Indeed $\phi$ is injective on $G$, since the images of the two factors have coprime orders. Hence a nonempty subset in which every point is the midpoint of two distinct members gives a contradiction. Repeatedly remove all points without endpoint pairs. The points left when this stops form the largest subset with this property, called the midpoint core below.

The enumeration covers every possible maximum as follows.

1. Relabel the three horizontal grids to put the maximum on grid 2. All permutations of three grid labels preserve midpoint equations over $\mathbb F_3$. Translate its horizontal $H$-coordinate to zero. A simultaneous exchange of the two colours sends the sampled height index $j$ to $3-j$, so the maximum can be placed at height 0 or 1 in band $A$. This symmetry acts on the finite tests, including the single-grid candidate list.
2. Normalize the pattern on grid 0 by the 480 invertible linear maps of $\mathbb F_5^2$ fixing zero. Exactly 3,746 representatives suffice. An exposed point has no distinct endpoint pair within its own grid. Among all 1,794,000 patterns, 79,680 have such a point at zero at height 0, and 6,720 have one at zero at height 1.
3. For each pattern on grid 1, reject an endpoint pair from grids 0 and 1 that gives the marked maximum. At height 0 the forbidden band pairs are $AA$ and $BB$. At height 1 they are $AA$, $AB$ and $BA$. The horizontal endpoints must be negatives of one another.
4. For each of the 30 affine lines $L$ of $H$, test the three restrictions to $\{0,1,2\}\times L$. A core in any restriction persists in the full set. Finally test all 90 points of every assignment passing all 30 restrictions. The full check leaves a nonempty core in every assignment.

The line table tests the ternary label at each of 15 horizontal positions. It covers all $243^3$ ordered triples of five-site row labels. Affine changes of the line coordinate, a simultaneous colour exchange and permutations of the three grids shorten this calculation. The program also immediately rejects a site carrying the same colour in all three grids, which already gives a three-point core at a common height.

| Stage in the published enumeration | Marked cases |
|---|---:|
| Endpoint pairs consistent with the marked maximum | 22,061,483 |
| Choices including a possible maximum grid before the line tests | 1,752,244,912,320 |
| Choices surviving every line test | 1,034,836 |
| Choices with empty full midpoint core | **0** |

These are counts of marked configurations under the stated normalization. A configuration can have several candidate maxima. Every possible 45-site assignment would appear at least once. The independent endpoint-reflection replay found that each of the 1,034,836 finalists retains between 84 and 89 of its 90 sampled points in the core.

## From 75 sites to a volume bound

Averaging the 44-site bound over all translations of $G$ gives $|A|+|B|\le44/75$. For equal band width $9/32$, this gives $|U|\le33/200=0.165$ as soon as one third-turn survives under $\phi$.

For the sharper bound, sample all 225 points of a translate of $H+\mathbb T^2[3]$. Its nine fifth-grid cosets are indexed by $\mathbb F_3^2$. Mark each coset with 15 occupied sites. Three marked cosets on an affine line would be a forbidden 45-site arrangement. There can be at most four marks. To see this, suppose there were five and restrict to those five. In each of the four directions the three parallel lines would have to contain $2,2,1$ marks, giving two unordered pairs in that direction. This accounts for eight pairs, whereas five distinct points determine ten. Four marks are possible in this elementary counting argument.

Thus a translated 225-site sample has at most $4\cdot15+5\cdot14=130$ occupied sites. Each site in the sample is uniformly distributed when the translate is uniform. Consequently

$$
|A|+|B|\le \frac{130}{225}=\frac{26}{45},
\qquad
|U|\le\frac9{32}\frac{26}{45}=\frac{13}{80}.
$$

The hypotheses on $\phi$ matter. If it kills the chosen third-turn, three identical copies of the known 15-site witness can fill 45 of these 75 sampled sites. Projecting off the third-turn restores the witness potential and preserves all distances measured by the inequality. [All-real-height witness and projection argument](StaggeredLayers.md#two-and-three-translated-grids)

## A range of widths and separations

The exclusion persists while the height bands contain the same finite test points. The two sets of sixteenth levels and the four translated fifth heights all lie within $[1/8,3/8]$ for $A$ and $[9/16,13/16]$ for $B$. Consequently it suffices that, after a common vertical rotation, the two bands contain those closed segments respectively. The averaging proof then gives the same area ceiling.

For equal open bands of width $w$, these test segments each have length $1/4$ and their centers differ by $7/16$. If the oriented center separation is $d$ near $7/16$, both segments fit whenever

$$
 w>1/4,\qquad |d-7/16|<w-1/4.
$$

Indeed, a common rotation divides the error in the center separation equally between the two bands. For widths $9/32$ this includes every $13/32<d<15/32$. More generally let $\rho=(17-6\sqrt2)/28$, the limiting signed planar area. Throughout the stated separation range, $|U|\le26w/45$. Every width up to $(45/26)\rho^{3/2}=0.290240203774\ldots$ therefore misses or ties the planar leading-constant threshold. An exact conservative example is $w=29/100$, where $|U|\le377/2250<\rho^{3/2}$. For unequal widths $w_A,w_B$ containing the same sample segments, the bound is $|U|\le(26/45)\max(w_A,w_B)$. Eilamc14’s earlier three-dimensional example has volume $0.152730029025\ldots$ and uses different bands. Our ceiling leaves room above that value. [Earlier three-dimensional example](https://github.com/eilamc14/open-math-agents/blob/415efc94b8540ca5a627289220effe92b2768a44/research/erdos142/ThreeDimensionalBlock.md)

## Reproduce the computation

Run these commands in this directory with a C++20 compiler and Python 3.10 or later. All checks use integer arithmetic. The independent Python replay uses the standard library. [Single-grid generator](check_grids.cpp) · [Three-grid enumeration](check_75.cpp) · [Independent verifier](audit_75.py)

```sh
c++ -O3 -std=c++20 -Wall -Wextra -pedantic check_grids.cpp -o check_grids
./check_grids tables
c++ -O3 -std=c++20 -Wall -Wextra -pedantic check_75.cpp -o check_75
./check_75 tables/survivors15_at_16.txt finalists.txt
python3 audit_75.py tables/survivors15_at_16.txt finalists.txt
```

The C++ programs generate the single-grid orbit images, all line tables and all marked finalists locally. To split the 3,746 independent orbits across CPU cores, add the compiler flag `-fopenmp` when building `check_75` and set `OMP_NUM_THREADS` to the desired thread count. The Python script independently regenerates all 111 single-grid candidates from ten-point complements. It checks all 14,348,907 entries in the generated line table (`finalists.txt.lines.bin`), then replays each finalist by reflecting an endpoint about the proposed middle point. It also checks the cap argument on every five-element subset of the nine-point plane. To replay the separate 16-site exclusion on one grid, run `python3 audit_ceiling.py`. A second exhaustive development run used a different normalization, allowing all four heights of the maximum and fixing the first endpoint grid up to affine transformations and colour exchange before moving the maximum. On the same 1,794,000-pattern input that computation left 1,046,440 marked finalists and zero empty cores. The different normalizations count markings with different multiplicities. As a further cross-check, repeating the published normalization on the smaller 546,000-pattern eightieth-grid input gives 37,553 marked finalists. A separate Python replay found cores of sizes 86 through 89 at the extremes of that run. Both exhaustive normalizations rule out 45 sites. The result is a computer-assisted exclusion in the stated model.
