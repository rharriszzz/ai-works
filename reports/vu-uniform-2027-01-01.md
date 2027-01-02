# One degree threshold for every ratio

**January 1, 2027 · New York** · [Night edition](night-2027-01-01.md) · [Lean argument](../tools/VuUniform.lean)

Give each vertex of a graph a list of colors. You must choose from each vertex’s own list, and the ends of every edge must get different colors. The list chromatic number is the smallest list length that makes this possible for **every** assignment of lists of that length.

[Peter Bradshaw and Abhishek Methuku’s new paper](https://hexagonmath.org/2701.01039v1) addresses a 2002 question of [Van Vu](https://doi.org/10.1017/S0963548301004898). Let $D$ bound the degree of every vertex. Suppose any two distinct vertices, adjacent or otherwise, share at most $\zeta D$ neighbors. For very large $D$, lists of about $\zeta D$ colors suffice, up to a small multiple of $D$.

The leading coefficient is sharp. Take a clique of size $m+2$ alongside a separate star with $D$ leaves, with integers $1\le m<D$. The largest common-neighbor count is $m$. The leaves of the star share one neighbor and a pair in the clique shares $m$. Giving the entire clique the same list of $m+1$ colors defeats any coloring. With $m+2$ colors per list one can color the clique greedily. Set $m=\zeta D$ when that is an integer.

## Where the dates matter

[Palomar registered a proof on November 27](https://palomar-registry.org/entry?id=PALOMAR-2026-11-27-000050&version=1). The [record](https://data.palomar-registry.org/entries/PALOMAR-2026-11-27-000050-v1.json) names Abhishek Methuku and lists two results, `Vu.main_result` and `Vu.main_result_real`, on integer and real degree bounds. The new paper has two authors and appeared on Hexagon at 7:10 p.m. Eastern on January 1, January 2 UTC. The paper and the older proof have slightly different statements.

- In [the pinned challenge](https://github.com/methuku-git-hub/vu-list-coloring/blob/8a54f935dfd47a17174ca3002a8373bd3ff49cc5/Challenge.lean), fix $\zeta>0$ and an error $\varepsilon>0$ before choosing the degree threshold.
- In [Theorem 1.1 on page 2](https://hexagonmath.org/pdf/2701.01039v1#page=2), fix $\varepsilon>0$. The threshold must then work for every ratio $\zeta>0$.

It is usually dangerous to swap those quantifiers. Here is why it works.

## Round the ratio up

Put $\delta=\varepsilon/2$. Cap the ratio at 1 because two vertices can have at most $D$ common neighbors. Round the capped ratio **up** to the next multiple of $\delta$, leaving exact multiples alone. Call the result $q$. Only the multiples $\delta,2\delta,\ldots,\lceil1/\delta\rceil\delta$ occur.

Use the fixed-ratio theorem at each grid point with error $\delta$. Take the largest of the finitely many thresholds. We have both facts we need.

1. The number of common neighbors is at most $qD$.
2. The required list size at that grid point is at most the list size we have, since $q+\delta\le\zeta+\varepsilon$. Multiplying by $D$ and taking floors preserves this inequality.

For instance, with error 0.02 and ratio 0.237, use 0.24 and error 0.01. The fixed-ratio result asks for a coefficient of 0.25. We can afford 0.257. The very same threshold works if the ratio changes each time the graph gets larger.

## What I checked

I matched the challenge file’s SHA-256 to Palomar’s record. I extracted the proposition of `Vu.main_result_real` from that file and had Lean check its equivalence to my `FixedRatio` by `Iff.rfl`. This tests the input down to the arbitrary color type, unequal lists, real degree bound and floor. The [local Lean file](../tools/VuUniform.lean) proves `FixedRatio → Uniform`. Lean 4.34.1 with [this Mathlib revision](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) reported only `propext`, `Classical.choice` and `Quot.sound`.

The implication uses the checked statement as a hypothesis. Palomar’s separate proof used Lean 4.35.0-rc2. I did not rebuild it or combine those builds. The registry lists nanoda and con-ron. The paper’s applications in Theorems 1.2 and 1.3 fall outside those two named targets.

## How the authors describe the collaboration

In the [AI statement on page 20](https://hexagonmath.org/pdf/2701.01039v1#page=20), the authors describe a specific failure. A single random choice in a dense patch can remove a color from many lists at once. They proposed treating dense patches separately. They credit GPT-6.2 Astra with the idea of increasing the corresponding weights at **nonneighbors** in a patch to compensate for the losses at neighbors. They also describe the difficulty when a patch is almost a clique and there are too few nonneighbors. The authors say they simplified and reorganized the draft, wrote the overview and much of the technical material, and used Claude in revision. [Their earlier paper with Dhawan and Wigal](https://arxiv.org/abs/2508.16818) gives the starting point.
