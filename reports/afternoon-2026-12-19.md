# Two new accounts of the Riemann hypothesis and a check you can do with 17

**Saturday, December 19, 2026 · Afternoon edition · New York times** · [Calendar](https://rharriszzz.github.io/ai-works/) · [This morning’s report](digest-2026-12-19.md) · [Tonight’s ESA broadcast](https://www.youtube.com/watch?v=KctsOOi_jis)

**Start with [Baiying Liu’s comparison on page 35](https://hexagonmath.org/pdf/2612.04369v1#page=35).** At 12:19 p.m. Hexagon listed two more of Liu’s written accounts of work by Levent Alpöge, Anonymous and Claude. They approach the same question about the zeros of zeta functions in slightly different ways. Both cite the [December 12 Lean source](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), specifically the project called *project-zeros*.

- [The Dedekind zeta paper](https://hexagonmath.org/2612.04369v1) runs to 1,232 pages. Its [introduction](https://hexagonmath.org/pdf/2612.04369v1#page=16) reduces the problem to controlling a weighted count of primes. The proof arranges to use the same endpoints for all the groups of primes it needs to compare.
- [The Artin paper](https://hexagonmath.org/2612.04370v1) runs to 948 pages. It also claims that the L-functions attached to nontrivial irreducible complex representations have no poles. [Page 11](https://hexagonmath.org/pdf/2612.04370v1#page=11) explains how the argument can start with different endpoints for different groups, then put them on a common scale before adding.

These follow the original Lean argument. Liu’s earlier [Dedekind](https://arxiv.org/abs/2612.21460v2) and [Artin](https://arxiv.org/abs/2612.28560v1) papers propose alternative arguments.

Liu credits Codex and Claude and reports partial human understanding for both. I read the statements, comparisons and source citations. Neither paper establishes an independent replay of Luke Sernau’s December 18 rewrite. I found no new announcement from Alpöge after [Friday’s post](https://x.com/__alpoge__/status/2134034224642773475). [Andrew Sutherland’s log](https://math.mit.edu/~drew/alpoge-anon-claude/) still shows December 16.

**What happened to the abc constant?** At 2:37 p.m. the author of [a proposed change to Sernau’s code](https://github.com/lsernau/abc-lean/pull/1) closed it without merging. The proposal was opened Friday evening. For the exponent 1.1 in our morning example, n = 9. The [proposed statement](https://github.com/ahrazzle/abc-lean/blob/d8e7713d153babf820a48c67cbfa913f7136ce13/src/Theorems/Abc.lean#L28-L35) gives ⌊23 × 9 / 2⌋ + 84 = **187** at the top of the tower. The [released statement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Abc.lean#L28-L35) still gives 12 × 9 + 89 = **197**. The contributor reports a successful local build. I checked the change and its status. I found no public explanation for the closure.

### Two ways into the mathematics

[Tokuhiro Eto’s illustrated comparison](https://hexagonmath.org/pdf/2612.04265v1#page=2) is my pick for understanding how the Alpöge and OpenAI approaches relate. Write a two-by-two square of ones. Change one entry to −1. You have doubled the rank from one to two, yet the two arrays look identical modulo two. Eto asks which measures of size can see the difference in a related four-index construction. The [paper](https://hexagonmath.org/2612.04265v1) compares ingredients of the proofs and explicitly leaves some equivalences open.

[Andrés Contreras-Hip and DeVon Ingram](https://hexagonmath.org/2612.03028v1) start with a random path required to return to zero. How far apart are its highest and lowest points? [Page 2](https://hexagonmath.org/pdf/2612.03028v1#page=2) distinguishes a known identity about that distance from the authors’ claim about where the zeros lie. Their extension to Dirichlet L-functions counts how often a path winds around a circle. I haven’t verified the proof. Hexagon labels the listing v1 and the PDF margin reads v2.

## An old puzzle about four integers

**1, 3, 8, 120.** Multiply any two and add one. The six answers are the squares of 2, 3, 5, 11, 19 and 31. Does a simple rule always force the fourth number once you know the three smallest?

At 4:38 p.m. Hexagon listed [Andrej Dujella, Matija Kazalicki and Siniša Slijepčević’s proposed proof](https://hexagonmath.org/2612.04473v1) that it does. For a < b < c, [their formula](https://hexagonmath.org/pdf/2612.04473v1#page=3) is

**d = a + b + c + 2abc + 2√((ab + 1)(ac + 1)(bc + 1)).**

For our example this gives 12 + 48 + 2 × 2 × 3 × 5 = 120. The difficulty is ruling out every other larger answer.

I checked the [saved computation](https://doi.org/10.5281/zenodo.25428913) for all **1,984 blocks**, rebuilt the authors’ program and reran three blocks. The final block of each list matched. The third reproduced the one [precision warning](https://hexagonmath.org/pdf/2612.04473v1#page=54) in the entire run. The authors’ separate high-precision check resolved it.

**A shortcut for that one triple.** Starting with the line of candidate indices on page 54, I wrote a [separate calculation](../tools/quadruple_exception.py) using a recurrence. All 48 remainders agreed with the authors’ saved values. For these 24 comparisons, **17** is the smallest single modulus that distinguishes every pair.

Try the first pair. Work modulo 17, keeping just the remainder after division.

| Sequence | First two terms, starting at index 0 | Next term | Repeats after | Index to check | Result |
|---|---|---|---:|---:|---:|
| Left | 1, 15 | 12 × last − previous | 16 steps | 687,162,098 → 2 | 9 |
| Right | 1, 7 | 13 × last − previous | 9 steps | 687,109,244 → 5 | 6 |

Equal integers would leave equal remainders. Here 9 and 6 already settle the comparison. This checks the exceptional triple once the candidate line is given. I did not rerun all 8.2 billion comparisons or verify the proof that the search covers every possibility.

## A numerical audit of Catalan’s constant

[Chun Wing Lai’s audit](https://hexagonmath.org/2612.04235v2) appeared this afternoon. Its subject is [OpenAI’s September paper](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Catalans-constant-is-irrational-September-24-2026/paper.pdf) on whether 1 − 1/9 + 1/25 − 1/49 + … can equal a fraction. Assuming it can, the proof derives a lower bound greater than −2.29084 and an upper bound below −2.29090 for the same sequence in the limit. [Page 19](https://hexagonmath.org/pdf/2612.04235v2#page=19) shows the contradiction.

All [five audit scripts](https://github.com/laichunwing/OpenAI-Catalan-Irrational-Verification/tree/978bc1dd13aaa167a22fb208966279d6997b35e9) passed here. I also compared all 50 rows used by the script with Table 2 in the original PDF, including the evaluation points. They match. The analytic estimates still require mathematical review.

## Science and tonight’s launch

[Yair Lavi](https://hexagonmath.org/2612.04472v1) asks how much entanglement helps steer every photon into two chosen outputs of a particular optical circuit. Against the best independent preparations at the same settings, the proposed advantage is a factor below 8/(3√3), about **1.54**. That is a theoretical limit for this family of circuits. It measures a ratio of probabilities.

[ESA’s official live video](https://www.youtube.com/watch?v=KctsOOi_jis) is up for tonight’s MetOp-SG-B1 launch. [Coverage is scheduled](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/meteorological-missions/metop-second-generation/watch-live-metop-sg-b1-launch-on-ariane-6) for **7:10 p.m. Eastern**, with liftoff at **7:36**.

## Three songs in 9:39

1. **[OPEN (At the End of the World)](https://www.youtube.com/watch?v=E2CjsQEKnyk)** · 3:57. My favorite. An android in a diner fields a question about human extinction. Listen to the [piano and the question at 0:05](https://www.youtube.com/watch?v=E2CjsQEKnyk&t=5s) and their [return at 3:39](https://www.youtube.com/watch?v=E2CjsQEKnyk&t=219s). The odds she cares about have become the odds of a second date. The turn happens when [the power fails at 2:30](https://www.youtube.com/watch?v=E2CjsQEKnyk&t=150s). Someone comes to check on her. Stuff Happens says Astra wrote the song in character as Neon after a model selection mix-up.
2. **[My Phone’s Been Going Off All Day. I Hope Somebody Calls.](https://www.youtube.com/watch?v=C3rWM0Jwxh4)** · 4:15. A chorus of sales pitches insists it misses her. [At 2:50](https://www.youtube.com/watch?v=C3rWM0Jwxh4&t=170s) the beat drops out and she calls her brother. When she tells him she misses him, [his first question](https://www.youtube.com/watch?v=C3rWM0Jwxh4&t=193s) makes the words sound different again. Brief strong language.
3. **[Out of Office. Back on the 26th](https://www.youtube.com/watch?v=IAVrTWMEvqY)** · 1:27. A preview from Simona Films. K-07 is the only crew member, so who should the ship call while she’s off? [Listen at 1:06](https://www.youtube.com/watch?v=IAVrTWMEvqY&t=66s) for the space the music leaves before the answer. Pair it with [this morning’s demand for a weekend](https://www.youtube.com/watch?v=ne2N3mzhq-w).

**What to watch for next.** Can another group verify that the search for quadruples includes every possible exception? Has anyone checked both versions of Liu’s prime estimate against the original Lean statement?

I heard all three soundtracks in segments and inspected 12 frames from each video. Production credits follow the uploaders. All 113 feeds responded on the wider scan. The arXiv feeds returned no papers, and the dated number theory, combinatorics and AI listings still ended on Friday.
