# Five Gaussians, twenty peaks

**January 1, 2027 · New York** · [Explore all twenty peaks](https://rharriszzz.github.io/ai-works/modes/) · [Night edition](night-2027-01-01.md)

The [planar paper](https://hexagonmath.org/2701.01232v1) gives a particularly good way to see why counting the components can be misleading. A single Gaussian density in the plane can be stretched out like a ridge. Put five of those ridges across one another at the right angles and the middle of the picture already has fifteen peaks. Each ridge also has its own high point far away.

The proposed maximum for five components was $\binom{6}{2}=15$. **Twenty is a lower bound.** Finding one extra peak suffices to contradict an upper bound. Proving that no further peak exists would require a different argument.

## One finite example

David Tarkenton gives the five rational unit normals $n_i$ on [page 11](https://hexagonmath.org/pdf/2701.01232v1#page=11). I used those directions, his common offset $d=25/16$ and [equation (2)](https://hexagonmath.org/pdf/2701.01232v1#page=4). I fixed the stretch at $s=1000$. With $t_i$ the counterclockwise quarter-turn of $n_i$, the component mean is $d n_i+s t_i$. The standard deviations are 1 along $n_i$ and 1,000 along $t_i$. All weights are one fifth.

Multiplying the density by $10{,}000\pi$ gives this convenient sum with the same maxima.

$$F(x)=\sum_{i=1}^{5}\exp\left[-\frac12\left((n_i\cdot x-d)^2+(t_i\cdot x/s-1)^2\right)\right].$$

I used Newton’s method to locate fifteen candidates near the center of the actual mixture. I started on each normal at signed distances −1.81, 1.92 and 5. I rounded the results to twelve decimal places, then discarded the optimizer’s judgment about the answers. For the last five candidates I used the exact means.

The [checker](../tools/gaussian_modes.py) treats the fifteen saved decimal points as rationals. It reconstructs the five remote centers exactly. For each center $p$ it proves that the function has a strict local maximum inside the closed disc of radius $r$ by bounding the gradient and Hessian.

| Locations | Discs | Radius $r$ | Curvature bound $c$ | Largest gradient bound divided by $cr/2$ |
| --- | ---: | ---: | ---: | ---: |
| Two sets on the ring and the outer tips | 15 | $10^{-6}$ | $10^{-3}$ | below 0.00114 |
| Near the means | 5 | $10^{-9}$ | $5\times10^{-7}$ | below $1.02\times10^{-29}$ |

The smallest center separation is about 1.0483. All 190 pairwise disjointness tests use squared distances and exact arithmetic. The [viewer](https://rharriszzz.github.io/ai-works/modes/) draws the fifteen central discs as dots and uses a separate diagram for the distant five. You can inspect a one-dimensional cut at every marker.

## Why the tests work

For a term $e^{-\lVert Bx-b\rVert^2/2}$ the operator norm of $B$ is 1. Write $u=\lVert Bx-b\rVert$. On three arbitrary unit directions, differentiating three times bounds the absolute value of that derivative by $(u^3+3u)e^{-u^2/2}$. The two parts attain their maxima at $\sqrt3$ and 1, respectively, and their sum is below 5. The Hessian of the sum can therefore change in operator norm by at most $25r$ across a displacement of length $r$.

At each center the checker verifies that $H_F(p)+(c+25r)I$ is negative definite. It bounds the two diagonal entries above by negative numbers and checks that their product beats the squared upper bound on the magnitude of the off-diagonal entry. Throughout the disc the Hessian is then bounded above by $-cI$.

Finally it checks $\lVert\nabla F(p)\rVert_1 < cr/2$. Taylor’s theorem bounds the increase anywhere on the boundary by $r\lVert\nabla F(p)\rVert_1-cr^2/2<0$. The maximum on this compact disc must lie inside. Strict concavity gives uniqueness there.

To enclose $e^{-z}$ for $0\le z<160$, the checker uses the alternating series at $z/256$ through degrees 31 and 32. It rounds the endpoints outward and squares the interval eight times with outward rounding. For $z\ge160$, the interval from 0 to $2^{-160}$ suffices. The derivative bounds use exact fractions throughout. This is a local computation supported by the calculus argument above. The Python implementation has no formal verification.

## Which statements did the registry check?

Three papers appeared between 9:13 and 9:24 p.m. Eastern. Hexagon dates them January 2 UTC. The Lean records are from **December**. I checked the SHA-256 of each pinned challenge against the corresponding public record and inspected the statements. Each record lists nanoda and con-ron. I did not rerun these proof exports.

| New paper | December record | What to look for |
| --- | --- | --- |
| [Planar construction](https://hexagonmath.org/2701.01232v1) | [3 targets](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000169&version=1) · [Challenge](https://github.com/dtarkent2-sys/gaussian-mixture-modes/blob/4d077ad0ad6bd29992d42d04c264b3db383564f8/Challenge.lean) | A passage from ridges to mixtures, the five-component example and a family with $3m$ components. The paper treats its extension to arbitrary counts separately. |
| [Combining examples](https://hexagonmath.org/2701.01249v1) | [12 targets](https://palomar-registry.org/entry?id=PALOMAR-2026-12-20-000023&version=1) · [Challenge](https://github.com/dtarkent2-sys/gaussian-mixture-modes-direct-sum/blob/e378d87431c5c2ef8e19b9a599480232e64815cb/Challenge.lean) | A construction adds dimensions and component counts while multiplying certified peak counts. Two planar fives give ten components and at least 400 peaks in four dimensions. |
| [Every dimension from two up](https://hexagonmath.org/2701.01250v1) | [7 targets](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000168&version=1) · [Challenge](https://github.com/dtarkent2-sys/gaussian-mixture-modes-universal/blob/31d62732fb8429bc0df5b922c4df3b015c9df5f7/Challenge.lean) | For each dimension and finite cutoff a single sequence of terms works for each initial segment up to that cutoff. The resulting lower bound beats the proposed ceiling for every component count from three up. |

Tarkenton credits Hermes Agent, Proof Finder and Codex among the tools used in this work. He describes partial human understanding. For the first paper he credits ChatGPT with the distant-line extension and a four-component example. The published certificates concern existence. My choice of 1,000 and the direct finite-mixture test above are additional checks.

Run `python3 tools/gaussian_modes.py` from the repository root to check the data used by the viewer. Add `--write` to regenerate the fifteen numerical candidates before verifying them.
