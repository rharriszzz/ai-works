# Checking ten statements about a power-law Big Bang

**December 31, 2026** · [Morning report](morning-2026-12-31.md) · [Paper, v2 section 1.5](https://hexagonmath.org/pdf/2612.12810v2#page=6) · [Source archive](https://hexagonmath.org/src/2612.12810v2)

**All ten statements compiled.** Starting with a clean project build, I checked Sai Vemprala’s second version with Lean 4.36.0, replayed the 60 project modules used by the four checks, then exported the ten theorems and their dependencies. Nanoda 0.4.17, a separate type checker, accepted 48,240 declarations. The only axioms in the export were `propext`, `Classical.choice` and `Quot.sound`.

## What did the check say?

In this formulation, extending spacetime into the past requires a smooth, injective, metric-preserving map into a smooth Hausdorff manifold of the same dimension. The larger space has a continuous Lorentzian metric. A smooth timelike curve must enter the model from a boundary point, with increasing cosmological time on the inside.

The point of allowing a continuous metric is that a test involving second derivatives can break down well before continuity does. The question is whether spacetime could still be joined across the boundary under this weaker requirement.

| Source | Theorems exported | What to look for |
|---|---|---|
| `Check1` | `check_null_limit`, `check_conformal_time`, `check_friedmann`, `check_gap` | Three supporting estimates and the factor 6/5 for the two cases in three space dimensions |
| `Check2` | `check_calib_minkowski`, `check_calib_two_dim` | Two positive examples of extendibility. Ordinary flat spacetime restricted to positive time passes, as does a one-dimensional spatial model with scale factor √t. |
| `Check3` | `check_flat`, `check_flat_friedmann` | The flat power-law result and its application to a flat Friedmann model with radiation |
| `Check4` | `check_hyperbolic`, `check_spherical` | The negative and positive spatial curvature models |

The contrast between `check_calib_two_dim` and `check_flat` is particularly instructive. Both allow a scale factor √t. With one spatial dimension the first constructs an extension. With two or more the second excludes one.

For all three spatial geometries the common assumptions are at least two space dimensions, a positive twice continuously differentiable scale factor on t > 0, and a(t)/tᵖ tending to a positive finite constant as t approaches zero from above, with 0 < p < 1. I inspected those quantifiers in `Statement.lean` and the extension and past-boundary definitions in `Defs.lean`. The paper reports AI review of the translation. A human expert still needs to assess it.

**Two proof routes.** The paper compares the volume of a causal diamond to the time between its tips. The formal proof of inextendibility uses a relation among separations for three points on a light ray and two comparison points. The limiting separations violate a determinant identity that would be necessary in the extension. The formal proof of the separate 6/5 bound uses analytic and polynomial estimates. The identification of its two integrals with the intended geometric quantities is discussed in `AUDIT.md` outside the formal proof.

## Reproduction notes

The [v2 archive](https://hexagonmath.org/src/2612.12810v2) I received had SHA-256 `10de85f34a86b5dfc8113957b319100062e026cac15786b2a131aa01dcfdccef`. Both statement digests and the eleven other frozen-file digests matched. The archived `reference/paper.tex.txt` supplies the bytes listed under `reference/paper.tex`. The two statement files total 216 lines.

I used the [official Lean release](https://github.com/leanprover/lean4/releases/tag/v4.36.0) at `611c117b`. All nine dependencies matched the manifest before and after the build, including [Mathlib](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842). I used Mathlib’s cache for the imported libraries. I built the project sources directly. The archive’s extra `Smoke.lean` only tests that 2 + 2 = 4. The four checks omit it.

From a fresh copy of `anc/lean` with the specified toolchain on the path and dependencies at the pinned revisions, these commands reproduce the main checks. The replay loop uses one process per module. An initial attempt at replaying the entire directory in one invocation exited with signal 11. All 60 separate invocations returned zero with an increased stack limit.

```bash
set -euo pipefail
export LEAN_NUM_THREADS=3
lake exe cache get $(awk '/^import Mathlib/{print $2}' BigBang/*.lean | sort -u)
lake build BigBang.Check1 BigBang.Check2 BigBang.Check3 BigBang.Check4
ulimit -s 65536
for path in .lake/build/lib/lean/BigBang/*.olean; do
    module=$(basename "$path" .olean)
    LEAN_NUM_THREADS=1 lake env leanchecker --verbose "BigBang.$module"
done
grep '^theorem check_' BigBang/Check*.lean | cut -d' ' -f2 > list.txt
test "$(wc -l <list.txt)" -eq 10
lake env leanexport BigBang.Check1 BigBang.Check2 BigBang.Check3 BigBang.Check4 \
  -- $(cat list.txt) > targets.ndjson
```

My export had 6,215,522 lines and 334,105,165 bytes. I used this configuration to print the ten types and the axioms as a further check on what was exported.

```bash
python3 - <<'PY'
import json
from pathlib import Path
config = dict(export_file_path="targets.ndjson",
              permitted_axioms=["propext", "Classical.choice", "Quot.sound"],
              unpermitted_axiom_hard_error=True, nat_extension=True,
              string_extension=True, print_success_message=True,
              pp_output_path="results.txt", pp_options={"proofs": False},
              pp_declars=Path("list.txt").read_text().split())
Path("results.txt").touch()
Path("pp.json").write_text(json.dumps(config))
PY
nanoda_bin pp.json
grep -E '^(theorem|axiom) ' results.txt
```

Nanoda reported `Checked 48240 declarations with no errors`. The first run had passed type checking but could not print the axioms without a destination. The rerun above produced the ten expected types and three axioms. The Lean build had warnings including formatting, old import style and an unused tactic. All ten `#print axioms` results agreed.

## Checking the numerical claim separately

I compared the revised Python programs with those from the [previous check](night-2026-12-30.md). The main script raises the pass condition from 9/8 to 6/5. Both versions already printed results for both thresholds. The executable logic for the other six rows is unchanged.

Running both v2 scripts again under Python 3.14.4 reproduced all eight rows, with only the interpreter version line differing from the archived outputs. The certified factors rounded down for radiation and dust were **1.250458** and **1.236061**, respectively. Either clears 1.2. The two later preprints on [inhomogeneous conformal models](https://hexagonmath.org/2612.12931v1) and [focusing Kasner-like models](https://hexagonmath.org/2612.13116v1) are outside this check.
