# The Fermat speedrun · What 3.32% more space buys

December 31, 2026 · New York · [Compare 99 proof exports](https://rharriszzz.github.io/ai-works/fermat/?dec31) · [Live standings](https://andrewvsutherland2.github.io/FLTspeedrun/) · [Calendar history](https://rharriszzz.github.io/ai-works/#entry=flt-speedrun)

Give Lean room for another **1,163,933 canonical bytes** and the checking work falls from 13.62 trillion instructions to 238.14 billion. These are two ways of proving exactly the same [statement of Fermat’s Last Theorem](https://github.com/AndrewVSutherland2/FLTspeedrun/blob/c0d2e4310a02bda3679151cd2d4bb82e8a139456/README.md#the-challenge). Try the **1 byte short** button on the plot, then admit entry 99.

**Correction to the [morning digest](morning-2026-12-31.md#two-fermat-records-and-two-questions-about-proof-checking).** I used the [judge’s pre-merge count](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/113#issuecomment-8246834629) of 238,135,866,555. The [published record](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/cost-0021) at 2:15 a.m. Eastern was **238,144,660,761**. The [rules](https://github.com/AndrewVSutherland2/FLTspeedrun/blob/c0d2e4310a02bda3679151cd2d4bb82e8a139456/RULES.md#L697-L706) call for another build and count after the merge. Against [entry 91](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/cost-0020) that saves 15,486,742,485 instructions, or **6.106%**.

## What does the race reward?

| Measure | Leader | Official score | What the judge counts |
|---|---|---:|---|
| [Bytes above Mathlib](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/main-0037) | Deicyde · 76 | 13,772,481 | Additions to a fixed library |
| [Bytes from the axioms](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/axioms-0034) | Deicyde · 76 | 35,095,400 | The proof including the parts of Mathlib and Lean’s core it uses |
| [Source tokens](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/tokens-0047) | Deicyde · 98 | 537,605 | One token per name, no charge for comments, restrictions on tactics |
| [Lines of code](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/lines-0003) | Andrew Sutherland · 97 | 56,878 | Lines after standard formatting, on a newer Lean and Mathlib |
| [Checking cost](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/cost-0021) | imyesung · 99 | 238,144,660,761 | User-space instructions to read the export and check the proof |

[Entry 76](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/85) contains **two different proofs**. Count everything used by its winner above Mathlib and you get 139,131,809 bytes. Its other proof cuts that to 35,095,400. Canonical bytes measure the [contest’s encoding](https://github.com/AndrewVSutherland2/FLTspeedrun/blob/c0d2e4310a02bda3679151cd2d4bb82e8a139456/RULES.md) of the shared proof structure. The latter export occupies 219,060,601 bytes as uncompressed text.

Source length points in a different direction too. The least expensive proof to check has 3,669,693 source tokens, nearly seven times the token record. The line winner has 70,301 physical lines in the submitted files. The standardized layout gives it 56,878.

Deicyde credits GPT-6 in Codex for the three records, imyesung credits GPT-6.3 Astra in Codex and Sutherland credits Claude Opus 5.6 and GPT-6.3 Astra. The releases above give the credits and the judges’ verification results.

## A choice between two proofs

I grouped the 147 rows in the [public ledger](https://andrewvsutherland2.github.io/FLTspeedrun/records.json) by the SHA-256 of the uncompressed proof export. The four line records use another Lean version and lack comparable counts. The other 143 rows represent 99 distinct exports, including the original. Two token records, entries 29 and 30, share an export. The entry number alone would miss that and merge the two winners of entry 76.

Here are the four smallest complete proofs with counts.

| Entry | Total canonical bytes | Instructions | What happens as the size limit rises |
|---|---:|---:|---|
| [76](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/axioms-0034) | 35,095,400 | 13,620,830,013,636 | First proof to fit |
| [70](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/axioms-0033) | 35,106,892 | 13,729,907,650,873 | 76 is smaller and cheaper |
| [66](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/axioms-0032) | 35,111,861 | 13,734,635,174,339 | 76 still wins |
| [99](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/cost-0021) | 36,259,333 | 238,144,660,761 | Cheapest of all 99 |

The [original proof](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/cost-0000) took 4,530,685,414,044 checking instructions. Entry 99 has cut that by 94.74%.

The last row is smaller and cheaper to check than **all 95 larger exports**. The first and last rows are the only two for which no rival improves both measures. This is a result about the published records, with no claim that either proof is optimal. Lean spends 57.20 times as many instructions on the smaller of the two.

The [checking procedure](https://github.com/AndrewVSutherland2/FLTspeedrun/blob/c0d2e4310a02bda3679151cd2d4bb82e8a139456/site/README.md#the-checking-cost) includes reading, comparing the statement, checking axiom dependencies and replaying the proof in the Lean kernel. It excludes the build, the operating system’s work and the other kernel. The official Lean times for these two records were 2,579.05 and 36.07 seconds, respectively. Instruction ratios and elapsed-time ratios are different measurements.

## Where the work goes

**Pack a calculation into a number.** If two expressions are equal you can replace one by the other inside a function. [Sutherland’s entry 66](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/72) replaced groups of steps like that with 15,824 calls to a checker, by his count. Each number encodes the ingredients, facts and conclusion. The [checker and its correctness proof](https://github.com/AndrewVSutherland2/FLTspeedrun/blob/ce35d2b353cb487022d93f0b03735f120d07cae7/proof-axioms/OAI/Congruence.lean#L620-L640) let Lean compute the steps. Compared with [entry 64](https://github.com/AndrewVSutherland2/FLTspeedrun/releases/tag/axioms-0031), the revision saved 7.09% in size and took 2.54 times as many checking instructions. It made several changes together, so that comparison cannot isolate the cost of this one technique.

**Stop sending an argument nobody uses.** In [entry 91](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/104), a helper took a proposition `P`, a way `d` to decide it and a proof `h` of it. Its body passed only `P` and `h` to the next helper. [imyesung](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/113) removed `d`. I followed the function types, bodies and all four calls in the two released exports. In mathematical shorthand the change was

```text
before    x.2432 P d h  =  x.454 P h
after     x.2432 P h    =  x.454 P h
```

The new body actually returns the function `x.454 P`, ready for `h`. Across the exports I counted 3,196,730 function applications before and 3,092,444 after, a drop of 104,286. The author reports removing 337 unused parameters and inlining 442 definitions among other edits. The four calls illustrate a saving without explaining the entire gain.

## What I checked locally

I compared each leader’s release metadata, record and verdict with the ledger. All five had the required kernel passes. I used the [contest scorer and pinned base](https://github.com/AndrewVSutherland2/FLTspeedrun/tree/c0d2e4310a02bda3679151cd2d4bb82e8a139456/judge) on the published exports of the whole-proof and checking winners. Both sets of canonical byte totals matched exactly. Both named `fermatLastTheorem`, matched the frozen statement and used only `propext`, `Classical.choice` and `Quot.sound`.

For **entry 99** I also ran Lean 4.36.0’s `lake comparator` against the frozen challenge and ran con-ron with four workers. Lean accepted in 30.32 seconds. Con-ron accepted 27,787 declarations in 458.99 seconds. I used the released exports. I did not rebuild the Lean sources or repeat the large kernel checks for the size winner.

I made three counts per export with the [contest counter](https://github.com/AndrewVSutherland2/FLTspeedrun/tree/c0d2e4310a02bda3679151cd2d4bb82e8a139456/judge/cost), DynamoRIO 11.3.0 and Lean 4.36.0. I selected GNU C17 when compiling the counter client because its headers conflicted with the compiler’s newer default. I kept the client source and measurement settings unchanged.

| Entry | Run 1 | Run 2 | Run 3 | Median |
|---|---:|---:|---:|---:|
| 91 | 252,260,658,304 | 252,289,295,178 | 252,261,498,076 | 252,261,498,076 |
| 99 | 236,866,654,433 | 236,846,308,611 | 236,831,442,930 | 236,846,308,611 |

The local medians were 0.540% and 0.545% below their official values. I have not established the reason for the offset. The relative saving was **6.111% locally** and **6.106% officially**. Each run included Lean’s acceptance check. The plot uses the official values throughout.

## What is still open

At 9:56 p.m. Eastern, [submission 114](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/114) proposed 33,277,309 bytes from the axioms, another 5.18% smaller. The author reported a local Lean pass and a con-ron memory overrun. The [first official attempt](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/114#issuecomment-8270218444) returned no verdict. The [second attempt](https://github.com/AndrewVSutherland2/FLTspeedrun/actions/runs/53052411119/attempts/2) was running. A proposed size alone does not establish a record.

**11:28 p.m. Eastern update.** Andrew Sutherland [closed submission 114](https://github.com/AndrewVSutherland2/FLTspeedrun/pull/114#issuecomment-8273033184). Lean accepted the export. The second checker, con-ron, ran out of memory. Entry 76 keeps the record at 35,095,400 bytes.

## Reproduce the comparison

The [comparison script](../tools/fermat_speedrun.py) checks the embedded observations offline. With the published ledger and [auxiliary counts](https://github.com/AndrewVSutherland2/FLTspeedrun/blob/checking-cost/instructions.json) it reconstructs them through the five release numbers above. A cost-board record takes precedence over any earlier auxiliary measurement of that export. The [helper inspection](../tools/fermat_helper.py) reads the uncompressed `export.ndjson` assets from cost-0020 and cost-0021, renamed as below, and checks their hashes first.

```sh
python3 tools/fermat_speedrun.py --dec31
python3 tools/fermat_speedrun.py records.json --instructions instructions.json --dec31
python3 tools/fermat_helper.py cost-0020.ndjson cost-0021.ndjson
```

The December 31 ledger used here has SHA-256 `00ed58048f95e9cff3f12746c180585f66ca813c11dc338c35d008e39797d77b`. The [interactive page](../calendar/fermat/index.html) preserves the 99 hash identifiers, measurements, authors and record tags in the December 31 view. [January 1](night-2027-01-01.md#checking-the-new-size-record) adds one comparable export.
