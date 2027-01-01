# What makes the two pentagons easy to turn?

**December 31, 2026 in New York** · [Turn the cluster](https://rharriszzz.github.io/ai-works/cluster/) · [Evening digest](evening-2026-12-31.md) · [Kerem Kat’s preprint](https://hexagonmath.org/2701.00025v1) · [My calculation](../tools/cluster13.py)

Look down the line through two opposite vertices of an icosahedron. Ten of the remaining atoms form two staggered pentagons. Put a thirteenth atom at the centre. Turn the two pentagons equally in opposite directions.

**Just 25 of the 78 distances change.** The centre sees no change in any distance. Neither pole does. Within each pentagon all ten distances are fixed. Only pairs with one end on each pentagon change.

For the same small displacement, expanding the shell uniformly costs about **5.33 times** as much energy as twisting the rings. Here is an independent calculation of that ratio.

## Scale the ideal cluster

Use the minimum-energy separation of an isolated pair as the length unit and its binding energy as the energy unit. Write R for the shell radius and s for squared distance on the unit-size cluster. Put a = R⁻⁶. The pair energy is

$$W(s)=a^2s^{-6}-2as^{-3}.$$

| Pairs | Count | Squared distance s |
|---|---:|---:|
| From centre to shell | 12 | 1 |
| Adjacent on shell | 30 | 2 − 2/√5 |
| Nonadjacent, nonopposite | 30 | 2 + 2/√5 |
| Opposites | 6 | 4 |

Write Bⱼ for the sum of s⁻ʲ over the table. The total energy is a²B₆ − 2aB₃. Minimizing the quadratic gives a = B₃/B₆, so R⁶ = 19443/24256 and E₀ = −287282/6481. This calculation optimizes **only the scale** of this shape. Establishing that no other shape beats it takes much more work.

## Compare two ways of moving

Use d for the square root of the sum of the thirteen squared displacements in shell radii. Measure against the fixed starting positions. The paper’s distance δ additionally minimizes over placements and labellings. The page does not solve that matching problem for general inputs.

**Expansion.** Expand the radius by a factor 1 + h. Then d² = 12h². The change in energy is exactly |E₀|((1 + h)⁻⁶ − 1)², so the limiting cost per d² is 3|E₀|, about 132.98.

**Twist.** The pentagons have radius 2/√5 and heights ±1/√5. Rotate one by θ and the other by −θ. Now d² = 32 sin²(θ/2). The squared distance across the rings is (12 − 8 cos u)/5, with u the difference in azimuths. There are five pairs at each of five angles, starting at π/5 and advancing in steps of 2π/5. Each angle changes by 2θ.

The first derivatives cancel in pairs. Differentiate twice at zero. The squared first derivative of s is −64/5 + 96s/5 − 4s² and its second derivative is 48/5 − 4s. Dividing the second derivative of the summed energy by 16 gives the limiting cost per d², since d² is about 8θ².

I get **3145287269/126010083**, about 24.9606. Dividing the two coefficients gives 5.3276125. The [short Python calculation](../tools/cluster13.py) uses exact fractions. The reciprocals of the two irrational distances squared have sum 5/4 and product 5/16, so a two-term recurrence suffices.

At d = 0.020 the direct sum over 78 pairs gives 0.00998632 for twisting and 0.05109616 for expanding. The ratio is already down to 5.12. The display magnifies the displacement by a factor of 16 to make the tiny turn visible. Choose **True scale** to see how little is moving.

## What the paper adds

[Theorems 1.2 and 1.4](https://hexagonmath.org/pdf/2701.00025v1#page=2) address *all* configurations within an energy allowance. The proposed bound at excess energy 0.02 puts δ below √(0.02/23.5), about 0.0292. The paper reports a unique nearest ideal configuration and a straight path to it along which energy keeps falling. At sufficiently small positive excess the most economical deformation begins with the twist and includes corrections. My two paths alone establish no global optimality or uniqueness.

Kat credits Codex Astra and states that he reviewed the work. The paper acknowledges an earlier formalization of the minimum. The new question is how close to the ideal shape a nearly optimal cluster must be.

## One difference between releases

I could reproduce the calculations from the [Zenodo archive](https://zenodo.org/records/25820152). Its [verification tarball](https://zenodo.org/api/records/25820152/files/verification.tar.gz/content) had the listed SHA-256 `4268426fa68e698179735afd1d77ef316f6beeee10c61aa837e4d64f292b2794`. Its manifest is named `lj13.sha256`, with SHA-256 `9c35bb049eab8fbd52717dfe1f06e6f55cddbe1918724c45f0c984579c448caa`. The [manuscript](https://hexagonmath.org/pdf/2701.00025v1#page=32) instead describes a `Makefile` and a `SHA256SUMS` file with a different digest. The [Hexagon source](https://hexagonmath.org/src/2701.00025v1) has a runner expecting that latter manifest, which I could not find in that bundle. I compared the calculation files in the two distributions. The differences are in the packaging and checking wrappers.

In the extracted Zenodo directory `verification/lennard-jones` I used Python 3.14.4, NumPy 2.3.5 and SymPy 1.14.0.

```sh
sha256sum -c lj13.sha256
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHON_CPU_COUNT=1 python3 -B verify_lj13.py
```

All five stages passed, including 29 Bernstein roots, 6,565 terminal boxes, both finite-window lower bounds and the limiting coefficient. These are the supplied computer-assisted checks. I have not audited every mathematical reduction or established that each check matches the manuscript. To repeat the separate comparison above, run `python3 tools/cluster13.py` in the digest repository.
