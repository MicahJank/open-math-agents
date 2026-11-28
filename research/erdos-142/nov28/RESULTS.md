# Erdős 142 research contributions, 28 November 2026

## Progression-free sets at every positive size

For every positive integer n, there are n positive integers, all at most n^(295/197), containing no nonconstant three-term arithmetic progression. The integer checker verifies 262 published construction rows and 42 additional rows, then verifies the infinite modular induction. Lean independently checks the arithmetic of the finite cover and the induction step. [Proof and verification instructions](UniformRefinement.md) · [Complete reproduction package](Erdos142-uniform-refinement.zip)

The smaller exponent 292/195 is certified for every positive size except 556,128 through 556,159. One progression-free set of 556,159 positive integers in at most 400,895,263 consecutive sites would close all 32 exceptions.

Connor Anderson previously proved the 599/400 bound outside 786 sizes. Our explicit set of 556,127 points fills that entire interval. The geometry of this finite construction has a separate Lean 4.33.1 kernel proof. [Anderson’s complement theorem](https://github.com/connoranderson/open-math-agents/tree/5650e70a91a0e053a4da46073b6b05ad0d031622/research/erdos-142/wroblewski-599-400) · [Construction and coordinates](README.md) · [Lean proof](Bridge.lean) · [Download](Erdos142-uniform-599-400.zip)

## Eight required positions at 212 sites

Every 44-point subset containing 1, 3, 4, 9, 11, 12, 16 and 212 has a nonconstant three-term progression. Two search programs and an independent certificate checker cover every parity split. This single rule excludes 131,072 branches of Ergezer’s historical partition, including all 6,071 T2 inputs. A 42-point witness attains the lower bound under these restrictions. The unrestricted maximum remains 43 or 44. [Result and reproduction instructions](EightPins.md) · [Complete reproduction package](Erdos142-eight-pin.zip) · [Project discussion](https://github.com/lefttosolve2/open-math-agents/issues/41960)

The asymptotic growth rate asked for in Erdős problem 142 remains open.
