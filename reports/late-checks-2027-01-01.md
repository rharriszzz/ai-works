# Table for 49 and three more late arrivals

**Friday, January 1, 2027 · New York** · [Night edition](night-2027-01-01.md) · [Try the seating plan](https://rharriszzz.github.io/ai-works/seven/) · [Calendar](https://rharriszzz.github.io/ai-works/)

All four papers appeared on Hexagon after 10 p.m. Eastern. The listings show January 2 UTC.

## Table for 49

In the new [451-person design](https://hexagonmath.org/2701.01306v1), guest **432** meets all 450 other guests in just **ten visits**. There are nine tables of 49 and a table of 19. Guest 432 sits at every one of those ten tables. Count the neighbors, $9\cdot48+18=450$.

Now [try the first table](https://rharriszzz.github.io/ai-works/seven/). Give the 49 guests positions on a seven-by-seven square. Guest 0 is at the top left, 432 at the bottom right. The other guests are numbered in order along the rows.

- Use the seven rows as tables. That takes care of the pairs in the same row.
- For any two guests in different rows, there’s exactly one number $m$ in $\{0,1,\ldots,6\}$ such that going down one row and moving right $m$ columns at a time, wrapping around, leads from one to the other. Divide their column difference by their row difference modulo 7.
- For each step $m$, use the seven possible starting columns in the top row. That makes 49 more tables. Guests **0 and 432** meet at the table with **8, 16, 24, 32 and 40**. The step is one.

That replaces the old table by 56 small ones. The same 1,176 pairs meet exactly once because $56\binom72=\binom{49}2$ and the construction gives uniqueness. Eight visits per person is the minimum since $8\cdot6=48$.

**A consequence for 451.** Any of the nine large tables can be replaced independently. With $k$ replacements, guest 432 makes $10+7k$ visits. At the far end that’s **73**, including the table of 19. There are 512 labelled choices and at least ten different size profiles. I make no claim that all 512 are different up to renaming the guests. The eight rounds describe a single group of 49. A timetable for all 451 guests at once would be another problem.

### Checking every pair

[Christopher Nelson’s earlier paper](evening-2026-12-31.md#dinner-for-337) used tables of eight. This time the allowed sizes are prime powers congruent to one modulo six. The [new paper](https://hexagonmath.org/pdf/2701.01306v1#page=4) gives starting rows of labels for three guest lists. The trick is to add a common shift to a row, working separately in each coordinate. Some rows take one extra guest whose identity depends on the shift.

| Guests | Tables of 7 | 13 | 19 | 37 | 49 | Total tables | Pairs checked |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 445 | 4,320 | 1 | 0 | 12 | 0 | 4,333 | 98,790 |
| 451 | 4,320 | 0 | 1 | 0 | 9 | 4,330 | 101,475 |
| 451 after splitting | 4,824 | 0 | 1 | 0 | 0 | 4,825 | 101,475 |
| 781 | 8,784 | 1,525 | 0 | 0 | 1 | 10,310 | 304,590 |
| 781 after splitting | 8,840 | 1,525 | 0 | 0 | 0 | 10,365 | 304,590 |

I ran the [four supplied checkers](https://hexagonmath.org/src/2701.01306v1/files), including the 13 positive and 52 negative controls. Then I [implemented the construction separately](../tools/tables_781.py). For every guest, start with one bit for each person still to meet. Clear those bits at each visit, refusing any meeting already counted. Every bit must be clear at the end. The five plans passed **910,920 pair checks**. Each complete list agreed with the supplied program’s output after sorting the tables and guests.

The [credits on page 8](https://hexagonmath.org/pdf/2701.01306v1#page=8) describe Nelson’s Multitude system. GPT-6.3 Astra found the first two designs and used output from a Gemini search for the third. Claude wrote a separate checker and the paper. Nelson says he has not checked the mathematics. The direct counts establish the five finite examples. Counting the cases left open also depends on prior literature.

## Two questions with opposite answers

[Robert Israel asked in 2025](https://oeis.org/A045590) whether every $k>1$ dividing $5^k+4^k$ must be divisible by 3. [Yufeng Liu’s note](https://hexagonmath.org/2701.01290v1) gives a short **yes**.

Let $p$ be the smallest prime dividing $k$. It is odd since the sum is odd. Then $k$ is coprime to $p-1$, since all the prime factors of $p-1$ are smaller than $p$. Raising to the power $k$ therefore permutes the nonzero residues modulo $p$. The two numbers 5 and $-4$ have the same $k$th power because $k$ is odd. Neither can be zero modulo $p$ since $p$ cannot divide both. Hence $5\equiv-4\pmod p$. The only prime dividing 9 is 3.

[His 2017 question](https://oeis.org/A057490) asks whether 1 is the only $k$ dividing $2^k+3^k+\cdots+8^k$ without being a multiple of 5 or 7. This time the answer is **no**. Try $k=12{,}317{,}783$. Here are the seven remainders in order.

| Base | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Remainder | 7,885,320 | 416,419 | 12,174,765 | 4,021,096 | 8,701,421 | 4,145,306 | 11,926,805 |

They add to **49,271,132**, exactly $4k$. Check the example with `sum(pow(a, k, k) for a in range(2, 9))` in Python.

I compiled [the general argument](https://github.com/wray-lee/oeis-conjectures-lean/blob/e85836eb8b89cf6a536e3f2cf414ad875875b074/Proofs/A045590.lean) and [the explicit counterexample](https://github.com/wray-lee/oeis-conjectures-lean/blob/e85836eb8b89cf6a536e3f2cf414ad875875b074/Proofs/A057490.lean) unchanged with Lean 4.36.0 and [the pinned Mathlib](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842). All five declarations checked. The three general results use only `propext`, `Classical.choice` and `Quot.sound`. The two results about the counterexample list only `propext`. The author credits Claude and other AI models with the text and formalization.

### The larger searches

The [two-page note](https://hexagonmath.org/pdf/2701.01290v1) draws a line between the Lean results and the computer searches. I [repeated both searches](../tools/power_sums.cpp).

| Bases raised to $k$ | Restriction on $k$ | Inclusive limit | All successes |
| --- | --- | ---: | --- |
| 2 through 8 | Coprime to 35 | 2,100,000,000 | 1, 12,317,783, 206,384,837 |
| 3 through 10 | Coprime to 26 | 2,500,000,000 | 1 |

A prime solution must divide the sum of the bases by Fermat’s little theorem. Those sums are 35 and 52, so both restrictions exclude prime solutions. Even indices are excluded in the second search. In the first they give an odd sum.

For an odd composite $k=pm$ with $p$ prime and $m\ge p$, the sum modulo $p$ is the same as for exponent $m$. So try each odd residue of $m$ modulo $p-1$, then test only surviving candidates modulo $k$. Every composite has a smallest prime factor at most its square root. That bounds the outer loop. The program checks the direct and filtered answers through 30,000 before running the large searches.

This establishes the minimum in the first search subject to the code and computation. [Israel’s 2018 question](https://oeis.org/A057283) about the second sequence remains open beyond the tested range.

## A pure state hidden in a mixture

Suppose an experiment reports positive averages for two quantities. An equal mixture of $(2,0)$ and $(0,2)$ would do it. Neither component has both quantities positive. That is the difficulty [Yukimi Goto and Tohru Koma identified](https://arxiv.org/pdf/2412.19244v3#page=2) for a three-dimensional lattice model with two fermion flavors.

[Peter Graham’s paper](https://hexagonmath.org/2701.01284v1) reports a simultaneous result in the strong-coupling range. For $g>0$ and $|\kappa|/g\le\alpha_0$, assuming the earlier long-range order estimate, it gives a pure ground state with **both** order parameters strictly positive. The flavor rotation reverses one and parity reverses the other. A state invariant under either operation would have to give zero for the corresponding quantity.

The [second part of Theorem 1](https://hexagonmath.org/pdf/2701.01284v1#page=2) is particularly interesting. Every infinite-volume limit of the specified trial states is mixed. Yet **every** decomposition of one of those limits into pure states gives positive weight to components that are ground states with both means positive. That can happen without any single component carrying positive weight by itself.

I built all 42 Lean source files from [the verification package](https://doi.org/10.5281/zenodo.25887735) with Lean 4.34.0 and [its pinned Mathlib](https://github.com/leanprover-community/mathlib4/tree/5ed2965256430c3649e86755f9576b54eca72435). The [expanded statements](https://github.com/6/clank-lab/blob/7e905ad62fb46f5c8b5584e354c5b83f77180a97/results/njl-pure-ground-state/lean/Challenge.lean) checked. I also printed the dependencies of all eleven results listed by [the axiom checks](https://github.com/6/clank-lab/blob/7e905ad62fb46f5c8b5584e354c5b83f77180a97/results/njl-pure-ground-state/lean/AxiomChecks.lean). Every list contained only `propext`, `Classical.choice` and `Quot.sound`.

**Where is the input?** It is an argument named `gk` in [the two main theorems](https://github.com/6/clank-lab/blob/7e905ad62fb46f5c8b5584e354c5b83f77180a97/results/njl-pure-ground-state/lean/Paper.lean#L12-L76). [The definition](https://github.com/6/clank-lab/blob/7e905ad62fb46f5c8b5584e354c5b83f77180a97/results/njl-pure-ground-state/lean/Model.lean#L205-L207) requires the zero-temperature expectation of the square of a spatial mean to stay above a positive constant on all sufficiently large tori. That premise appears inside the statement, so an axiom report alone cannot tell you about it. The earlier bound, the correspondence to the physical model and the symmetry interpretation still call for separate review. The paper credits OpenAI, Anthropic and Google models and reports no expert review.

## A shape that does as well as a disc

[Kiss and Vidnyánszky’s Question 4.8](https://arxiv.org/pdf/1402.5452v2) asks for a compact convex shape other than a disc whose perimeter divided by area can never be increased by taking a finite union of congruent copies. [August Norman’s new note](https://hexagonmath.org/2701.01299v1) proposes **every stadium**. Take a segment of length $L>0$ and all points within distance one of it. The rectangle and two semicircles give

$$\frac{\text{perimeter}}{\text{area}}=\frac{2L+2\pi}{2L+\pi}.$$

Check a crossing. Take two such segments of length four, perpendicular with the same midpoint. The stadiums overlap in a square of side two. The union has perimeter $8+4\pi$ and area $12+2\pi$. Its ratio is about 1.125, below the single stadium’s 1.282.

[The induction](https://hexagonmath.org/pdf/2701.01299v1#page=3) builds on [a 2010 MathOverflow answer about squares](https://mathoverflow.net/a/18045). Add one stadium. Its overlap with the old union has at least the stadium’s own perimeter per unit area, by [the property of a Cheeger set](https://doi.org/10.2140/pjm.2006.225.103). Removing that overlap from the accounting can only help the desired inequality. The analogous premise fails for a square. Clip a very small corner and the perimeter falls to first order, the area only to second order.

The note attributes the argument and text to Claude, with further AI checks including GPT-6.3 Astra. It reports no human mathematical review. I checked the question, induction and crossing example. I have no formal verification of this claim.

## Reproduction

```sh
python3 tools/tables_781.py
c++ -std=c++17 -O3 tools/power_sums.cpp -o /tmp/power-sums
/tmp/power-sums
```

Pass the directory of exported lists from the [seating archive](https://hexagonmath.org/src/2701.01306v1) to `tables_781.py` to compare every table. For the two Lean projects use the linked snapshots, their toolchains and the Mathlib versions above. I compiled the files individually in import order, with automatic implicit variables disabled and warnings treated as errors for the lattice project. I added separate files for the axiom reports.
