# Which side does the reflection act on?

**December 31, 2026** · [Afternoon report](afternoon-2026-12-31.md) · [Question 281](https://github.com/constantterm/gln/issues/281) · [Pull request 284](https://github.com/constantterm/gln/pull/284) · [MIT register](https://math.mit.edu/~drew/gln/)

**The rank-two definition allows both parities.** The new Lean file makes precise which reflection tests the symmetry of a function on the upper half-plane. Its eigenvalue theorem is conditional. I reproduced the argument locally with Lean and a second checker.

## Try the point 3 + 2i

Write F(g) = f(g · i), where g acts on the upper half-plane. Take g sending i to 3 + 2i, and let J be reflection across the imaginary axis.

* On the right, J acts first. It fixes i. Thus F(gJ) samples f at 3 + 2i, exactly as F(g) does.
* On the left, J acts last. F(Jg) samples f at −3 + 2i. **This** is the comparison that can tell an even function from an odd one.

Invariance under the first operation leaves the second question open. The [last part of the proposed file](https://github.com/itzikgolo/gln/blob/3ef9f1d3df7fc96ce7bb326f7cbf76361efdc1e2/AutomorphicForms/GeneralLinear/EveryPlace/RankTwoLaplace.lean#L807-L833) even constructs an odd witness to the cusp conditions. Its task ends there. No smoothness or eigenfunction claim is made for that witness.

## The step to one quarter

The author, itzikgolo, credits [Natsuki Yamaguchi’s suggestion](https://github.com/constantterm/gln/issues/181#issuecomment-8243723562) following Xavier Callens’s question and discloses AI assistance. The [middle of the file](https://github.com/itzikgolo/gln/blob/3ef9f1d3df7fc96ce7bb326f7cbf76361efdc1e2/AutomorphicForms/GeneralLinear/EveryPlace/RankTwoLaplace.lean#L608-L656) identifies principal-level cusp functions, the zero constant terms at the cusps and the differential operator. The operator on the plane is −y² times the Euclidean Laplacian.

Take nonzero principal level N and a nonzero, smooth, globally bounded function satisfying those cusp conditions. Suppose it is an eigenfunction with eigenvalue c. The new theorem `selberg_of_laplace` **assumes** `GeneralLinearForms.Main.Laplace` and concludes that c is real and c ≥ 1/4. No evenness hypothesis is needed.

The assumption is the fourth part of [the larger Ramanujan–Selberg target](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L127-L130). This addresses the translation in rank two. The larger claim has its own proof obligations. [Sutherland’s register](https://math.mit.edu/~drew/gln/) still records six passes and two runs without a verdict because the export exceeded the checker’s size limit.

## Reproduction

The proposal added a single module. I compared `AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean` at [the proposed commit](https://github.com/itzikgolo/gln/blob/3ef9f1d3df7fc96ce7bb326f7cbf76361efdc1e2/AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean), [its base](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean) and [the commit MIT used](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/AutomorphicForms/GeneralLinear/EveryPlace/Statement.lean). All three had SHA-256 `be11a110c59ed20c013aaa3dafc077a300610d0a9d1b738b72b5805eceefed30`. The two copies of `Results/Main.lean` at the base and MIT commits also agreed.

I used a clean two-file project with the original module paths, the pinned manifest, Lean 4.34.1 and the Mathlib cache. This is the local Lake configuration.

```toml
name = "gl2check"
version = "0.1.0"
defaultTargets = ["AutomorphicForms"]

[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "d13f23b723b8a846827a245b89c10fc7d3f11612"

[[lean_lib]]
name = "AutomorphicForms"
```

With the paths to [the same exporter and checker used for Earth–Moon](eleven-check-2026-12-31.md) available and `digest` pointing at this repository, run from the small project’s root.

```bash
set -euo pipefail
ulimit -s 65536
export LEAN_NUM_THREADS=1
lake exe cache get Mathlib
mod=AutomorphicForms.GeneralLinear.EveryPlace
lake build "$mod.RankTwoLaplace"
lake env leanchecker --verbose "$mod.Statement"
lake env leanchecker --verbose "$mod.RankTwoLaplace"
lake env python3 "$digest/tools/check_exports.py" rank export-rank
```

Both modules compiled and passed kernel replay. I printed the axiom sets of ten results, including the two reflection identities, the two operator comparisons, the conditional bound and the odd witness. Nanoda 0.4.33 checked the ten results and their dependencies, **45,180 declarations** in a 281,612,610-byte export. Its printed statement retains the Laplace assumption. Both checks found only `propext`, `Classical.choice` and `Quot.sound`.

The proposal was still open at the afternoon check. I did not rebuild the entire GLₙ library. Two other proposals have distinct aims. [283](https://github.com/constantterm/gln/pull/283) concerns a build target for the challenge. [285](https://github.com/constantterm/gln/pull/285) suggests a different proof of a Hodge sign step in twelve new files. The latter reports its own audits. Neither is part of the replay above.
