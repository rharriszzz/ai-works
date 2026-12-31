# Why the Earth–Moon answer is now between nine and eleven

**December 31, 2026** · [Colour the two maps](https://rharriszzz.github.io/ai-works/earth-moon/) · [Afternoon report](afternoon-2026-12-31.md) · [Jan Volec’s preprint](https://hexagonmath.org/2612.13496v1) · [Proof archive](https://doi.org/10.5281/zenodo.25842339)

**Lean and Nanoda both accepted the statement 9 ≤ χ₂ ≤ 11.** Volec supplied the proof that eleven colours always suffice. I wrote [a separate Lean proof](../tools/NineColours.lean) of the lower bound using the playable drawings of Thom Sulanke’s 1973 example. The exact value remains open.

## What is being coloured?

Give each country one piece of land on Earth and one on the Moon. A shared border on either map forbids the same colour. In graph language there are two planar graphs on the same set of vertices. The objects being coloured are the vertices of their union. Allowing both pieces on the same map changes the problem.

I paid particular attention to `audit/Plain.lean` in the [ZIP file](https://zenodo.org/api/records/25842339/files/Earth-Moon-Eleven-zenodo.zip/content). Its statement uses the standard types for graphs, real coordinates, intervals, continuous maps and colours. I also read the type printed independently by Nanoda.

* Each of the two layers places the vertices at distinct points of the real plane. Each layer chooses its own placement.
* A continuous curve on the unit interval joins the endpoints of each edge. It must miss every other vertex. Edges with four distinct endpoints must be disjoint.
* The conclusion gives **one function** from the vertex set to the eleven colours. It separates the ends of every edge of either layer.

This covers ordinary plane drawings. There is no assumption that the two layers already admit compatible colourings. The finite supremum `EM.chi₂` ranges over all sizes, with no cap on the number of countries. The separate theorem `plane_union_eleven` even allows infinite vertex sets.

## The step that lowers twelve to eleven

On any n ≥ 3 selected vertices a plane graph has at most 3n − 6 edges. Two layers together therefore have at most 6n − 12. Nine vertices cannot all be mutual neighbours in the union. This last fact has [a short independent proof by Ahmad Biniaz](https://doi.org/10.7155/jgaa.00582).

Volec’s stronger theorem says that if a finite graph has no nine-clique and **cannot** be coloured with eleven colours, some induced subgraph on n ≥ 2 vertices must have at least 6n − 8 edges. That is four more than the two maps can supply. For n = 2 it asks for four edges where there can be at most one.

The hard work lies in forcing that dense subset. The [paper](https://hexagonmath.org/pdf/2612.13496v1#page=2) studies minimal obstructions where vertices have individual lists of allowed colours. The formal proof also has to get from actual drawings to the graph restrictions. It uses a parity argument to exclude two forbidden minors and a finite case analysis to exclude a nine-clique across the layers. The dependency audit shows the main theorem uses the general list argument. A separate pentagon check concerns the appendix.

A further consequence is a set of at least ⌈n/11⌉ countries with no shared borders on either map. Take the largest colour class. This gives the requested improvement over 1/12 in [question 4 of the 2018 problem list](https://web.math.princeton.edu/~pds/barbados18/openproblems2018.pdf).

## Why eight never works in the game

The first six countries all touch each other across the two maps. Each also touches all five remaining countries. Those five form an odd ring, so they need three colours of their own. Six plus three gives nine.

The graph alone leaves a geometric question. Can these 50 borders actually be drawn on two planes? I chose a partition with 23 edges on Earth and 27 on the Moon. The [integer check](../tools/earth_moon.py) counts zero crossings and, with the first six colours fixed, zero finishes with eight colours and 30 with nine.

The Lean file proves that the two straight-line drawings satisfy the archive’s `EM.Drawing` conditions. For each pair of unrelated edges, one supporting line leaves both ends of the other edge strictly on the same side. The determinant varies linearly along a segment, so this finite sign check works at every real point on the edge. The file then exhibits a nine-colouring and proves that the first eight vertices would exhaust all eight colours in an eight-colouring. The last three vertices force a contradiction.

The [tests](../tools/test_afternoon_31.py) match the Lean coordinates, edge masks and explicit colouring to the Python data and match the Python drawings to the browser. The combined statement uses Volec’s own definition of χ₂.

## What ran

| Check | Local result |
|---|---|
| Integrity | ZIP SHA-256 `69127c4df388ac3d2677c2648bb553e2663bd5e4c6fcdd0eb91bf0921aa11421`. All 108 supplied files apart from the manifest agree with it. Two manuscript entries are missing. |
| Source build | 59 of 59 project modules compiled from source with [Lean 4.34.1](https://github.com/leanprover/lean4/releases/tag/v4.34.1). All nine dependency revisions matched, including [Mathlib](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612). |
| Project audit | 3,085 local constants, 2,387 theorem declarations, 30 axiom reports. The trace of `EM.chi₂_le_eleven` reached 2,488 local constants in 57 modules. The inspection log matched the supplied one byte for byte. |
| Lean kernel | Fresh replay of EarthMoon passed. Plain, Sparse and Pentagon compiled and replayed separately. The local NineColours module also passed replay. |
| Auxiliary Python check | 39 patterns, 659 subtree claims, 14,009 forks, 5,873 symmetry leaves, 856 five-clique minor leaves and 7,281 complete bipartite minor leaves. The log matched. |
| Nanoda, seven archive statements | 18,931 declarations accepted. The export included the bound, the drawing and minor formulations, the plain theorem, the two density statements and the separate pentagon check. |
| Nanoda, two local statements | 19,276 declarations accepted, including dependencies of the upper bound. The printed types give chromatic number nine for the example and both inequalities for χ₂. |

The two exports overlap. Both report just `propext`, `Classical.choice` and `Quot.sound` as axioms. This is evidence about the precise formal statements. The [Hexagon submission](https://hexagonmath.org/2612.13496v1) credits ChatGPT 6.3 and records no human understanding of the argument at submission. I have not reviewed every step of the prose proof.

## Reproduction and an archive issue

The [record](https://zenodo.org/api/records/25842339) became available during this check. The ZIP omits `paper/Earth-Moon-Eleven.pdf` and `paper/Earth-Moon-Eleven.tex` even though both appear in `SHA256SUMS`. Consequently `verify.sh` stops on its first command. The [Hexagon PDF](https://hexagonmath.org/pdf/2612.13496v1) and [source](https://hexagonmath.org/src/2612.13496v1) have different hashes from the listed copies. I left the missing documents out, checked the exact list of omissions and ran the proof steps separately.

For a clean extraction, set `digest` to the absolute path of this repository. Start inside `EarthMoonRevised`. These commands use the package’s normal Lake environment. My run reused the same pinned dependencies in an isolated build directory with their paths supplied through `LEAN_PATH`.

```bash
set -euo pipefail
python3 - <<'PY'
from pathlib import Path
from hashlib import sha256
expected = {line.split()[1]: line.split()[0] for line in Path('SHA256SUMS').read_text().splitlines()}
missing = {p for p in expected if not Path(p).is_file()}
assert missing == {'paper/Earth-Moon-Eleven.pdf', 'paper/Earth-Moon-Eleven.tex'}
assert len(expected) - len(missing) == 108
for p in expected.keys() - missing:
    assert sha256(Path(p).read_bytes()).hexdigest() == expected[p], p
PY
export EM_JOBS=2 LEAN_NUM_THREADS=2
ulimit -s 65536
lake exe cache get $(cat audit/mathlib-imports.txt) Mathlib.Tactic.Linarith Mathlib.Tactic.Ring Mathlib.Tactic.FunProp Mathlib.Data.Fin.VecNotation
lake env python3 check.py --replay
lake env python3 audit/supplements.py
python3 audit/tree.py
cp "$digest/tools/NineColours.lean" .
lake env lean -j2 -o .lake/build/lib/lean/NineColours.olean NineColours.lean
lake env leanchecker -v NineColours
lake env python3 "$digest/tools/check_exports.py" eleven export-eleven
lake env python3 "$digest/tools/check_exports.py" nine export-nine
```

The last two commands use [lean4export v4.34.0](https://github.com/leanprover/lean4export/tree/076e8e57707e813375e8f9da8bf989799ace9680) built with Lean 4.34.1 and [Nanoda 0.4.33](https://github.com/ammkrn/nanoda_lib/tree/7aa17cf6d5aca6a298db935f5a317076db2d1e25) built with Cargo’s locked release configuration. Put both executables on the path. The [export script](../tools/check_exports.py) lists every target and writes the printed types. The archive export was 109,335,089 bytes and the combined one 110,979,843 bytes.
