# A uniform progression-free bound with exponent 295/197

**Update, 28 November 2026.** All 32 sizes in the final section have since been covered. A 556,159-point example in 400,850,898 sites gives 292/195 at every positive size. [Verified construction and all-size certificate](Uniform292.md)

**28 November 2026.** For every positive integer $n$, there exist $n$ positive integers without a nonconstant three-term arithmetic progression, all at most $n^{295/197}$. Equivalently, $r_3(N)\ge n$ whenever $n^{295}\le N^{197}$. The constant is one, including small $n$. The exponent is approximately 1.497461929. This sharpens the complete $599/400=1.4975$ bound obtained by closing Connor Anderson's 786 exceptions. The asymptotic growth rate in Erdős problem 142 remains open. [The 599/400 construction](https://github.com/MicahJank/open-math-agents/tree/ae988c558551a5fa90a0a867c1fde3ffb125379a/research/erdos-142/nov28) · [Anderson's original proof and certificates](https://github.com/connoranderson/open-math-agents/tree/5650e70a91a0e053a4da46073b6b05ad0d031622/research/erdos-142/wroblewski-599-400)

## What the construction certificates show

A row $(K,L)$ supplies $K$ progression-free integers in an interval of $L$ consecutive sites. We may translate the first site to 1 and take any subset. Thus this single row handles every $n$ for which $n\le K$ and $L^{197}\le n^{295}$. The verifier recalculates the sizes and widths of Anderson's 262 previous rows and checks 42 additional construction rows. Selecting successive rows covers every size through 51,718,605,749,551,104. All comparisons use integers.

The added rows use three operations. The certificate stores all required digits and ordinary point sets.

* A consecutive block of a proven set can be translated to start at zero. Its width is the last coordinate minus the first plus one.
* Let $D$ be strongly progression-free modulo $m$, meaning $a+c\equiv2b\pmod m$ for $a,b,c\in D$ forces $a=b=c$. Choose a progression-free high-coordinate set $H_d$ for each $d\in D$. Then all coordinates $mh+d$ with $h\in H_d$ form a progression-free set. A progression reduces first to equal digits, then to a progression in that digit's high-coordinate set. The certificate allows two different row sets depending on the digit. Their sizes add, and the largest coordinate determines the width.
* A construction can also include an exceptional zero digit. Suppose the only extra modular progressions after adjoining zero have center zero and opposite nonzero endpoints whose integer sum is $m$. Place the nonzero digits on rows $H$ and zero on rows $T$. Check that both are progression-free and that $h+h'+1\ne2t$ for all $h,h'\in H$ and $t\in T$. The last inequality excludes exactly the cross-residue progressions. Direct checks of all possible digit pairs and integer bit-mask checks of the high rows certify this construction. One example for the sharper bound uses 40 nonzero digits modulo 275, 13,892 ordinary rows and 3,235 exceptional rows.

The independent verifier rebuilds the published integer, digit, separation, sphere, crop, weak-layer and sparse-layer rows from Anderson's original data. The mathematical justification for these base families and his 51-module formalization are in his pinned repository. The original certificate is included byte-for-byte, with SHA-256 `6fcc3d60ea6a9a2581fc3fced8b49f69eb665faa28d061af0247aee5605031bb`. Digits and initial integer sets also come from Jarosław Wróblewski's Wrocław database and its credited contributors. [Original construction table and credits](https://www.math.uni.wroc.pl/~jwr/non-ave/DATABASE.TXT) · [Wróblewski's companion question](https://www.math.uni.wroc.pl/~jwr/non-ave/nrootn.htm)

## Why the finite interval suffices

Anderson's eleven-digit sphere in radix 15 supplies $d=447000576$ progression-free residues modulo $M=8649755859375$. Its size is recomputed by the verifier. Its coordinates occupy the lower half of the modulus, so reducing the midpoint equation modulo $M$ yields the ordinary equation. Digitwise addition has no carry, and strict convexity of the fixed squared-distance layer excludes a nonconstant progression.

Set $b=447000512$. Direct integer arithmetic gives $M^{197}\le b^{295}$. For $n$ beyond the finite range, take $u=\lceil n/d\rceil$. Then $u<n$, $n\le du$ and $bu\le n$. Multiplying any size-$u$ witness of width $W$ by the modular sphere gives $du$ points in at most $MW$ sites. Its width satisfies $(MW)^{197}\le M^{197}u^{295}\le n^{295}$. Trimming to $n$ points proves the result by strong induction.

## Reproduce

Only the Python standard library is required by the integer checker. Run from the extracted directory.

```sh
python3 verify.py
lean IntervalCover.lean
python3 verify.py next-refinement.json --partial
```

The default Python command verifies the full geometric construction, the finite cover and the infinite induction. `IntervalCover.lean` was checked with Lean 4.33.1. It verifies the integer widths and sizes cover the finite range and proves the large-$n$ arithmetic for the modular induction. Its two axiom reports contain only `propext` and `Quot.sound`. At this stronger exponent the underlying progression-free geometry is certified by Python together with the published base-family proofs. The earlier $599/400$ finite bridge also has a separate Lean proof of its geometry.

## Next target

The additional file `next-refinement.json` evaluates the smaller exponent $292/195$. Its exact checker computes every uncovered interval and verifies that the same recurrence covers the infinite tail. The largest new construction for this step uses 40 nonzero digits modulo 275, 35,980 ordinary rows and 4,440 exceptional rows, for 1,443,640 points. That construction covers all sizes from 1,442,689 through 1,442,887 at the smaller exponent.

The only sizes left by these certificates are **556,128 through 556,159**, an inclusive interval of 32. One progression-free set of 556,159 positive integers in at most **400,895,263** sites would finish this next exponent for every positive size. This integer is exactly the floor of $556128^{292/195}$. The existing 556,127-point construction fits in 400,364,773 sites after translation.
