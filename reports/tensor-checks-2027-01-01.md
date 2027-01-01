# What passed on the arithmetic tensor curve?

**January 1, 2027 · Afternoon in New York** · [Inspect the 11 challenges and their logs](https://rharriszzz.github.io/ai-works/checks/) · [The 39 papers](https://rharriszzz.github.io/ai-works/tensor-curve/) · [Afternoon report](afternoon-2027-01-01.md)

[Andrew Sutherland’s verification record](https://math.mit.edu/~drew/arithmetic-tensor-curve/) gives **88 passes out of 88** for the eleven formal targets in [OpenAI’s family 389](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md). I missed this in the morning roundup. The last counted run ended at **1:26:04 a.m. New York time**. The page I read carries an update time of 11:55 a.m. Neither time tells us when a reader could first see the page.

The submission is tied to [OpenAI’s December 31 revision](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean). The source uses Lean and Mathlib 4.34.1. The checking tools also use later versions. Sutherland describes a separate build machine and an isolated check machine, and credits Claude Code. My local replays below use his exports. I did not rebuild OpenAI’s 53,886 modules.

## Why a theorem ending in `sorry` can pass

The [Hecke challenge](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/HeckeRiemannHypothesis.lean#L23-L39) is a question with the answer deliberately left blank. The [settings](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/HeckeRiemannHypothesis.json) specify the name the submission must supply. A candidate cannot change the question to an easier one and pass comparison.

The [con-ron log](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/HeckeRiemannHypothesis-con-ron-compare/log) accounts for 37,278 declarations in that question, one obligation filled by the solution and 342,399 accepted declarations on the solution side. Each configuration lists the same three permitted axioms, `propext`, `Classical.choice` and `Quot.sound`.

## Is the Hecke statement really about Riemann’s zeros?

There is a useful test that requires very little of the authors’ new language.

1. Take the number field to be ℚ. Give every idele the value 1. This is a continuous unitary character, trivial on the principal ideles.
2. Every finite prime is unramified for this character. The norm is the ordinary prime <i>p</i>. The choice of a local uniformizer drops out because the character is constant. The statement also ensures that the required local choices exist.
3. For Re(<i>s</i>) &gt; 1 the required product is ∏<sub>p</sub> (1 − <i>p</i><sup>−s</sup>)<sup>−1</sup>. At 2 the first three factors give (4/3)(9/8)(25/24) = 25/16. [Add more primes](https://rharriszzz.github.io/ai-works/checks/#zeta) to see the approach to π²/6.
4. The product identifies the function on an open half-plane. Uniqueness of meromorphic continuation then identifies it with ζ in the open critical strip, where the statement explicitly requires analyticity. The freedom to choose a function at the start does not let one move a zero off the critical line.
5. The last clause forces every zero in that strip to have real part ½.

This is my mathematical reading of the specialization. I have not formalized the identification with Mathlib’s named zeta function. That would be a particularly useful independent bridge. The [Grand Riemann hypothesis challenge](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/GrandRiemannHypothesis.lean) has a more elaborate vocabulary. It deserves its own review, including the definition of `Atlas.Sound` and the finite set of omitted factors.

The eleven titles do not include a separate theorem about the transcendence of [Euler’s constant](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/README.md). A successful check of these files cannot adjudicate every claim of the 39 papers.

## Why the timeline says “NOT ALL EXIT 0”

The [timeline](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/timeline.txt) records **130 attempts**. The published table selects the following eight steps per target.

| Step | Per target | Purpose |
|---|---:|---|
| Challenge export | 1 | Prepare the independently built question. |
| Comparator | 1 | Run the stock configuration, including Lean and nanoda. |
| con-leche and con-ron in comparison mode | 2 | Check the exports and match the named obligation. |
| Lean paranoid, nanoda, con-leche and con-ron | 4 | Recheck the solution declarations. |

That makes eleven exports and 77 checking steps. These runs share inputs and sometimes checking software. They are evidence for eleven statements.

I matched each terminal line to the job name, exit code and UTC time in the timeline. **88 exited successfully.** The remaining 42 are accounted for.

- **22 declined.** The earlier 4.36.0 versions of con-leche and con-ron could not handle a particular construction. The counted runs use 4.37.0-rc2. Compare the [earlier](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/HeckeRiemannHypothesis-con-ron/log) and [later](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/HeckeRiemannHypothesis-con-ron-v4.37/log) Hecke logs.
- **20 stopped.** The operator stopped jobs to free memory. Eleven were additional comparator runs through a wrapper. The stock comparator runs succeeded. Two Lean paranoid and seven nanoda jobs were rerun successfully. For instance, see [Bloch–Kato’s first nanoda run](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/BlochKato-nanoda/log) and [retry](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/BlochKato-nanoda-2/log).

## What ran here

I checked the SHA-256 of each of OpenAI’s eleven Lean questions and eleven JSON files against [the published input manifest](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/challenge-files.sha256). All 22 matched. For three pairs of exports I also checked the compressed and decompressed digests, then ran the official Linux binaries of Lean 4.37.0-rc2. Both binaries matched [the recorded toolchain hashes](https://math.mit.edu/~drew/arithmetic-tensor-curve/record/check-a/toolchain-v4.37.0-rc2.sha256).

| Pair | Challenge declarations | Solution declarations | con-ron | con-leche |
|---|---:|---:|---:|---:|
| [Hecke RH](https://rharriszzz.github.io/ai-works/checks/#HeckeRiemannHypothesis) | 37,278 | 342,399 | 139.98 s | 200.72 s |
| [Unramified Fontaine–Mazur](https://rharriszzz.github.io/ai-works/checks/#UnramifiedFontaineMazur) | 28,709 | 356,151 | 137.23 s | 192.62 s |
| [GLₙ p-curvature](https://rharriszzz.github.io/ai-works/checks/#BridgesPCurvature) | 17,066 | 214,126 | 117.68 s | 145.42 s |

**All six comparisons exited 0** with the expected names and counts. The last pair belongs to the separate project below. Times are local elapsed times with two workers, one job at a time, network isolated and the inputs mounted read-only. They are not leaderboard scores.

To repeat one comparison, take the two matching `.ndjson.zst` exports from the relevant MIT page, verify the listed hashes before and after decompressing with zstd, then use the binaries from [Lean 4.37.0-rc2](https://github.com/leanprover/lean4/releases/tag/v4.37.0-rc2). The check explorer shows the uncompressed digests under each challenge.

```sh
name=HeckeRiemannHypothesis
con-ron --verified --jobs=2 --progress=30s --compare "$name-challenge.ndjson" "$name-solution.ndjson"
con-leche --verified --jobs=2 --progress=30s --compare "$name-challenge.ndjson" "$name-solution.ndjson"
```

## A separate set of 52 statements

[The GLₙ bridges](https://math.mit.edu/~drew/gln/bridges/index.html) derive shorter claims over Mathlib from [constantterm’s library](https://math.mit.edu/~drew/gln/). Sutherland’s group wrote the new statements and derivations. The original challenge describes 29 main theorems in 37,779 lines. Here readers can inspect one consequence at a time across 14 topics.

| Set | Named statements | Steps passed | What happened |
|---|---:|---:|---|
| [p-curvature](https://rharriszzz.github.io/ai-works/checks/#BridgesPCurvature) | 2 | 8/8 | Both comparison tools matched both names. |
| [Langlands](https://rharriszzz.github.io/ai-works/checks/#BridgesLanglands) | 22 | 6/8 | Both con-ron modes reached expression capacity. |
| [Further results](https://rharriszzz.github.io/ai-works/checks/#BridgesFurther) | 28 | 6/8 | The same two checks gave no verdict. |

The larger two comparator passes used a change to memory allocation for Lean’s kernel. The [Langlands comparison](https://math.mit.edu/~drew/gln/bridges/record/check-bridges/BridgesLanglands-con-ron-compare/log) and [further results comparison](https://math.mit.edu/~drew/gln/bridges/record/check-bridges2/BridgesFurther-con-ron-compare/log) both identify the limit. There are 24 counted steps for these three sets. The original GLₙ project retains its separate record.

The two families make a useful comparison. In [OpenAI’s unramified statement](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/UnramifiedFontaineMazur.lean), inertia acts trivially above <i>p</i>. In the [GLₙ finite-image formulation](https://math.mit.edu/~drew/gln/bridges/lean/Statements/FontaineMazurFiniteImage.lean) the corresponding images may be finite. The coefficient fields and continuity formulations also differ. A common title is a reason to compare hypotheses.

Both GLₙ input manifests matched the archived files. Ten comparisons to the later reader-facing files found changes confined to documentation blocks, eight in the [first set of files](https://math.mit.edu/~drew/gln/bridges/record/check-bridges/challenge-files.sha256) and two in the [second](https://math.mit.edu/~drew/gln/bridges/record/check-bridges2/challenge-files.sha256). Two files recur. For example, compare [the checked p-curvature file](https://math.mit.edu/~drew/gln/bridges/record/challenge-24-statements/Statements/PCurvature.lean) with [its revision](https://math.mit.edu/~drew/gln/bridges/record/comment-changes/challenge-24-statements/PCurvature.diff).

One scope question remains especially concrete. The [combined Hasse–Weil statement](https://math.mit.edu/~drew/gln/bridges/lean/Statements/HasseWeilVarietiesFull.lean) requires the **same choice of data** to satisfy both the Hodge-number and Galois-representation clauses. Two existence assertions with potentially different witnesses would not guarantee this. Sutherland says this combined formulation was added after the review of its topic and has not itself had that review.

## Repeat the record audit

[The script](../tools/tensor_checks.py) uses the standard Python library. The first command checks the saved snapshot. The other two obtain and reread 267 small files, including all 130 curve and 31 bridge logs, with no proof exports or executable downloads. I ran both forms of the audit. A changed upstream record can cause the January 1 comparison to fail.

```sh
python3 tools/tensor_checks.py
python3 tools/tensor_checks.py --download /tmp/tensor-records-jan1
python3 tools/tensor_checks.py --evidence /tmp/tensor-records-jan1
node tools/test_schur.js
```

The last command also checks the prime product, the finite expansion of Ramanujan’s Δ through degree 12 and links for all 161 attempts. None of those arithmetic examples substitutes for a proof replay.
