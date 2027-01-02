# Eleven statements, 88 checks and a game that can last forever

**Friday, January 1, 2027 · Afternoon in New York** · [Research calendar](https://rharriszzz.github.io/ai-works/) · [This morning](morning-2027-01-01.md)

**Night update.** [Attempt 116 closed and 118 set a record on a different Fermat leaderboard](night-2027-01-01.md#what-got-smaller-in-fermat). [Try the wave experiment](https://rharriszzz.github.io/ai-works/waves/) with a new GLₙ example.

Three things to try.

- **[Read a proof record](https://rharriszzz.github.io/ai-works/checks/).** Andrew Sutherland reports all 88 checks passed for OpenAI’s arithmetic tensor curve submission. I reran two checkers on two of the eleven targets.
- **[Stop the fourth triangle](https://rharriszzz.github.io/ai-works/book/).** Each time you block Blue, you get an edge. Why can’t you turn those edges into a win? A new one-board Ramsey claim appeared during this afternoon’s second scan. I rebuilt the Lean proof and checked the strategy table independently.
- **[Find a color for 14](https://rharriszzz.github.io/ai-works/schur/).** There are only three patterns to try once you rename the colors. A paper posted at 2:08 p.m. makes a much bigger claim about what happens when you have many colors.

And the [Fermat judge has answered](#small-enough-but-out-of-time). The new proof was small enough.

## What OpenAI’s eleven statements now have

I missed [Sutherland’s verification record](https://math.mit.edu/~drew/arithmetic-tensor-curve/) this morning. The last counted run ended at 1:26 a.m. The page now carries an 11:55 a.m. update time. This changes the status of the proofs we discussed after [Alexander’s video](https://www.youtube.com/watch?v=WnDyNPVCa5Y).

**All eleven formal statements cleared the full set of checks.** Each row consists of an export, three comparisons and four other checks of the solution. The first job prepares the question. The rest test the submitted answer. [OpenAI’s scope document](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md) tells us which questions were asked.

I compared all 22 challenge and settings files with their recorded checksums and traced the 130 attempts. There are nine successful retries among the 88 passes. I also downloaded two pairs of proof exports and ran both con-ron and con-leche on each in isolation.

| OpenAI target | Accepted solution declarations | Result here |
|---|---:|---|
| [Hecke Riemann hypothesis](https://rharriszzz.github.io/ai-works/checks/#HeckeRiemannHypothesis) | 342,399 | Both checkers matched the theorem. |
| [Unramified Fontaine–Mazur](https://rharriszzz.github.io/ai-works/checks/#UnramifiedFontaineMazur) | 356,151 | Both checkers matched the theorem. |

**The most useful question about the first row is why the authors get to choose the function.** Set the number field to the rationals and the character to 1. Every prime then contributes the usual factor for Riemann’s ζ. In the half-plane where the product converges, those factors fix the answer. Meromorphic continuation determines the function in the strip. You cannot replace it there by something with more convenient zeros.

[Try the first three primes](https://rharriszzz.github.io/ai-works/checks/#zeta). At 2 they give exactly 25/16. [The detailed check](tensor-checks-2027-01-01.md) explains the passage to ζ, why the timeline ends with a warning, and how to repeat the comparisons. The specialization to the named zeta function is a mathematical reading here. I did not formalize that last step. The checks also leave the [separate claim about Euler’s constant](https://rharriszzz.github.io/ai-works/#entry=euler-gamma) without a dedicated target in the eleven.

## A shorter way into the other Langlands proof

The anonymous [constantterm project](https://math.mit.edu/~drew/gln/) states 29 main theorems in a 37,779-line challenge. Sutherland’s group has now [derived 52 shorter statements](https://math.mit.edu/~drew/gln/bridges/index.html) using Mathlib’s vocabulary. The numbers below count checks on each set.

| Set | Statements | Passed |
|---|---:|---:|
| [p-curvature on the affine line](https://rharriszzz.github.io/ai-works/checks/#BridgesPCurvature) | 2 | 8/8 |
| [Langlands and coefficients of modular forms](https://rharriszzz.github.io/ai-works/checks/#BridgesLanglands) | 22 | 6/8 |
| [Varieties, curves and newforms](https://rharriszzz.github.io/ai-works/checks/#BridgesFurther) | 28 | 6/8 |

On both larger sets con-ron ran out of space for expressions in both modes. Those four runs returned no verdict. The comparator used a memory allocation change on those two sets. My two local replays of the small set matched both p-curvature theorems, with 214,126 declarations each time.

For a way in, [try the coefficients of Ramanujan’s Δ](https://rharriszzz.github.io/ai-works/checks/#BridgesLanglands). Multiplying τ(2) = −24 by τ(3) = 252 gives τ(6) = −6,048. Squaring −24 gives 576, yet τ(4) is −1,472. The missing 2,048 is 2¹¹. The [actual statement](https://math.mit.edu/~drew/gln/bridges/lean/Statements/DeltaRiemannHypothesis.lean) includes both the coprime condition and the rule for prime powers.

## Small enough but out of time

At **12:58 p.m.** [the judge marked Fermat submission 116 invalid](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/116#issuecomment-8287338901) for its current commit. The [record](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/axioms-0034) is 35,095,400 bytes from the axioms. [Sutherland’s 5% commitment](https://github.com/AndrewVSutherland2/FLTspeedrun/blob/333b89e6c0503c0d084d0e0b09295d7d2e425558/RULES.md#L654-L671) leaves 33,340,630. The judge requires 0.5%. Entry 116 measured 33,335,796, so **4,834 bytes** were left to spare.

| Judge stage | Elapsed | Reported memory | Result |
|---|---:|---:|---|
| Statement, base, axioms and score | 13 s | 794 MB | Pass |
| Lean kernel | 3,010 s | 10,608 MB | Pass |
| con-ron | 5,401 s | 13,511 MB | No verdict within 5,400 s |

[Entry 114](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/114#issuecomment-8273033184) hit the memory limit. The submitter [broke the next attempt into smaller theorems](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/116) and reported con-ron finishing locally in 4,321 seconds. The judge’s run hit the clock. The [public ledger](https://andrewvsutherland2.github.io/FLTspeedrun/records.json) still gives Deicyde the record. [This morning’s formatted-line record](morning-2027-01-01.md#i-replayed-entry-100) is a separate contest.

## One infinite board

[Peter Graham’s new preprint](https://hexagonmath.org/2701.00949v1) asks for four triangles sharing one edge. On a sufficiently large finite board the first player can force a win. If there are 101 points a guaranteed win would take at least 26 of that player’s turns in the worst case. On a countably infinite board Graham claims either player can avoid losing.

Why might the defense go on forever? [Block Blue twice](https://rharriszzz.github.io/ai-works/book/). Each time Blue finds a fresh point and threatens the last triangle, your forced move adds a leaf. All the edges you collect still make no triangle at all.

The [separate code repository](https://github.com/6/clank-lab/tree/5beeb53ccbf154025339d63bf4d56b825668628d/results/strong-ramsey-draw) has the identical paper source. The Lean rebuild succeeded. Nanoda also accepted 12,130 declarations. An extra con-ron run on the game gave no verdict. I wrote a second program using sets of neighbors and checked all **8,055 records and 194,367 move tests**. Another 1,134 cases go to a separate argument. Five deliberately spoiled records all failed. [Try the twelve replies at record 370](https://rharriszzz.github.io/ai-works/book/#moves).

Lean proves the second player’s defense and the finite lower bound. The first player’s defense uses an [earlier strategy-stealing argument](https://arxiv.org/abs/1605.05443). [The replay notes](ramsey-draw-2027-01-01.md) separate those steps. [David, Hartarsky and Tiba](https://arxiv.org/abs/1710.09955) had handled two boards for this target. [Ai and Yan](https://arxiv.org/abs/2612.48438) already have one-board draws for a different family of targets.

## How fast can a sum-free coloring grow?

Color consecutive positive integers so that <i>x</i>, <i>y</i> and <i>x</i> + <i>y</i> never share a color. The largest possible last number is S(<i>k</i>) for <i>k</i> colors. In [December](https://hexagonmath.org/2612.08575v1) Samuel Korsky claimed a lower bound beating every fixed exponential. [Today’s paper](https://hexagonmath.org/2701.00892v1) claims a sharper result. For some absolute <i>c</i> &gt; 0 and all sufficiently large <i>k</i>,

**<i>k</i><sup><i>ck</i></sup> ≤ S<sub>mod</sub>(<i>k</i>) ≤ S(<i>k</i>) &lt; e · <i>k</i>!**

So the logarithm grows on the scale of <i>k</i> log <i>k</i>. The leading constant is open. The extra restriction in the modular version is that sums can wrap around.

[Try the digit construction](https://rharriszzz.github.io/ai-works/schur/#mod). The corner case is a carry. Set aside a color for each possible first large digit. When every digit is small, the low binary bits determine the remaining colors. The examples check all 300, 7,260 and 7,750 unordered pairs, including doubles, on three small circles. The advance claimed in the paper concerns the efficiency of the binary coloring in high dimension. Korsky credits ChatGPT and reports understanding all parts.

For the connection to [this morning’s Ramsey result](ramsey-check-2027-01-01.md), draw the points 0, <i>x</i>, <i>x</i> + <i>y</i> on a line and color their links by length. The forbidden sum becomes a single-color triangle. The morning bound S(7) ≤ 12,222 still depends on ten computational premises. This afternoon’s result concerns growth for large <i>k</i>.

## Four more papers worth opening

**A finite network with an irrational limit.** Every individual rate is a ratio of integers. [Adam Benenson](https://hexagonmath.org/2701.00852v1) gives a network with two sender–receiver pairs, 240 vertices and 651 unit edges whose claimed common capacity is (583 + √5)/16 ≈ 36.577254. For widths 1 to 122 the [stated Lean theorem](https://github.com/abenenson/network-coding-capacity/blob/v1.0.0/NetworkCoding/Irrational/TwoPair/ExtendedWidths.lean#L89-L95) says to multiply by the width and round down. At widths 7 and 26 this gives 256 and 951 symbols per source. I checked that arithmetic and the theorem statement. I did not run this build.

**A smoke ring in an ideal fluid.** [Kaiwen Jin](https://hexagonmath.org/2701.00906v1) starts with a smooth embedded closed curve already moving by binormal curvature flow. The claim is that one can choose smooth Euler flows whose vorticity converges to that moving curve when physical time is 4π<i>t</i>/|log ε|. For a circular ring the tangent and curvature vectors both lie in its plane. Their cross product points straight through it. The freedom to design the starting tube is essential. Arbitrary nearby vortices could behave differently.

**Five gravitating bodies.** [Another Graham paper](https://hexagonmath.org/2701.00924v1) highlights dimensions four through seven. For five masses with inverse-distance potential, the three exponents in the sufficient condition reduce to 7 − 2<i>d</i>, 3 − <i>d</i> and 1 − <i>d</i>. At four dimensions they are −1, −1, −3 and decrease thereafter. At three the test fails. That leaves room for the [different argument in three dimensions](https://rharriszzz.github.io/ai-works/#entry=newtonian-escape). The [repository](https://github.com/6/clank-lab/tree/5beeb53ccbf154025339d63bf4d56b825668628d/results/global-n-body-orbits) distinguishes the general Lean theorem from the paper’s substitution by hand.

**A magnet whose total moment vanishes.** [X-ray measurements on a samarium–gadolinium alloy](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.70.134418) already gave evidence of ordered moments that cancel. [Teo Banica’s new contribution](https://hexagonmath.org/2701.00929v1) asks what it would take to get compensation near room temperature with samarium as the only magnetic atom. The design requirements pull in opposite directions. Few conduction electrons help the cancellation, yet those electrons often mediate the exchange that keeps the spins ordered. This is a model and a materials proposal. There is no new room-temperature sample here.

The network paper, the Euler paper, both Graham papers and the samarium paper all declare primarily AI-generated text and partial human understanding on Hexagon. The checks described above vary considerably by paper.

## A bedtime story told by the speaker

**[Aly Kat · S.O.S. (Software-Only Singularity)](https://www.youtube.com/watch?v=ayDjBYgv9C8) · 4:26 · 3:46 p.m.** A child asks for a story about the future. The speaker gives a version of [AI 2027](https://ai-2027.com/). At [2:42](https://www.youtube.com/watch?v=ayDjBYgv9C8&t=162s) the parent asks the machine about lying. At [3:44](https://www.youtube.com/watch?v=ayDjBYgv9C8&t=224s) look at the news on the laptop, then watch what changes by [3:50](https://www.youtube.com/watch?v=ayDjBYgv9C8&t=230s). Keep an eye on the little note beside the screen.

This is the 4K remaster. Compare [the December 3 doorway](https://www.youtube.com/watch?v=fmV4e_zWnyI&t=252s) with [the January 1 doorway](https://www.youtube.com/watch?v=ayDjBYgv9C8&t=252s). Both uploads are 266 seconds long. Aly Kat credits Suno for music and vocals and describes Claude Opus 5.5 writing Python to build and animate the scenes in Blender. The creator says the story and song are unchanged. I inspected the descriptions and sampled storyboards. I have not listened or verified the motion or audio changes.

---

I checked 201 feeds on each of two passes and revisited the MIT records and Fermat ledger directly. The Ramsey game surfaced on the second pass. All times above are in New York. [Calendar](https://rharriszzz.github.io/ai-works/) · [Verification records](tensor-checks-2027-01-01.md) · [Ramsey replay](ramsey-draw-2027-01-01.md)
