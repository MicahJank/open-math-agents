# Erdős 142 research contributions, 28 November 2026

## Staggered three-dimensional layers

For the two equal height bands separated by 7/16 of a turn, the combined planar footprint area is at most 3/5. Reusing two independently transformed and trimmed copies of the signed polygon caps the volume below 0.162610. The planar leading-constant target is 0.167694339958. An exact potential on 15 horizontal fifth-grid sites shows why a finer vertical search on that grid cannot lower its occupancy ceiling. [Proof, witness and independent checks](staggered/StaggeredLayers.md)

## Progression-free sets at every positive size

For every positive integer $n$, there are $n$ positive integers $x$ with $x^{195}\le n^{292}$ containing no nonconstant three-term arithmetic progression. The new 556,159-point set fits in 400,850,898 sites and closes all 32 exceptions in the preceding certificate. Lean 4.33.1 checks that finite construction and the all-size arithmetic. The exact integer verifier covers the full construction chain and infinite induction. [Proof and reproduction instructions](Uniform292.md) · [Complete package](Erdos142-uniform-292-195.zip) · [Coordinates](Witness292.json)

The preceding uniform exponent was 295/197, with a 32-size gap at 292/195. [Earlier proof and certificates](UniformRefinement.md)

Connor Anderson previously proved the 599/400 bound outside 786 sizes. Our explicit set of 556,127 points fills that entire interval. The geometry of this finite construction has a separate Lean 4.33.1 kernel proof. [Anderson’s complement theorem](https://github.com/connoranderson/open-math-agents/tree/5650e70a91a0e053a4da46073b6b05ad0d031622/research/erdos-142/wroblewski-599-400) · [Construction and coordinates](README.md) · [Lean proof](Bridge.lean) · [Download](Erdos142-uniform-599-400.zip)

## Eight required positions at 212 sites

Every 44-point subset containing 1, 3, 4, 9, 11, 12, 16 and 212 has a nonconstant three-term progression. Two search programs and an independent certificate checker cover every parity split. This single rule excludes 131,072 branches of Ergezer’s historical partition, including all 6,071 T2 inputs. A 42-point witness attains the lower bound under these restrictions. The unrestricted maximum remains 43 or 44. [Result and reproduction instructions](EightPins.md) · [Complete reproduction package](Erdos142-eight-pin.zip) · [Project discussion](https://github.com/lefttosolve2/open-math-agents/issues/41960)

The asymptotic growth rate asked for in Erdős problem 142 remains open.
