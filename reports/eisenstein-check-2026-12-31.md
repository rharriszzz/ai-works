# Why a minus sign at two matters

**December 31, 2026** · [Evening digest](evening-2026-12-31.md) · [Chris Oglaza’s proposal](https://github.com/constantterm/gln/pull/286) · [The Lean file](https://github.com/constantterm/gln/blob/5587c8e0fe43cabf10e802decb7e87d7d923ccee/Examples/EisensteinCM.lean) · [Try the arithmetic](../tools/evening_31.py)

**What can an example test in a proof of Langlands reciprocity?** There are several ways to describe the same arithmetic information. If a sign or power is wrong when you switch descriptions, small primes make it easy to see. This example also illustrates how a perfectly good character can fail to meet a special requirement of a larger argument.

## Two turns of a triangle

Let ω be a complex cube root of unity other than 1. Multiplication by ω is a 120° turn. Multiplication by ω² gives a second turn. The three starting points z, ωz and ω²z have **the same cube**.

An Eisenstein integer has the form a + bω for ordinary integers a and b. Its squared distance from zero is a² − ab + b². Require a + b to be 1 modulo 3. This selects one sign, and the three rotations still qualify. That is the reason cubing gives a well-defined answer in the example.

Write δ = 1 + 2ω, so δ² = −3. Here are the pairs Oglaza uses.

| Squared distance | Two representatives | Cubes | Sum |
|---:|---|---|---:|
| 7 | 3 + ω and 2 − ω | 10 ± 9δ | 20 |
| 13 | 4 + 3ω and 1 − 3ω | −35 ± 18δ | −70 |

My [enumeration](../tools/evening_31.py) uses 4p = (2a − b)² + 3b² and the same identity with a and b interchanged. So testing both coordinates up to √(4p/3) in absolute value suffices. The six choices at each prime yield two different cubes after rotations are identified.

If the cubes are u and v, multiply (1 − uX)(1 − vX). The middle coefficient is the **negative** of the sum. The final coefficient is the cube of the prime. That gives 1 − 20X + 343X² and 1 + 70X + 2197X². Dividing each cube by the cube of the square root of the prime makes its absolute value 1. The final coefficients both become 1.

## Where the other sign enters

No Eisenstein integer has squared length 2. The prime 2 stays prime. The generator here is −2, of norm 4, so cubing gives −8. Its normalized value is −8/(√4)³ = **−1**. With residue degree two the variable enters as X². The factors are 1 + 8X² and 1 + X².

A single exception would have little force against an “almost all” requirement. The [inert-place theorem](https://github.com/constantterm/gln/blob/5587c8e0fe43cabf10e802decb7e87d7d923ccee/Examples/EisensteinCM.lean#L1235-L1241) gets that same −1 at primes as large as you like.

Oglaza explains why this causes trouble for the [particular auxiliary character](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Functoriality/SmallRank/AutomorphicForms/Definitions/HypothesisBundles.lean#L243-L248) used elsewhere. The required value is +1 at almost all places fixed by conjugation. Identifying that condition with the local sign uses additional mathematics outside this example. There is a second mismatch at infinity, where an odd power and the required even powers differ already at −1.

The example uses existing definitions. It supplies no global transfer theorem. Oglaza credits Codex. [MIT’s checks of the larger project](https://math.mit.edu/~drew/gln/) are separate.

## What I checked

I used [the one-file proposal at 5587c8e0](https://github.com/constantterm/gln/blob/5587c8e0fe43cabf10e802decb7e87d7d923ccee/Examples/EisensteinCM.lean) on [base 9924a353](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) with Lean 4.34.1 and the pinned [Mathlib d13f23b7](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612). The example had SHA-256 `7c9a40124c80210c037fb58968baba86e69517607d213b8b87d9438158ed35d0`.

**Limits of this build.** The original imports filled the available memory and made compilation very slow. I prepared a second copy with narrower imports. The [reproduction script](../tools/eisenstein_replay.py) records every difference and checks fingerprints for all 124 original and adapted files. I replaced 21 imports of all of Mathlib with lists of modules and added individual imports to dependencies as needed. In [FiniteIwasawaMinors, line 200](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Functoriality/SmallRank/AutomorphicForms/PoincareSeries/FiniteIwasawaMinors.lean#L194-L200), the preceding line already closed the goal with these imports, so I removed one trailing `rfl`. I raised two elaboration limits on `FiniteDifferences`. All theorem statements stayed intact.

The 123 dependencies compiled. I compiled the example itself **unchanged**, with warnings treated as errors, and replayed that module with Lean’s kernel checker. The [eight exports](../tools/check_exports.py) include the comparison of ideals with idèles, the unitary condition, the cubes, the local values, both sets of reciprocal polynomials and the unbounded family of inert primes. The local condition includes existence of a uniformizer and checks every choice with that norm.

Nanoda accepted **71,983 declarations** in their combined dependencies. The three permitted axioms were propositional extensionality, classical choice and quotient soundness. The 536,699,891-byte export here had SHA-256 `2e4c3bf0fc4a61e84268f7e6e1787625317730cd69323d76ede740452fc8494c`. This checks the eight named statements in the adapted build. The contributor reports a separate audit of 131 declarations.

### Reproduction

Use a fresh working directory. Set `GLN` to the source at 5587c8e0, `M` to a separate Mathlib checkout at the pinned revision with dependencies under `.lake/packages` and `DIGEST` to this repository. Use absolute paths, the pinned Lean toolchain, [lean4export and Nanoda](eleven-check-2026-12-31.md). No objects from GLₙ are required. To inspect the changes without compiling, add `--prepare-only` to the first Python command and stop after it.

```bash
set -euo pipefail
export LEAN_NUM_THREADS=1
ulimit -s 65536
(cd "$M" && lake exe cache get Mathlib)
deps=$(find "$M/.lake/packages" -mindepth 1 -maxdepth 1 -type d -printf '%p/.lake/build/lib/lean:')
export LEAN_PATH="$M/.lake/build/lib/lean:$deps$(lean --print-prefix)/lib/lean"
python3 "$DIGEST/tools/eisenstein_replay.py" "$GLN" reduced
cd reduced
export LEAN_PATH="$PWD/.lake/build/lib/lean:$LEAN_PATH"
python3 "$DIGEST/tools/check_exports.py" eisenstein ../checked
```
