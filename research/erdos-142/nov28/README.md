# All 786 missing sizes at exponent 599/400

**28 November 2026.** For every positive integer $n$ there is a set of $n$ positive integers without a nonconstant three-term arithmetic progression, each at most $n^{599/400}$. Connor Anderson's proof gives the result for every $n$ outside the inclusive interval $[555337,556122]$. The explicit construction in this directory gives every size in that interval. Anderson's induction and the finite construction together yield the stated uniform result. The new finite proof compiles with Lean 4.33.1 using core alone. [Anderson's pinned theorem, data and axiom audit](https://github.com/connoranderson/open-math-agents/tree/5650e70a91a0e053a4da46073b6b05ad0d031622/research/erdos-142/wroblewski-599-400) · [Wróblewski's original question](https://www.math.uni.wroc.pl/~jwr/non-ave/nrootn.htm)

## Construction

The file `witness.json` contains the full lists $D,H,T$. Set $m=3889$. Use each of the 216 nonzero residues in $D$ on every row in $H$, and put the residue zero on the exceptional rows $T$. Shift every point by one to obtain positive coordinates. Thus

$$
S=\{mh+d+1:h\in H,\ d\in D\}\ \cup\ \{mt+1:t\in T\}.
$$

| Data | Number of entries | Smallest | Largest |
|---|---:|---:|---:|
| $D$ | 216 | 1 | 3,888 |
| $H$ | 2,572 | 65 | 102,915 |
| $T$ | 575 | 4 | 102,952 |

The sets belonging to different residues are disjoint, so $|S|=216\cdot2572+575=556127$. Its largest point is $400380329$. Exact integer arithmetic gives $400380329^{400}\le555337^{599}$. Taking any $n$ points of $S$ proves the claim throughout the missing interval.

## Why there is no progression

Take three points $x,y,z$ in $S$ with $x+z=2y$. Write their residues after subtracting one as $a,b,c$. They satisfy $a+c\equiv 2b\pmod{3889}$. Checking all ordered pairs $(a,b)$ from $D\cup\{0\}$ leaves two possibilities.

* If $a=b=c$, the equation reduces to a three-term progression in $H$ or in $T$. Both lists are progression-free, so $x=y=z$.
* Otherwise $b=0$ and the ordinary integer sum $a+c$ is exactly 3889. The endpoint rows $h,h'$ then satisfy $h+h'+1=2t$ for some $t\in T$. Direct checking excludes every such triple.

`verify.py` checks these assertions on the listed coordinates and constructs all 556,127 integers to check the count and range. The Lean proof uses a separate implementation. It aligns a characteristic bit mask with its reflection at each potential midpoint. A single surviving bit proves an ordinary center is trivial. An empty intersection excludes a carry into an exceptional center. The Lean kernel checks the digit alternatives, mask computations, cardinality, power comparison, and the subset argument.

## Reproduce

Run the following in the extracted directory. The first two commands work offline. The Lean command was tested with `leanprover/lean4:v4.33.1`.

```sh
python3 verify.py
python3 check_lean.py
```

`Bridge.lean` exports `EightDigitsBridge.gap_all_sizes`, an unconditional theorem for all 786 sizes, and `EightDigitsBridge.unpuncture`, which combines it with any proof on the complement in the same list formulation. The axiom report for each is exactly `[propext, Classical.choice, Quot.sound]`. The independent checker for Anderson's complement was also rerun against his pinned certificate. His published clean 51-module Mathlib audit covers his complement theorem. The new three-module build here checks the finite proof separately.

To inspect the original digits, pass the pinned `certificate.json` to `python3 verify.py --upstream-certificate PATH`. Its SHA-256 is `6fcc3d60ea6a9a2581fc3fced8b49f69eb665faa28d061af0247aee5605031bb`. Running `python3 make_lean_data.py` regenerates the supplied Lean literals byte-for-byte from the JSON.

The digit alphabet is the `W36` row in Anderson's certificate. His finite witnesses and the Wrocław progression-free set database supplied the starting data for the search. The contribution here is the additional construction, its 786-size coverage and its verification. For the extremal function, the combined theorem implies $r_3(N)\ge n$ whenever $n^{599}\le N^{400}$. The growth rate asked for in Erdős problem 142 remains open. [Wrocław database and contributor credits](https://www.math.uni.wroc.pl/~jwr/non-ave/DATABASE.TXT) · [Erdős problem 142](https://www.erdosproblems.com/142)
