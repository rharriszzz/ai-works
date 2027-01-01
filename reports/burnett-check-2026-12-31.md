# How much time can a closed universe give one observer?

**December 31, 2026** · [Evening digest](evening-2026-12-31.md) · [Vemprala, version 2](https://hexagonmath.org/2612.13566v2) · [Source bundle](https://hexagonmath.org/src/2612.13566v2) · [Burnett’s question](https://arxiv.org/pdf/gr-qc/9409011#page=1)

**All nine statements passed two proof checkers here.** The two conclusions that matter assert the existence of examples with arbitrarily long timelike curves, one for each proposed spatial topology. A physicist still has to judge the passage from the older question to the precise definitions. Here is what to look at.

## What a clock would do

In a closed universe you can set out around space without ever meeting an edge. Why should that put a bound on how long a clock can run? Gregory Burnett got a bound in spherical symmetry, under restrictions on energy and pressure. A three-sphere as the shape of a spatial slice leaves considerable freedom in its **geometry**. It need never be round.

In [the construction](https://hexagonmath.org/pdf/2612.13566v2#page=3), imagine two circular directions at each point along a meridian. At the ends a circle closes up. Which circles close determines which of the two spaces you get. In the part of the universe occupied by the long-lived observer, one circle shrinks and the other expands. Their joint area grows. Light from near the ends cannot reach this observer in the time available to it. The construction supplies the geometry near the ends only for a short interval around the initial slice.

For an observer staying at the centre, with fixed angles, [section 7](https://hexagonmath.org/pdf/2612.13566v2#page=13) gives the clock rate

$$
\frac{ds}{dT}=e^{-a_*}(1-T)^{-p},\qquad p=100{,}000{,}000.
$$

Try timing two successive intervals. Let the first run from 1 − 2r to 1 − r and the second from 1 − r to 1 − r/2, with 0 < r ≤ 1/4. Match the points of the intervals by halving the distance to 1. The second interval is half as wide. At every matched point the clock runs 2ᵖ times as fast per unit of T. **Elapsed time multiplies by 2⁹⁹⁹⁹⁹⁹⁹⁹**, about [30.1 million orders of magnitude](../tools/evening_31.py). The constant cancels.

Compressing the coordinate axis is easy. The hard part is finding a metric that gives these elapsed times while satisfying the energy and pressure inequalities everywhere, including where the circles close.

## What I checked in the statements

In the restored project, start with `Burnett/Statement.lean`, then read `Burnett/Defs.lean` and the imported ATLAS definitions. The two targets are `Burnett.Target_S3` and `Burnett.Target_S1xS2`.

- Both require a connected smooth four-dimensional spacetime without boundary, Hausdorff and second countable. A smooth injective spacelike immersion of the standard S³ or S¹ × S² has a Cauchy surface as its image. The domain is compact. The Cauchy condition uses inextendible timelike curves.
- The Einstein tensor is computed from the metric and curvature without adding a cosmological term. A Lorentz frame must exist at every point. In **every** such frame the tensor evaluated on two future timelike vectors must be nonnegative, and on a spacelike vector paired with itself it must also be nonnegative. The existence requirement prevents a vacuous test.
- Given **any** real bound L, the same spacetime admits a smooth future timelike segment with integrated proper time greater than L. That quantifier order matters. Varying the universe with L would be much easier.
- The remaining seven targets cover two inequalities, algebra, a curvature calculation and three controls. Flat spacetime passes both energy tests. A specified conformal rescaling passes the energy test and fails the pressure test. A different rescaling fails the energy test.

[Section 9.5](https://hexagonmath.org/pdf/2612.13566v2#page=17) spells out differences. For example, the paper cites the equivalence of two definitions of Cauchy surface. It appeals to continuity to extend a timelike inequality to null vectors. These bridges are outside the formal proof. The single infinite geodesic, strict inequalities, symmetry and details of the metric are stronger claims in the exposition. The second construction does not have a complete formal proof.

**Two different extension questions matter.** The paths used to test the Cauchy property are inextendible within the given spacetime. The spacetime itself can be enlarged. The paper even shows how to widen the cone a little. The question with an inextendible spacetime remains open. The result specifies no material that produces the stress tensor. It carries no prediction for our own universe.

## Repeating the check

The submission credits Claude Fable 5.2 and GPT-6.3 Astra through Codex and records no human understanding of the argument at submission. I used its second version, Lean 4.36.0 and Mathlib [fc4f59e5](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842). I checked all nine package revisions. The project reconstructs the third-party files from [ATLAS](https://github.com/facebookresearch/atlas-lean/tree/708a927117120ecc5610bfd3adc584d71075c265) and [two excerpts from a proposed addition](https://github.com/facebookresearch/atlas-lean/pull/35794). All 91 packed files and 25 external files matched the supplied manifest. The reading copies matched the unpacked sources.

Set `DIGEST` to the absolute path to this repository. Start in the source bundle directory containing `unpack.py`. Use an empty project destination and the matching Lean toolchain.

```sh
python3 unpack.py project
python3 fetch_third_party.py project
python3 checks/check_formulas.py > reproduced.txt
cmp checks/output.txt reproduced.txt
cd project
sha256sum -c ../MANIFEST.sha256.txt
lake exe cache get $(rg '^(public |meta |private )*import Mathlib\.' Burnett atlas --no-filename | grep -oE 'Mathlib(\.[[:alnum:]_]+)+' | sort -u)
lake build Burnett.Check1 Burnett.Check2 Burnett.Check3
lake env python3 "$DIGEST/tools/check_exports.py" burnett ../burn-export
```

The formula program supplied by the author produced **23 passes** and a byte-for-byte match, including the 200 exact comparisons of Einstein tensor formulas. This reruns the author’s computation. My interval comparison above is a separate calculation.

A single combined replay of the three module trees terminated with status 139 without a diagnostic. I retried **one module per process**. Each of 82 Burnett modules and 13 ATLAS modules returned success and a line announcing replay of the requested module. To repeat this part, run the following from the built project.

```sh
lake env python3 - <<'PY'
from pathlib import Path
import subprocess
base = Path('.lake/build/lib/lean')
names = sorted('.'.join(p.relative_to(base).with_suffix('').parts)
               for p in base.rglob('*.olean'))
assert len(names) == 95
for name in reversed(names):
    log = subprocess.check_output(['leanchecker', '--verbose', name],
                                  stderr=subprocess.STDOUT, text=True)
    assert 'replaying ' + name in log.splitlines(), name
print(len(names), 'modules replayed')
PY
```

The [export check](../tools/check_exports.py) used the toolchain’s `leanexport` and `nanoda_bin`. Nanoda accepted **54,456 declarations** with just propositional extensionality, classical choice and quotient soundness permitted. I checked the nine printed names and their target types. This checks proof terms independently of Lean’s kernel, using the same definitions.

The export here contained 416,851,049 bytes. Its SHA-256 was `f9cd8b851a18c2fdb478a1ba414ba684ebacbdb9020a6faa80d1a99d36604b49`. The count covers dependencies shared by all nine results.
