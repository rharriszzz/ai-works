# How much of the triangle do the gaps cover?

**January 1, 2027 · New York** · [Move the cut](https://rharriszzz.github.io/ai-works/gaps/) · [Night edition](night-2027-01-01.md) · [Antoine Olivier’s preprint](https://hexagonmath.org/2701.01268v1) · [Lean calculation](../tools/GapDensity.lean) · [Independent numerical bounds](../tools/gap_constant.py)

Take three consecutive primes. For 11, 13, 17 the gaps are 2 and 4. Plot the point $(2/\log 11,4/\log 11)$. For 13, 17, 19 you get $(4/\log 13,2/\log 13)$. Both coordinates always use the **same** denominator, the logarithm of the starting prime.

Which points can these plots keep approaching? Fix a small square around a proposed point. Look at the fraction of primes starting in $(X,2X]$ that land inside that square. Ask for a positive upper limit of this fraction as $X$ grows, however small you make the square. The fraction may depend on the square. Call the set of points that pass this test $E$.

[Olivier’s Theorem 1.2](https://hexagonmath.org/pdf/2701.01268v1#page=1) claims that $E$ fills more than $1/881$ of the area of every triangle $x,y\ge0$, $x+y\le T$ for $T>0$. **The fraction refers to the area of possible targets.** It is easy to confuse this with a statement that one in 881 primes hits a particular target.

I get **more than $1/880$** from the paper’s last inequality. This is a small improvement to the arithmetic of the conclusion, conditional on the preceding argument. I also checked the numerical constant in Lemma 3.4 independently. The sieve estimates that connect these calculations to primes still need scrutiny.

## A short way to get 880

Write $A$ for the fraction of the triangle covered by $E$. The last step of [the paper’s argument](https://hexagonmath.org/pdf/2701.01268v1#page=11) gives $A=t^2$ with $0\le t\le1$ and

$$3t^2-2t^3\ge\frac1{300}.$$

Subtract the left side from $\frac{29}{10}t^2+\frac1{27000}$. The difference factors as

$$\left(t-\frac1{30}\right)^2\left(2t+\frac1{30}\right)\ge0.$$

It follows that $A\ge89/78300>1/880$. The next step to $1/879$ cannot follow from that same premise alone. Take $t=20/593$. The cubic is greater than $1/300$, yet $t^2=400/351649<1/879$. This is a counterexample to the stronger **implication**. The true set of prime gaps could occupy much more of the triangle.

## Why one thirtieth works

Normalize the whole triangle to area one. Let $H(s)$ count the fraction of this whole area in $E$ below the line $x+y=sT$. Then $H(1)=A$. Whatever the shape of $E$, two things are clear.

- $H(s)\le s^2$ because the smaller triangle has that much area.
- $H(s)\le A$ because the smaller triangle contains at most the whole of the part we marked.

The paper starts with a weighted area. Three independent uniform points in $[0,T]$, sorted into increasing order, are more likely to give two small gaps. A pair of gaps $x,y$ leaves $T-x-y$ space to move the first point. After normalization the paper’s lower bound on the probability of hitting $E$ is

$$\frac1{300}\le 3\int_0^1 H(s)\,ds.$$

Indeed, a marked point contributes to $H(s)$ from $s=(x+y)/T$ up to 1. Split the integral at $r=1/30$. The small triangle bounds the first piece. The total marked area bounds the second. This gives the same estimate as the square above.

$$3\int_0^1 H(s)\,ds\le r^3+3(1-r)A=\frac1{27000}+\frac{29}{10}A.$$

## More gaps at once

In dimension $d$ take $d$ consecutive gaps, normalized as before. The region is now the simplex of nonnegative tuples with sum at most $T$. The smaller simplex has fraction $s^d$ of its volume. With $m$ the block count in the paper and $K=\binom{m-1}{d}$, the same calculation gives

$$\frac1K\le(d+1)\int_0^1 H(s)\,ds\le r^{d+1}+(d+1)(1-r)A.$$

| Gaps | $m$ | $K$ | Paper’s fixed-$T$ bound | Split $r$ | Consequence of the same weighted premise |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 26 | 300 | $>1/881$ | $1/30$ | $>1/880$ |
| 3 | 62 | 35,990 | $\ge1/143960$ | $69/3599$ | $>1/141890$ |
| 4 | 113 | 6,210,820 | $\ge1/31054100$ | $1896/141155$ | $>1/30720404$ |

To test a proposed denominator $n$ between $K$ and $(d+1)K$, put $r=((d+1)K-n)/(dK)$. If $A\le1/n$, the upper bound is at most $1/K+r(r^d-1/n)$. That is impossible when $nr^d<1$. This is an integer test after clearing denominators.

It is also sharp for this information. If $nr^d\ge1$, the smaller simplex of radius $Tn^{-1/d}$ has fraction $1/n$ and meets the weighted lower bound. It need not be the actual set of prime-gap targets. The [Python calculation](../tools/gap_constant.py) finds the first denominator that works in each row.

## Checking the constant without a three-dimensional grid

The [Hexagon archive](https://hexagonmath.org/src/2701.01268v1/files) supplied the manuscript and a Lean file. Olivier put the Rust checker in a [separate verification kit on Zenodo](https://doi.org/10.5281/zenodo.25887328). It partitions the three-dimensional region into small boxes. I tried a different approach. A uniform bound on just one factor lets us integrate everything else exactly.

Here is my check of [equation (3.12)](https://hexagonmath.org/pdf/2701.01268v1#page=10), with $a=67/500$, $b=52/250$, $U=1/(2a)-1$ and $V=(1/2-b)/a$.

$$C=4+4I_1-I_2+2I_3,$$

$$I_1=\int_2^U\frac{\log(u-1)}{u}\,du,\qquad I_2=\int_V^U\frac{\log(u-1)}{u(1/2-au)}\,du.$$

The third integral has a Buchstab factor $\omega((1-x-y-z)/y)$ times $1/(xy^2z)$ on $a<x<y<z<b$. Replace the factor by a lower or upper constant. The integral of the rest has a closed form. Integrate in $x$ and $z$ first. With $L=\log(b/a)$ and $v=\log(y/a)$ this leaves

$$J=\int_a^b\frac{\log(y/a)\log(b/y)}{y^2}\,dy=\frac1a\int_0^L e^{-v}v(L-v)\,dv=\left(\frac1a+\frac1b\right)L-2\left(\frac1a-\frac1b\right).$$

The argument of $\omega$ is at least $47/26$. On this range I used $1/2\le\omega\le B$ with $B=0.56715$.

1. Up to 2 the function is $1/u$, at most $26/47$ here.
2. On $[2,3]$ it is $(1+\log(u-1))/u$. The tangent to the log at $1/B$ gives $1+\log(u-1)\le\log(1/B)+B(u-1)\le Bu$. The code checks $\log(1/B)<B$ using rational bounds. The lower bound follows from $\log(u-1)\ge(u-2)/2$ on this interval.
3. Beyond 3, integrate $(u\omega(u))'=\omega(u-1)$ one unit at a time. The same two bounds persist. Thus $J/2\le I_3\le BJ$.

For the first two integrals, split $1/(u(1/2-au))=2/u+2/(1/(2a)-u)$. Map each interval to $u=c+ht$ for $-1\le t\le1$. Expand the logarithm and each reciprocal to degree 24 about the midpoint. Integrate all products of even total degree as fractions. Odd powers integrate to zero.

For reproducibility, with $N=24$ and $p=h/(c-1)$ the log tail is at most $p^{N+1}/((N+1)(1-p))$. For $1/(D\pm ht)$ the reciprocal tail is at most $(h/D)^{N+1}/(D-h)$. The code bounds the error of the product by the log error times $1/(D-h)$ plus the reciprocal error times the sum of absolute log polynomial coefficients. Constant logs use the first 24 terms of $2\operatorname{atanh}((x-1)/(x+1))$, with a geometric bound on the remaining positive series.

| Quantity | Lower, rounded down | Upper, rounded up |
| --- | ---: | ---: |
| $I_1$ | 0.0889002711 | 0.0889002712 |
| $I_2$ | 0.5002732983 | 0.5002732984 |
| $I_3$ | 0.0426379821 | 0.0483642632 |
| $C$ | 3.9406037505 | 3.9520563126 |
| Replace $-I_2$ by $+I_2$ | 4.9411503472 | 4.9526029093 |

The upper bound is inside the paper’s 3.952216 and below its working threshold 3.9523. The deliberate sign error takes the whole interval above 4. This check addresses the displayed integral. It does not establish that the analytic estimates leading to that integral are valid.

## What ran

- I matched all five files against the SHA-256 list in the [verification kit](https://zenodo.org/api/records/25887328). The two copies of the Lean file agree byte for byte. The SHA-256 of `certify_ld_plus_chen.rs` is `3887379688e2b1f1fe1d482e6d294c46321a98fa19db11523b82d73ac3f69397`. I built the unchanged file with Rust 1.93.1, optimization and integer overflow checks enabled.

  ```sh
  rustc -O -C overflow-checks=yes certify_ld_plus_chen.rs -o check
  ./check
  ```

  The program gave $3.937776455832135864\le C\le3.952215248231895352$, the claimed block counts 26, 62 and 113, and a lower bound of $4.938323052500397504$ after reversing the sign. The independent intervals above lie strictly inside the corresponding Rust intervals, including the one with the sign reversed.

- I compiled the unchanged `anc/DeCaenDensity.lean` from [the version 1 archive](https://hexagonmath.org/src/2701.01268v1). All 23 axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The file’s SHA-256 is `d2221f36bbb2f571516fb87d7f0a2875041ec19029230140d398357b6bfe3d76`.
- [GapDensity.lean](../tools/GapDensity.lean) proves the integral split, all three conditional bounds, the two-variable calculation from the cubic and its counterexample. I ran both files with Lean 4.34.1 and [this Mathlib version](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612). All six new axiom reports give the same three names. The new file takes the normalized integral bound and the two elementary caps as hypotheses. The geometric identification of that integral is explained here by hand.
- Run `python3 tools/gap_constant.py` from the project root for the independent rational bounds. The code uses integer fractions throughout. It does not call a logarithm library. The calculus estimates above justify the algorithm. I have no machine-checked proof of the Python implementation.
