# What the line at the checkout tells you

**December 31, 2026** · [Evening digest](evening-2026-12-31.md) · [Aran S. Ziegler’s preprint](https://hexagonmath.org/2612.13573v1) · [Proof archive](https://zenodo.org/records/25849515) · [Daley’s 1975 paper](https://doi.org/10.1016/0304-4149%2875%2990015-0)

The archive appeared on December 31 UTC. The manuscript carries a January 1, 2027 date. It credits assistance from GPT-6.3 Astra and Claude Fable 5.2. It reports a proof of a question asked by D. J. Daley in 1975.

## All you can see is the exit

Customers enter at random according to a Poisson process of rate λ. One server takes them in order and never idles while someone is waiting. Service times are independent draws from the same distribution, independent of arrivals. The long-run load is below capacity.

Start watching at a typical time in equilibrium. Count departures for t minutes. Repeat this thought experiment to obtain the **variance** of the count. Poisson arrivals have variance λt, equal to the mean. Suppose the departures show that same variance for *every* positive window length t. Must the time spent serving a customer have an exponential distribution?

The paper’s answer is **yes**. One does not have to assume that the departure process itself is Poisson, or even that service times have a finite second moment.

## A quick way to fool a weaker test

Here is a comparison I worked out. Use minutes and let λ = 1/2. Consider two service rules.

| Service rule | Mean | Second moment | Variance |
|---|---:|---:|---:|
| Exponential, mean one minute | 1 | 2 | 1 |
| Half a minute 80% of the time, three minutes 20% of the time | 1 | 2 | 1 |

In the second case, the mean is 0.8 × 0.5 + 0.2 × 3 = 1. The mean square is 0.8 × 0.25 + 0.2 × 9 = 2. Even a perfect measurement of both these numbers would leave you guessing.

Now count exits in **half a minute**, including the right endpoint only. The second server cannot finish two customers that close together in this window. The mean is 1/4 because the stationary departure rate equals the arrival rate. The count is therefore one with probability 1/4 and zero otherwise. Its variance is **3/16**. The exponential system gives **1/4**. One short window distinguishes these particular rules.

The proof goes the other way, from the entire variance curve to the unknown law. It uses the Laplace transform of the service time, the average of exp(−uS). For exponential service with mean ρ this is G(u) = 1/(1 + ρu), so (1 − G(u))/(uG(u)) is just ρ. The [argument on pages 3–5](https://hexagonmath.org/pdf/2612.13573v1#page=3) uses a recursion to force that function to be constant. The challenge is to control its behaviour at zero without assuming the second moment in advance.

## Where the formal proof ends

I checked the statement of `Daley.MG1.daley_mg1_iff` in `model/MG1ConvVar.lean` and followed its definitions through `MG1Stat.lean` and `MG1Dep.lean`. The measure averages observation time over a regeneration cycle and normalizes by the expected cycle length. The process continues beyond the cycle for departures inside the window. Sampling a cycle uniformly and then a time uniformly within it would give long cycles too little weight.

[Theorem 1.1](https://hexagonmath.org/pdf/2612.13573v1#page=1) has unit arrival rate, service strictly positive almost surely and finite mean below one. The formal result derives the equivalence for that occupation measure. [Corollary 1.2](https://hexagonmath.org/pdf/2612.13573v1#page=2) supplies the usual stationary interpretation, rescaling and extension allowing a mass at zero. Those steps are written mathematics. The checks below do not certify that bridge or a general theorem on Poisson departures.

## What ran here

The [support archive](https://zenodo.org/api/records/25849515/files/Daley-Departure-Variance-Lean4-support.zip/content) passed 51 file hash checks. The no-argument runner checks the archive and its **saved** results. I also ran the full build with the pinned Lean 4.34.1, [Mathlib d13f23b7](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612) and eight dependencies.

- **27 modules compiled and 27 kernel replays passed.** All 309 axiom reports passed, in groups of 71, 205 and 33. The SHA-256 of `objects.sha256` matched the value in the authors’ notes, `797af786fee9a841167e2335806979e112a6b7afcd75b3633e1fc56301c5af41`.
- I also exported the mean count, forward implication, converse, equivalence and explicit exponential example. Nanoda accepted **53,613 declarations**. Only propositional extensionality, classical choice and quotient soundness were permitted. The 350,629,014-byte export here had SHA-256 `07334f165a5cbb1445555048494847bad3f820b050400a8a62d1deeaf4ee8376`.

To repeat, set `M` to an absolute path to a clean Mathlib checkout at the pinned revision with dependencies in `.lake/packages`, and `DIGEST` to this repository. Use [lean4export and Nanoda as in the Earth–Moon check](eleven-check-2026-12-31.md) on the path. Start in the extracted archive root with fresh output directories.

```bash
set -euo pipefail
export LEAN_NUM_THREADS=1
ulimit -s 65536
python3 -B replay.py
rg '^import Mathlib\.' analytic model --no-filename | awk '{print $2}' | sort -u > ../imports-daley
imports=$(cat ../imports-daley)
(cd "$M" && lake exe cache get $imports)
python3 -B replay.py --mathlib "$M" --out ../daley-replay
sha256sum ../daley-replay/objects.sha256
deps=$(find "$M/.lake/packages" -mindepth 1 -maxdepth 1 -type d -printf '%p/.lake/build/lib/lean:')
export LEAN_PATH="$M/.lake/build/lib/lean:$deps$(lean --print-prefix)/lib/lean:$PWD/../daley-replay/build"
python3 "$DIGEST/tools/check_exports.py" daley ../daley-independent
```
