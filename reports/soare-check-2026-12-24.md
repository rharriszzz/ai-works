# Checking Soare’s conjecture · December 24, 2026

[Evening digest](evening-2026-12-24.md) · [Conjecture 1.1](https://arxiv.org/pdf/2412.01939#page=2) · [New manuscript](https://hexagonmath.org/pdf/2612.07406v1#page=1) · [Pinned source](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/tree/f464a3a2a96741b31247ba00e9c5379defe5d1a4)

**Result.** I checked the source directly with native Lean 4.36.0 on Linux. I also checked the author’s separately supplied export from Lean 4.34.1 using two external kernels. All three commands exited successfully. I compared the definitions below to the earlier formulation. A specialist review of the full correspondence, proof and claimed consequences remains open.

## What was checked

Cholak, Downey and Greenberg ask about a computably enumerable set A with infinite complement and the low₂ property. Identify sets whose membership differs at only finitely many numbers. Does the lattice of computably enumerable supersets of A then have the same structure as the whole lattice?

| Part of the question | What I found in the source |
|---|---|
| Sets a program can list | [Lines 5550–5564](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/Soare.lean#L5550-L5564) use the existence of a natural-number witness to a primitive recursive test. The unrelativized definition uses the empty oracle. |
| Ignoring finite differences | [Line 130](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/Soare.lean#L130) says a property holds beyond some bound. [Lines 2616–2673](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/Soare.lean#L2616-L2673) use inclusion beyond a bound in both directions. The sets must actually contain A before taking the quotient. |
| Infinite complement and low₂ | [Lines 3717–3724](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/Soare.lean#L3717-L3724) require arbitrarily large numbers outside A. [The final theorem](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/Soare.lean#L6391-L6407) explicitly compares two diagonal jumps over A with two over the empty set. [Line 6291](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/Soare.lean#L6291) supplies a numbering meeting its acceptability condition. |
| Same structure | The maps in StarIso are inverse in both directions and preserve and reflect order. [Lines 6158–6223](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/Soare.lean#L6158-L6223) identify the operations as union and intersection and state preservation of both. Requiring containment of the empty set puts no restriction on the other side. |

This covers the main claim. [Section 9](https://hexagonmath.org/pdf/2612.07406v1#page=17) explicitly excludes the consequences discussed in section 8 from the formalization.

## Reproduction

Use [Lean 4.36.0](https://github.com/leanprover/lean4/releases/tag/v4.36.0) on the executable path and the pinned source above. I used the native compiler directly with the single source file. The author’s toolchain pin is 4.34.1. Running inside the project with a version manager may select that version.

```sh
sha256sum Soare.lean replay/Proof.ndjson replay/nanoda.json
lean --version
lean -j2 -t0 -DwarningAsError=true Soare.lean
cd replay
CON_LECHE_VERBOSE=1 con-ron --verified --jobs=2 Proof.ndjson
nanoda_bin nanoda.json
```

The source matched the digest printed on page 18. The source, exported terms and Nanoda configuration matched the author’s [manifest](https://github.com/Keshav-Srinivasan-mathematician/soares-conjecture/blob/f464a3a2a96741b31247ba00e9c5379defe5d1a4/SHA256SUMS.txt).

### Local output excerpts

```text
9a09b2f8b22d11dd4a25369d975a51c9c9e194e1b3ee3b956bd2947fe38e1ec5  Soare.lean
7215f78920b8395863fba4f3e6bc66da749c7cb8efb11045f0c007d518df6c8c  replay/Proof.ndjson
d63d10fe353c14be6f995e7630d144b7c2d0643c8c678bdf07b1562648c51df0  replay/nanoda.json
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'Soare.soare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soare.soare_indices' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soare.Standard.soare_lattice' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soare.Standard.soare_diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
con-ron: accepted 3163 declarations (--verified)
Checked 3407 declarations with no errors
```

The checkers count declarations differently. These are two checks of one supplied export, alongside a fresh run on the source. I did not regenerate the export.
