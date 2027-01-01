# How to beat Flatten with integer division

**December 31, 2026** · [Play four deals](https://rharriszzz.github.io/ai-works/flatten/) · [Evening digest](evening-2026-12-31.md) · [Hida’s game](https://zenodo.org/api/records/24474225/files/aag6.pdf/content) · [Cahill’s count](https://hexagonmath.org/2612.13554v1)

With 17 tiles in five stacks, there are 47 different positions. Two lose for the player about to move. Can you tell which two without playing a single turn?

## What is a move?

Line the stacks up from tallest to shortest. Their order within a height makes no difference. Call the shortest height s. Take tiles from above level s and use them to make one or more new stacks of height s. **If you take every tile above level s**, the last new stack may be shorter. This exception applies even if you cannot fill one whole new stack. The person who leaves all stacks equal wins.

For example, with just 3 and 2 you must move one tile and leave 2, 2, 1. With 11, 3, 3 you can take three, six or eight tiles. Only the middle choice wins against perfect play. It hands the other player 5, 3, 3, 3, 3. The next move is forced. If you want to work out the rest yourself, try [deal 2](https://rharriszzz.github.io/ai-works/flatten/).

## Hida’s threshold and Cahill’s count

Takanori Hida showed that a position with n tiles and k stacks loses precisely when s/n exceeds an irrational number βₖ between 1/(k + 1) and 1/k. The first losing height is therefore

$$a_k=1+\lfloor n\beta_k\rfloor.$$

For fixed n and k, a loss requires a rectangle of k stacks, each of height at least aₖ. Daniel Cahill’s counting idea is to remove this rectangle. What remains is an arbitrary partition of n − kaₖ into **at most** k parts. The process reverses by appending zeros up to k parts and putting the rectangle back. A negative remainder gives no losses. A zero remainder gives one.

With 17 tiles and five stacks the height is 3, so the remainder is 2. Put the spare tiles together or apart. That gives exactly **5, 3, 3, 3, 3** and **4, 4, 3, 3, 3**.

## A shortcut for this digest

I wanted the game to compute all cutoffs without evaluating e or choosing a numerical precision. Hida’s relation kβₖ + βₖ₊₁ = 1 gives a short backward rule.

1. Start with aₙ = 1.
2. For k from n − 1 down to 1, subtract aₖ₊₁ from n, divide by k, discard the fraction, then add one.

For a proof, put y = nβₖ₊₁. Irrationality puts y strictly between aₖ₊₁ − 1 and aₖ₊₁. So knβₖ = n − y lies strictly between the integer n − aₖ₊₁ and that integer plus one. Dividing by a positive integer k cannot cross an integer inside that open interval. The floor agrees with the value at the left endpoint. Hence

$$a_k=1+\left\lfloor\frac{n-a_{k+1}}{k}\right\rfloor.$$

At k = n the starting value follows from 0 < nβₙ < 1. When n = 17 the cutoffs for six, five, four and three stacks are 3, 3, 4 and 5. A cutoff can be impossible to reach. For instance, six stacks cannot all have height at least three with only 17 tiles.

The [Lean addendum](../tools/FlattenCutoff.lean) proves the step, the algorithm and its equivalence to a losing position for **every nonempty legal partition**, using the archive’s results. This shortcut is my derivation for the page. I have not investigated priority.

## A rare kind of position

Choose uniformly among *partitions*. A player choosing moves at random gives a different distribution. For fixed k, the limiting losing fraction is βₖ₊₁ raised to the power k − 1. The limit is the same when allowing at most k stacks. With no stack limit, the losing fraction tends to zero. The last conclusion needs its own argument because the number of stacks can grow with the total.

| Tiles | Losing | All positions |
|---:|---:|---:|
| 17 | 10 | 297 |
| 32 | 25 | 8,349 |
| 50 | 46 | 204,226 |
| 100 | 237 | 190,569,292 |
| 200 | 1,910 | 3,972,999,029,388 |
| 500 | 145,187 | 2,300,165,032,574,323,995,027 |

## Two ways I checked it

**Formal.** Cahill credits ChatGPT and Codex and reports understanding some parts. I used the [version 1 source](https://hexagonmath.org/src/2612.13554v1), Lean 4.19.0 and Mathlib [c44e0c8e](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). The replay checked the revision and all eight transitive package pins. With trust set to zero it rebuilt the 14 Hida files, their aggregate and the supplied audit with 13 literal theorems. I repeated the build keeping the objects for the addendum. The final losing-position theorem reports only propositional extensionality, classical choice and quotient soundness.

From the extracted folder containing `Hida/`, with `DIGEST` pointing to this repository and Lean 4.19.0 active, the following uses Lake to keep the objects for the extra proof. The archive stores the replay script with a `.log` suffix.

```sh
lake exe cache get $(rg '^import Mathlib\.' Hida --no-filename | awk '{print $2}' | sort -u)
bash replay.sh.log
lake build Hida.Counts
cp "$DIGEST/tools/FlattenCutoff.lean" .
lake env lean --trust=0 FlattenCutoff.lean
```

**Direct play.** From the digest root run `python3 tools/flatten.py --through 34`. The [program](../tools/flatten.py) solves the game from the moves alone. A position loses if none of its children lose. Every move increases the number of stacks, so the recursion terminates. It compares each result with the backward rule, checks generated moves against the indexed conditions and compares counts by number of stacks. It also checks the cutoffs against rational bounds from alternating sums. I got **66,272 boards and 15,927,270 legal moves**, with no discrepancy. Larger rows in the table use the counting algorithm.
