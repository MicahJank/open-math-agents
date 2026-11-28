# Eight positions exclude 44 progression-free integers in [1,212]

**28 November 2026.** Every subset of 44 integers in $[1,212]$ containing all eight positions $P=\{1,3,4,9,11,12,16,212\}$ contains a nonconstant three-term arithmetic progression. Two search programs return infeasible on every relevant parity split. A separate proof checker replayed each certificate from the original integer progression constraints. A 42-point set in `witness.json` satisfies all eight restrictions, so the largest admissible size is either 42 or 43. The unrestricted value of $r_3(212)$ is still 43 or 44. [Ergezer's campaign](https://zenodo.org/records/21413746) · [Preceding research discussion](https://github.com/lefttosolve2/open-math-agents/issues/41960)

## One exclusion for 131,072 search branches

The historical depth-24 split fixes endpoints 1 and 212. Its first six branching variables are exactly $3,4,9,11,12,16$. Across the 24 variables and two endpoints, the only increasing three-term progression is $(1,16,31)$. As soon as all six required interior positions are selected, 31 must be absent. The remaining 17 assignments are free at the prefix stage. The theorem rules out all $2^{17}=131072$ such branches, including every one of the 6,071 rows in Ergezer's original T2 input. The whole historical progression-pruned partition has $3\cdot 2^{22}=12582912$ branches, so the fraction excluded by this single rule is $1/96$. Some of these branches were independently excluded by the original campaign. This count refers to the historical 24-variable partition. [Pinned input table](https://github.com/memoatwit/erdos_1194/blob/f07d834d7870b235bc6e2fe6f9e00974de3a9133/erdos_r3/results/N212_K44_window100k_unknowns.jsonl)

With both endpoints required, solver authors may forbid simultaneous selection of 3, 4, 9, 11, 12 and 16. Reflection $x\mapsto213-x$ supplies a second valid rule forbidding simultaneous selection of 197, 201, 202, 204, 209 and 210 under the same endpoint assumptions.

## Exhaustion

The four required odd positions and four required even positions allow parity cutoffs to be certified once. A set containing 28 or more odds could be trimmed to 28 odds and the four required evens. A set containing 28 or more evens could likewise be trimmed to 4 odds and 28 evens. Both certificates are supplied. Therefore any 44-point counterexample would have from 17 to 27 odd points. All 11 exact odd counts were excluded under the eight positive pins alone, with every other position initially available.

The certificate generator visited 7,877,794,398 nodes across those 11 quotas. The balanced quota accounts for 4,230,810,867 nodes. A separate parity-first search constructed its conflicts in the integer coordinates, and the proof checker independently reconstructed all 11,130 positive-step triples. The node counts and SHA-256 digests for all 13 certificates are in `results.json`. Reflection is indicated separately for each independent parity-first run.

## Reproduce

The default check uses Python 3.11 or later and GCC or Clang with C++20 and 128-bit integer support. Extract this archive and run the following in its directory.

| Command | Result |
|---|---|
| `python3 replay.py` | Checks the full source table and branch counts, verifies the 42-point witness, compares the two searches to brute force on small instances, tests rejection of damaged certificates, and replays the three supplied traces. |
| `python3 replay.py --odd 22 --workdir .` | Generates and verifies the largest certificate and repeats the balanced search with the independent solver. |
| `python3 replay.py --all --jobs 3 --workdir .` | Rebuilds all 13 certificates, compares their hashes and independently repeats every search. Allow several GiB of scratch space for simultaneous traces. |
| `lean FiniteWitness.lean` | Uses Lean 4.33.1 core to verify the 42-point witness and the parity-count implication. |

The C++ verifier follows the exhaustive search tree. A leaf closes when a parity has too few available positions, or when mutually incompatible groups give too small an upper bound. Where branching is necessary, the verifier checks that its candidate groups must contain a selected point and explores each possible first choice. The integer-coordinate checker rejects any missing or extra certificate bytes. Detailed parity-first counts, including its 12,043,194,479 high-search nodes on the balanced case, can be found in `results.json`. The upper exclusion is a reproducible computational proof. Lean certifies the positive witness and the elementary parity implication.

Raw certificate files use one byte per search node. To keep the download small, the archive supplies two cap certificates and the full 17-odd certificate. The others regenerate deterministically from the same source and are checked against the published hashes. These are combinatorial certificates with a dedicated checker. The original Ergezer dataset also contains separately produced DRAT/LRAT results for other cases.

The original T2 table is from Mehmet Ergezer, *Artifacts for the r_3(212) computational campaign*, version 2. The snapshot here uses gzip compression. Its uncompressed SHA-256 is `980c13fba89c2af69e453dc5aa6b52bf127a3b2867af50d0c25593132e74ea08`. [Dataset and license](https://zenodo.org/records/21413746) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
