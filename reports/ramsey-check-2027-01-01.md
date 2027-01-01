# Four colors on 59 points · What survives a second check?

**January 1, 2027** · [Morning report](morning-2027-01-01.md) · [Try the coloring](https://rharriszzz.github.io/ai-works/ramsey/) · [Kobayakawa’s paper](https://hexagonmath.org/2701.00488v1) · [Source at the revision checked](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/main/README.en.md)

**Result of this check.** I verified the example on 50 vertices and the formal implication from ten finite statements to a triangle on 59 vertices. I also examined both sets of computation records and repeated selected searches and SAT checks. All eight searches in the m15 and m16 families matched the published traces. My checks do not establish all ten statements.

## What the two numbers mean

Write R for the least *n* such that every coloring of the links of the complete graph on *n* vertices with four colors has a monochromatic triangle. Different colors may occur on the same vertex. Each link gets exactly one color.

| Evidence | Consequence |
| --- | --- |
| [Chung’s 1973 construction](https://doi.org/10.1016/0012-365X(73)90125-8), [reconstructed matrix](https://www.ramseygraphs.org/coloring/3-3-3-3-50-1) | A valid 50-vertex coloring implies R ≥ 51. |
| [Tatarevic, revised November 6](https://arxiv.org/abs/2610.36648v2) | Earlier computer-assisted upper bound of 60. |
| [Kobayakawa, Theorem 5.1](https://hexagonmath.org/pdf/2701.00488v1) | The author separately reports a complete Lean check for 60. I did not rebuild the large proof for 60. |
| Theorem 3.1 and the computations in Table 1 | If the ten finite exclusions hold, R ≤ 59. The author reports this stronger result. |

In particular, 59 is an **upper bound claim**. A file name or a repository under development for a smaller number is insufficient evidence for an improvement. See also the [Ramsey Graph Repository’s dated listing](https://www.ramseygraphs.org/mcell/3-3-3-3).

## A complete check at the lower end

I used the [four graph6 strings](https://www.ramseygraphs.org/download/m/3-3-3-3.txt) for the repository’s reconstruction of Chung’s example. Its entry describes the reconstruction from the published construction. The [Python checker](../tools/ramsey_59.py) constructs a three-by-three arrangement of 16-point blocks and adds two more vertices. I compared all four incidence matrices, including the padding bits, with the download. The browser uses a separate lookup table for the blocks.

- The four edge counts are 288, 288, 288 and 361, totaling 1,225.
- All 19,600 triples split into 14,208 with two colors and 5,392 with three. None has just one.
- Changing link *ab* to color *c* creates as many triangles as there are vertices joined to both *a* and *b* in color *c*. These are all the new triangles because every other triple is unchanged.

| Triangles caused by one change | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 15 | 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Number of changes | 96 | 240 | 480 | 960 | 720 | 288 | 840 | 48 | 3 |

The 96 harmless changes turn an edge from a vertex in 1–48 to one of 49 and 50 violet. On the other hand, changing the edge **between** 49 and 50 creates 16 triangles whichever alternative you choose.

The [two-link puzzle](https://rharriszzz.github.io/ai-works/ramsey/#extend) has a short proof. Seventeen neighbors joined to a vertex by one color have to avoid that color amongst themselves. From one of those neighbors at least six of its 16 links have the same second color. Within those six only two colors are left. At one vertex of the six, at least three links have one of the two colors. The three neighbors either make a triangle in the other color or complete one through that vertex. Thus no vertex can have more than 16 neighbors of a given color.

Since both 49 and 50 already have 16 neighbors in each of three colors, both links to a new vertex must be violet. The link between 49 and 50 is violet. This rules out extending **this fixed example** by one vertex.

## What the Lean check says

In a hypothetical avoiding coloring of 59 vertices there are 58 edges at each vertex. Four groups of at most 14 can cover only 56 of them, and the argument above caps every group at 16. So a neighborhood of size 15 or 16 must occur at every vertex. The proof exploits the limited ways that the three remaining colors can fit together in and between large neighborhoods.

I compiled the standalone [Local59Short.lean](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/main/Lean/Standalone/Local59Short.lean) using Lean **4.37.1** on Linux. It imports Std. I exported the two named theorems with their dependencies, then ran Nanoda 0.4.31 on the export. The checker accepted **6,556 declarations**. I repeated the export with [check_exports.py](../tools/check_exports.py) and obtained the same SHA-256 and the same two printed theorem types.

| Object | SHA-256 |
| --- | --- |
| Standalone Lean source | `e4f3c3feb355753bbf025f35c1bdd08b49d6bbbe48f3b12f483948ece8390a73` |
| 51,104,345-byte export | `4876caa98338438bff267b95be57a02e5548eb3346abe989bb2b2a5a7b5125e9` |

The theorem `Schur.upperOfTenLocal` takes **m15, m16, nm, P, X, five, four, one, two, weight**. Given those ten inputs and a map from pairs of elements of Fin 59 to Fin 4, it returns a < b < d with χ(a,b) = χ(a,d) = χ(b,d). Only entries above the diagonal are read, which is why the theorem need not assume symmetry.

The three permitted axioms were `propext`, `Classical.choice` and `Quot.sound`. Checking just the axiom list would miss the central issue. The ten assumptions are **arguments of the theorem**. A proof of an implication can pass every kernel check while its premises still await evidence.

The same ten inputs occur in `Schur.schurOfTenLocal`. It gives **S(7) ≤ 12,222**. I separately compiled [SchurFrom59.lean](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/main/Lean/Standalone/SchurFrom59.lean). Given the 59-vertex conclusion, any seven-coloring of 1 through 12,223 must contain *a*, *b*, *a + b* of one color, allowing *a = b*. This is a second consequence of the same input.

## The records and the replays

I downloaded `ramsey-3333-59-code.tar.gz` from the [Zenodo deposit](https://doi.org/10.5281/zenodo.25857729) and matched its recorded checksum. The 160,433,527-byte archive has SHA-256 `48a9754d57b714c82ec01235e2af90441a2105bc4fe148de1ec61215e26edafc`. I matched 562 files to their Git blobs at `145500ebd18ceb595544f50e3ba0c1ee88aedc95`. Five additional files in the repository’s separate lean60 registry were absent from this archive. All 499 checks in the main checksum manifest passed.

My independent count of the main logs agrees with [the paper’s Table 1](https://hexagonmath.org/pdf/2701.00488v1#page=11) and the authors’ tally. The [second implementation’s ledger checker](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/independent/verify_ledgers.py) also accepted its records. It groups some inputs differently.

| Main search | Table pairs | Search nodes logged |
| --- | ---: | ---: |
| m15 | 4 | 210,374,005 |
| m16 | 4 | 6,924,982 |
| one | 664 | 6,938,369,726 |
| two | 664 | 24,630,396,437 |
| weighted | 664 | 16,245,770,252 |
| **Total** | **2,000** | **48,031,835,402** |

The search program compares the answer and the recorded counts, including the counts by depth, ignoring elapsed times. I used the author’s [replay driver](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/main/局所/rerunWindows.py) with separate runs for the two small sets and the sample mode for the other three.

- **m15 and m16** · All eight table pairs matched, including the traces by depth. The combined check of both log files also passed. Those two families account for 217,298,987 nodes.
- **one, two and weighted** · I replayed four, four and two pairs respectively. The counts were 30,239, 169,721 and 1,240,432 nodes. The driver chooses small examples covering different settings. The ten matches leave 1,982 of these pairs unplayed.
- **Across all five** · The 18 searches I ran visited 218,739,379 nodes. A count of nodes measures work. It cannot measure confidence in the unplayed cases.

The driver requests clang++. I used GCC 15.2 in C++17 mode with assertions enabled. On the three sampled families I supplied the missing standard header with `-include unordered_map` after the first compile failed. I left the search sources unchanged. GCC also warned about possible array bounds in `pair15.cpp`. I checked the `t < m` guard with m equal to 4 or 5 and the recursive stop at `d == len` with `len ≤ NC − 4`. I saw no failing trace. This inspection is less conclusive than a proof of the implementation.

| Main SAT family | Formulas | LRAT proof bytes reported |
| --- | ---: | ---: |
| nm | 3,192 | 77,156,728,367 |
| x | 4,322 | 133,099,137,096 |
| five | 6,558 | 202,570,691,950 |
| four | 16,680 | 1,201,133,533,175 |
| p | 5,261 | 382,379,373,160 |
| **Total** | **36,013** | **1,996,339,463,748** |

LRAT records the steps by which a Boolean formula was shown to be unsatisfiable. The archive contains logs and programs to regenerate proofs. It omits the roughly two terabytes of main proof files. Recounting lengths or checking hashes in the logs cannot verify those proofs.

I used the [second implementation](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/independent/README.md) to generate fresh formulas with its own definitions. I ran CaDiCaL **3.0.1** supplied with Lean and the project’s compiled **f1_lratcheck**. These are small, deliberately chosen examples. The paper’s main setup specifies CaDiCaL 3.1.1. Proof lengths can change with solver version, encoding and options.

| Second implementation | New proof bytes | Result |
| --- | ---: | --- |
| nmS 14 | 2,459,134 | UNSAT, LRAT passed |
| nmE 4728 | 35,332,385 | UNSAT, LRAT passed |
| x 1 | 27,867,137 | UNSAT, LRAT passed |
| five 120 | 25,382,005 | UNSAT, LRAT passed |
| four 929 | 10,192,337 | UNSAT, LRAT passed |
| p 0 | 14,900,673 | UNSAT, LRAT passed |

The second team’s p ledger has **19,863** solver results without proof checks. I regenerated its placements and groups, reproduced result 0’s solver verdict, then requested and checked a proof for that formula separately. It had 81,551 initial clauses. The checker accepted 90,786 additions. That covers only the first group.

These replays test the supplied programs on specific inputs. They leave open the completeness of the enumeration, the translation from the mathematical exclusions to the programs and the unplayed cases. The paper credits Codex GPT-6.3 Astra and Claude, mainly Fable 5.2 and Opus 5.6. The author reports partial human review. Two programs agreeing within a project is useful evidence, with shared assumptions worth examining.

## Repeating the checks

Use separate writable directories for generated logs. Below, `digest` points to this repository, `src` to the pinned upstream repository and `out` to a fresh output directory. Run the external programs only in an environment you trust. I used a network-isolated process with temporary storage and read-only inputs for the Lean and search checks.

```sh
python3 "$digest/tools/ramsey_59.py" --graph6 "$out/3-3-3-3.txt" --main "$src/main"
cd "$src/main"
sha256sum -c SHA256SUMS
cd Lean/Standalone
lean -o "$out/Local59Short.olean" Local59Short.lean
lean SchurFrom59.lean
LEAN_PATH="$out" python3 "$digest/tools/check_exports.py" ramsey "$out/check"
cd "$src/main/局所"
python3 -B tally59.py
python3 -B rerunWindows.py --family m16 --all --jobs 3 --out "$out/m16.tsv"
python3 -B rerunWindows.py --family m15 --all --jobs 3 --out "$out/m15.tsv"
python3 -B rerunWindows.py --family m15 m16 --verify "$out/m15.tsv" "$out/m16.tsv"
python3 -B rerunWindows.py --family one two weighted --sample --jobs 3 --out "$out/sample.tsv"
cd "$src/independent"
python3 -B verify_ledgers.py
```

For the SAT examples use a writable working copy of the [second program](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/independent/run.sh), build `sat/f1_lratcheck.cpp` and generate `p/cases.json` with `p16_cases.py` in its own directory. Then run the following from the copy’s root.

```sh
sh run.sh nmS 14
sh run.sh nmE 4728
sh run.sh x 1
sh run.sh five 120
sh run.sh four 929
sh run.sh p 0
```

For the extra p proof I used the generator in [p16_all.py](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/independent/p/p16_all.py). Take the first sorted key of `grouped(4)` and pass that key’s first component and its group to `dom_of`. Pass the two results and anchor 0 to `cnf`. Write the resulting clauses in DIMACS format. With this file in `p/` my last two steps were

```sh
cadical -q -n -t 90 --lrat=true --binary=false --factor=0 p0.cnf p0.lrat
../sat/f1_lratcheck p0.cnf p0.lrat
```

The expected solver exit status for UNSAT is 20. The checker must report PASS and exit 0. For the much larger unsampled runs see the [authors’ full procedure](https://github.com/meeqinc/ramsey-3333-59/blob/145500ebd18ceb595544f50e3ba0c1ee88aedc95/main/README.en.md).
