# Picking the rule and carrying it out

**December 31, 2026** · [Evening digest](evening-2026-12-31.md) · [Tejasvi Singh Tomar’s paper](https://hexagonmath.org/2612.13507v1) · [Data and proofs](https://doi.org/10.5281/zenodo.25834537) · [Code](https://github.com/tejasvi/skills-with-proof)

**For one number, give the public model the instructions. For fifty numbers, the added program often wins.** That is the trade in the library experiment. It is also a good way to see what the proof does.

Suppose a party needs one table per twelve people. Qwen3-4B writes a short program for the rule. The compiler turns a restricted computation into extra layers. The model must decide when to call it, supply the input and mark the call with a special token. Even a perfect implementation of the program would do no good if the model chose a rule for calculating postage.

## The failures are informative

[Table 1](https://hexagonmath.org/pdf/2612.13507v1#page=3) distinguishes writing a program, installing it, getting the program right and using it correctly in context.

| Test | Rules | Installed | Programs right | New requests right, modified | New requests right, public |
|---|---:|---:|---:|---:|---:|
| Everyday rules, first set | 50 | 15 | 13 | 88.6% | 88.6% |
| Everyday rules, second set | 50 | 32 | 31 | 75.3% | 84.1% |
| Number formats | 132 | 99 | 98 | 54.2% | 82.1% |

These request percentages use different denominators from the program counts. They are the main comparison before a later correction. The public model gets all the rules and can use thinking tokens. The modified model gets a list of names. It often picks the wrong one.

The first test missed its goal. In 24 cases the installation software could not store a correct function. After a repair the authors tested **different** rules, counting 31 successes out of the 34 rules the software could express. The library gets its own row because the rules come from an existing package. One should not read down the table as a learning curve.

## Can an output limit explain the batch result?

I checked the two archive checksums and 2,912 and 923 internal file hashes, then ran the supplied `python3 recompute.py 2` in `experiment/`. All six main rows, including the corrections, reproduced from the saved answers. I also wrote [a separate parser](../tools/skills_batches.py). It joins each question by ID, verifies the same 50 input-answer pairs on both sides and checks the outputs without loading the study’s grading code. It counts a batch as successful only if all 50 requested answers appear correctly. The two output formats differ. The public model gets credit regardless of row order.

| Batches of 50 | Total | Modified all right | Public all right | Public hit token limit | Modified over 4,096 |
|---|---:|---:|---:|---:|---:|
| First set | 30 | 20 | 15 | 1 | 0 |
| Second set | 64 | 53 | 23 | 0 | 0 |
| Library | 99 | **89** | **19** | 28 | 19 |

Two ways to check the library result.

* Give the public model credit for **every** response cut at the 24,576-token limit. Even this optimistic score is 47 out of 99.
* Remove a pair whenever the public response was cut or the modified model’s prompt and continuation together ran past 4,096 tokens. Five pairs hit both conditions. Among the remaining **57 pairs**, both succeeded 19 times, only the modified model succeeded 31 times and neither succeeded seven times. There were no wins for the public model alone. In the second set, one batch went the other way.

The second comparison selects on the outputs after the fact. It is a sensitivity check. The two length limits have different meanings, and meeting a length bound alone cannot establish that a particular hardware run satisfies the theorem. The paper distinguishes single-text arithmetic tests with plain attention from batched experiments with faster attention. I did not rerun inference or training.

To repeat this comparison from the digest root, pass the extracted `experiment` directory to `python3 tools/skills_batches.py`. The script reads 193 pairs of stored batches.

## What the eleven Lean results buy

I read `VC/Statement.lean` and `VC/Final.lean`. In particular, `VC.main` compares **two valid files on the same text**, with the same host and reading machinery. In the allowed domain, if the same set of programs is called, the logits agree bit for bit at every position. A logit is the score assigned to a possible next token. Changing the menu in the prompt changes the text. That can change which program is called.

`VC.correct` says that when a called program produces an answer its answer token gets the unique highest score. Another theorem compares ordinary text with the public model on its original output rows. It adds an assumption about how the machine multiplies matrices. The paper’s application allows at most 4,096 tokens, at least 17 before the first mark and restrictions on the other tokens. The arithmetic contract, host certificates and assumptions about reading a call are substantive inputs.

I built the **109 local modules** feeding the general result, using Lean 4.35.0-rc3 and Mathlib [c55e6e78](https://github.com/leanprover-community/mathlib4/tree/c55e6e786f49471c72fbddbec5415808896aec1e). The original umbrella import put too much pressure on memory. I stopped that build and used a separate copy with two import edits. No proof body or statement changed. The eleven axiom reports matched the archived reports after removing timing and return-code lines. [Nanoda](../tools/check_exports.py) checked 22,946 declarations with only propositional extensionality, classical choice and quotient soundness permitted. The export was 165,394,387 bytes here, SHA-256 `52106a8636daa213ce3ab9ddf842615ebfb4a379b30808acd5eadf2f29d9c1f8`.

This is a check of the general result with narrower imports. It does not instantiate all the assumptions for a specific saved model or verify the entire chain from a natural-language instruction to a useful answer.

## Reproducing the import edits

Start in a **fresh copy** of `proofs/lean` from the archive, with the pinned Lean toolchain active and `DIGEST` pointing to this repository. The following checks the original import locations before editing them.

```sh
python3 - <<'PY'
from pathlib import Path
p = Path('src/NetSem/B16.lean')
s = p.read_text()
assert s.count('\nimport Mathlib\n') == 1
imports = """import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Tauto
import Mathlib.Algebra.BigOperators.Field"""
p.write_text(s.replace('\nimport Mathlib\n', '\n' + imports + '\n'))
p = Path('src/Cert/BlockOKThm.lean')
s = p.read_text()
line = 'import Cert.BlockChk\n'
assert s.count(line) == 1
p.write_text(s.replace(line, line + 'import Mathlib.Data.List.GetD\n'))
PY
export LEAN_NUM_THREADS=1
lake exe cache get Mathlib
lake build VC.Final
lake env lean src/VC/Final.lean
lake env python3 "$DIGEST/tools/check_exports.py" skills ../checked
```

The paper discloses generative AI assistance in programming, analysis and writing. The model studied in the experiment is Qwen3-4B. The two roles are separate.
