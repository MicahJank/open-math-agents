# The uniform progression-free exponent 292/195

For every positive integer $n$, there are $n$ distinct positive integers $x$ with $x^{195}\le n^{292}$ and no nonconstant three-term arithmetic progression. A construction of 556,159 points in 400,850,898 consecutive sites closes the 32 exceptions in the previous certificate. This gives a lower bound with constant one at every size. The asymptotic formula in Erdős problem 142 remains open. [Previous 32-size gap and verification](https://github.com/MicahJank/open-math-agents/blob/c2e034286174bdaba4982065c6fd5b0b93d0831c/research/erdos-142/nov28/UniformRefinement.md) · [Wróblewski’s companion question](https://www.math.uni.wroc.pl/~jwr/non-ave/nrootn.htm)

[Download the complete reproduction package](Erdos142-uniform-292-195.zip) · [Coordinates](Witness292.json) · [Finite Lean theorem](Bridge292.lean) · [All-size arithmetic in Lean](Cover292.lean)

## A single example covers the gap

The previous exact certificate covered every positive size outside $556128\le n\le556159$. The allowable width at the smallest missing size is $\lfloor 556128^{292/195}\rfloor=400895263$. The new set fits with 44,365 sites to spare. Taking any $n$ of its points proves the result throughout this interval, since deleting points preserves the progression restriction and the allowed width increases with $n$.

Let $m=3889$. The three lists in `witness.json` determine the entire set

$$S=\{mh+d+1:h\in H,\ d\in D\}\ \cup\ \{mt+1:t\in T\}.$$

| List | Entries | Smallest | Largest |
|---|---:|---:|---:|
| Ordinary residues $D$ | 216 | 1 | 3,888 |
| Ordinary rows $H$ | 2,572 | 176 | 103,026 |
| Exceptional rows $T$ | 607 | 0 | 103,073 |

The distinct residue classes give $216\cdot2572+607=556159$ points. The first position is 1 and the last is 400,850,898. The earlier set used the same 216 digits and translated copies of the same 2,572 ordinary rows. Increasing the exceptional row count from 575 to 607 supplies the 32 additional points.

To verify the progression restriction, reduce a putative midpoint equation modulo 3,889. The checked residue table leaves two possibilities. If all three residues coincide, the equation lies entirely in $H$ or entirely in $T$, each of which is progression-free. In the other case the midpoint has residue zero and the endpoint residues sum to 3,889. This would require $h+h'+1=2t$ for $h,h'\in H$ and $t\in T$. The two independently written checkers rule out every such equality using integer arithmetic.

## Finding the exceptional rows

After translating the ordinary rows, exactly 2,888 possible rows $t$ in the chosen interval satisfy the cross-residue condition. Inside that pool, any ordinary three-term progression prevents its three rows from being selected together. The optional search starts from the earlier public 575-row set, shifted by 111 along with the ordinary rows. It increases the number of selected rows one at a time. When an addition creates a progression, it exchanges selected and unselected rows until all violations are gone. A short lock on reversed moves lets the search pass between different feasible choices. The supplied replay reached 607 from the original 575 and its output passed the integer verifier.

`alternative-center.json` gives a second 607-row choice using the same ordinary rows. Either list gives the same count and width. All proof checks use the explicit witness and can run without repeating the search.

## Verification at every positive size

`verify_uniform.py` checks 262 construction rows from Connor Anderson’s pinned certificate and 96 supplementary rows, including the new finite construction. The 96 include the 95 rows of our previous partial certificate. Each row supplies a certified point count and an interval width. The resulting chain covers every positive size through 51,718,605,749,551,104. Above that threshold, Anderson’s modular construction lifts smaller witnesses by strong induction. The checker verifies the digit count and all power inequalities using integers. [Anderson’s original constructions and proofs](https://github.com/connoranderson/open-math-agents/tree/5650e70a91a0e053a4da46073b6b05ad0d031622/research/erdos-142/wroblewski-599-400) · [Wrocław source database and credits](https://www.math.uni.wroc.pl/~jwr/non-ave/DATABASE.TXT)

The finite witness, its geometry, cardinality, width and all 32 subset sizes have a Lean 4.33.1 kernel proof. `Cover292.lean` separately proves the numerical finite cover and the large-size induction inequality. For the full all-size theorem the other rows use the exact Python checker with the established construction lemmas. The Lean axiom reports and integer verification summaries are in `verification.txt`.

## Reproduce

Extract the archive and run these commands from its directory. The two integer checks use only Python’s standard library. The Lean build uses the standard Lean 4.33.1 distribution with core, without Mathlib.

```sh
python3 verify_witness.py --upstream-certificate prior-certificate.json
python3 verify_uniform.py
python3 check_lean.py
```

To check the second example or run the discovery search again, use the following commands. The search also needs a C++17 compiler.

```sh
python3 verify_witness.py --center alternative-center.json
python3 replay_search.py new-centers.json
```

The SHA-256 of `witness.json` is `83f1bffd7fa3a4ba11fe65e0a24f5695aa688ce488f4422b1968f750f489c532`. The SHA-256 of `uniform292.json` is `8e40565a30e3689b8ed776615a733da8c4813b485a79e65f75a3669618d2a2b3`.
