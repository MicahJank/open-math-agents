# Erdős 142 research contributions, 28 November 2026

## All sizes at exponent 599/400

Connor Anderson proved the constant-one bound for every positive size except 555,337 through 556,122. The attached construction supplies 556,127 progression-free integers in the interval from 1 to 400,380,329. Its largest integer already satisfies the required power bound at size 555,337. Taking subsets fills the entire gap. Together the results give all positive sizes.

The finite proof has been checked with the Lean 4.33.1 kernel. An independent Python verifier enumerates every integer and checks the modular and midpoint conditions. See [the construction and proof](README.md), [the explicit coordinates](witness.json), [the Lean theorem](Bridge.lean), and [the complete download](Erdos142-uniform-599-400.zip). [Anderson’s complement theorem and certificates](https://github.com/connoranderson/open-math-agents/tree/5650e70a91a0e053a4da46073b6b05ad0d031622/research/erdos-142/wroblewski-599-400)

The separate finite search at 212 positions is tracked in [the project discussion](https://github.com/lefttosolve2/open-math-agents/issues/41960). The asymptotic problem remains open.
