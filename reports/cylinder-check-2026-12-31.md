# The cylinder wake and four numbers rounded down

**December 31, 2026** · [Explore the flow](https://rharriszzz.github.io/ai-works/wake/) · [Afternoon report](afternoon-2026-12-31.md) · [Preprint](https://hexagonmath.org/2612.13011v1) · [Source and data](https://github.com/jaideepsaipadhi/the-strouhal-prize/tree/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof)

**I found a rounding problem on page 57.** Every one of four numbers printed as an upper bound is below the corresponding result from the stored matrices. With the numbers rounded up, there is still room in the final estimate. The distinction matters because this proposed proof is trying to establish existence from inequalities.

## The claim

Jaideep Sai Padhi’s [Theorem 1.1](https://hexagonmath.org/pdf/2612.13011v1#page=1) would answer [Ridgway Scott’s Strouhal Prize question](https://people.cs.uchicago.edu/~ridg/prizes/strouhalprize.pdf). In an infinite two-dimensional fluid, take a fixed cylinder of radius one, a uniform incoming speed of one, no slip at the cylinder and viscosity 0.04. That makes the Reynolds number based on diameter 2/0.04 = 50.

The proposed solution is smooth, genuinely time dependent and exactly periodic. Half a period later the velocity field is its reflection across the centre line. The transverse component changes sign. There is no claim here that every starting flow approaches this orbit, or that it is unique. The [project’s December 30 status note](https://github.com/jaideepsaipadhi/the-strouhal-prize/tree/7133f34addb4ccad225891c550afb4a70cabc25e) calls it an unreviewed draft. The author credits Claude Opus with the main ideas.

The angular frequency of the approximation is 0.38316072647. It gives a period of 16.398302 time units and a Strouhal number of 0.1219638472. Section 9 bounds the change in angular frequency by 0.0000021. Dividing by π gives a Strouhal interval from about 0.12196318 to 0.12196452. This agrees with the paper’s 0.121964 ± 0.000001.

## Where the rounding enters

The proof needs to bound 35 linear measurements of perturbations of the flow. Their interactions are stored as four sets of 35 by 35 Gram matrices, split across 11 radial intervals. How large can a measurement get if you choose the worst combination of inputs? The square root of a largest eigenvalue answers this question for each stored matrix.

I wrote [an independent calculation](../tools/wake_bounds.py) using integer and rational arithmetic. It reads the binary numbers exactly, sums the lower triangles and checks that the radial ranges join. I used the weights and error convention of [modes17.py](https://github.com/jaideepsaipadhi/the-strouhal-prize/blob/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof/scripts/a908/modes17.py).

| Before correcting jumps | [Printed ceiling, p. 57](https://hexagonmath.org/pdf/2612.13011v1#page=57) | Strict interval for the stored matrix root | Sufficient ceiling with stored error |
|---|---:|---:|---:|
| N₀ | 1.319 | 1.31921895 to 1.31921896 | 1.319220 |
| N₁ | 0.856 | 0.85603934 to 0.85603935 | 0.856047 |
| N₂ | 0.782 | 0.78240092 to 0.78240093 | 0.782402 |
| N₃ | 0.0015 | 0.00152699 to 0.00152700 | 0.001528 |

For each endpoint t, let B be the positive diagonal matrix of weights and G the sum of the stored Gram matrices. Test whether t²B − BGB is positive definite. Scaling on both sides by the inverse square root of B turns this into the desired eigenvalue comparison. Clearing denominators and computing successive leading minors avoids floating-point eigensolvers. The lower endpoints each give a negative minor, the upper ones all positive minors. The last column also allows for the square root of the summed error squares times the largest square root of a weight.

These are bounds on the **recorded calculation**. A conservative matrix estimate can exceed the true norm. It would be a mistake to infer from the table that the exact continuous quantities violate the printed ceilings. The calculation available to me does not justify rounding down.

## How much room is left?

The functions being measured have small jumps on an axis and a circle. The paper subtracts a correction j before differentiating. I tested the following allowances for increases in N₀ through N₃, taking the author’s estimates for the jumps as inputs.

| Allowance | Reason |
|---|---|
| 0.00029 | Page 57’s bound for the norm of j. |
| 0.003 | Combine the bounds 0.0025 for the weighted vertical derivative and 0.0007 for the horizontal derivative in quadrature, using ε ≤ 4.25. |
| 0.00125 | On the strip of half-width 0.2 the vertical contribution to the radial derivative gets a factor at most 0.2. Use 0.0007 + 0.2√10 × 0.00078 and allow an additional 0.000001 for the ring. |
| 0.010 | Beyond radius 400, ε = 4.25 and the extra weight on the support is less than 3.7. Use the two derivative bounds above. |

The strip factor √10 comes from integrating the square of the slope 1/0.2 over the two strips. My rerun of [axisL.py](https://github.com/jaideepsaipadhi/the-strouhal-prize/blob/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof/scripts/a923/axisL.py) gave 0.0007724 on the axis. On the ring the value and tangential derivative bounds were 4.49 × 10⁻⁸ and 2.08 × 10⁻⁸. The paper uses a linear taper over one unit there.

Using these allowances, Lemma 14.2 and the factors 0.997⁻¹ᐟ² and 0.997⁻³ᐟ², I get **E < 12.064 and Cₑ < 22.185**. [Proposition 4.4(b)](https://hexagonmath.org/pdf/2612.13011v1#page=7) uses 12.1 and 22.2. This checks the sensitivity of those final constants. It does not establish every intermediate figure on page 57. The author’s [separate calculation](https://github.com/jaideepsaipadhi/the-strouhal-prize/blob/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof/scripts/a922/run/check_explicit.log) also prints values different from the four in the text and reports 22.176 after correction.

Another rounding detail appears in the [earlier weight calculation](https://github.com/jaideepsaipadhi/the-strouhal-prize/blob/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof/917_crude_closing_inequality.md). In the norm aggregation, 44 comparisons exceeded the design values. The largest reported numerator and denominator give 5.8486843131021375 / 5.439532076187133 ≈ 1.07521828. The log prints 1.0752. Rounding up to 1.07522 still gives 4.8 × 10⁷ × 1.07522 < 5.17 × 10⁷ in that note.

## What I reran

I used commit `7133f34` and the [author’s reproduction notes](https://github.com/jaideepsaipadhi/the-strouhal-prize/blob/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof/REPRODUCE.md). I checked downloaded files against the Git tree and the unpacked numerical inputs against the supplied SHA-256 list. I used Python 3.14.4, NumPy 2.5.3, SciPy 1.18.1 and python-flint 0.9.0. I ran selected programs individually with local paths and one BLAS thread.

| Check | Result |
|---|---|
| First harmonic | `first.py` gave a lower bound of 0.4050, above 0.4. Keeping a first harmonic rules out both a steady flow and a smaller period. |
| Flow residual | `sum914.py` reconstructed the table from archived logs. I reran the joins and used them with the archived radial bounds in `total923.py`. The result was 2.0378 × 10⁻⁷, just below 2.04 × 10⁻⁷. |
| Last inequality | `last_arb.py` reported b ≤ 876,250 and 4bF ≤ 0.71502. Even using the paper’s looser b ≤ 877,000 and F ≤ 2.04 × 10⁻⁷ gives 0.715632 < 1. |
| Additional checks | The three far-wake residual calculations, the axis and ring check and the aggregation of the solution norms agreed with the logs. `modes17.py` gave 12.0428 and 22.0587 before jump corrections and rescaling. |

The outputs of `last_arb`, `last`, `sec6_arb`, `elementary`, `sum914`, `first`, `join0`, `joink`, `total923`, `explicit_far`, `farres` (three calls combined), `axisL` and `xsum17` matched the corresponding logs byte for byte. The outputs of `r2`, `rinf` and `nodes` differed only in runtime.

A separate [pointwise test](https://github.com/jaideepsaipadhi/the-strouhal-prize/blob/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof/scripts/a919/check_flow2.py) differed on two of 13 lines. At radius 1 and angle 0.5 I get 7.6 × 10⁻⁷ against 7.4 × 10⁻⁷. At radius 2 and angle 0.9 I get 4.3 × 10⁻⁸ against 4.7 × 10⁻⁸. I saw the same differences with the default and the final steady-wake inputs. The largest sample was 1.2 × 10⁻⁶ in both logs. Pointwise errors and the dual norm in the proof measure different things.

I did not reconstruct the integrals in every cell, verify the residuals of all 35 auxiliary solutions, recompute the elimination for condition (A) or verify all six quadratic forms. Those dependencies and the analytic reductions still need review.

## Repeating the matrix check and drawing the flow

From the repository root, point `proof` at the pinned copy of `prod/final_proof`. The first command needs only two data files and Python’s standard library. The visualisation uses the four files listed in [wake_field.py](../tools/wake_field.py).

```bash
python3 tools/wake_bounds.py "$proof/data/re50/final/explicit_part.tar.xz" "$proof/scripts/a909/beta916.npz"
python3 tools/wake_field.py "$proof" --output /tmp/cylinder.js
cmp /tmp/cylinder.js calendar/wake/field.js
```

I evaluated the stream function in log-polar coordinates, took minus its Laplacian and sampled 17 time harmonics on a grid of 640 by 224 pixels. Reflection plus a half-cycle shift supplies the other half of the picture. The comparison on the page illustrates that imposed symmetry. It cannot independently test it.

At nine points I compared all the coefficients with a second calculation using the author’s [flow evaluator](https://github.com/jaideepsaipadhi/the-strouhal-prize/blob/7133f34addb4ccad225891c550afb4a70cabc25e/prod/final_proof/scripts/a919/flow2.py) and another differencing step. The largest discrepancies were below 6 × 10⁻¹⁶ for the stream function and 1.2 × 10⁻⁸ for vorticity before compression. The display rounds to steps of 1/2,048. Harmonics 8 through 17 vanish at this precision. The colours saturate at ±0.6. Click a point for its sampled value.
