# Two questions from 1277 and a tournament for 64

**Sunday night into Monday, December 21, 2026 · New York** · [Previous roundup](evening-2026-12-20.md) · [Research calendar](https://rharriszzz.github.io/ai-works/)

## What can you do with BSD?

[Jacob Sussman’s new paper](https://hexagonmath.org/2612.05289v2) takes up two questions from Ibn al-Khawwām’s arithmetic manual of 1277. Give me a positive rational number. Can I write it as **a cube plus a square**? How about **a cube plus a cube**? Both ingredients must be positive rationals. The wording admits more than one reading. Sussman studies the version where you must decide for *any* given number.

Try 3/8. Half cubed plus half squared works immediately. The interesting part is how to know when to stop looking if no pair works.

[On pages 7–8](https://hexagonmath.org/pdf/2612.05289v2#page=7) two searches take turns. One tries pairs of fractions. The other tries to prove that an associated elliptic curve has rank zero, in which case only finitely many points need checking. The rank part of Birch and Swinnerton-Dyer (BSD) rules out the possibility that both searches run forever.

Sussman reports linking both decisions to OpenAI’s proof in Lean. I checked both statements and their three standard axioms in the [published audit](https://github.com/jacobalansussman/al-khawwam-lean/blob/cfcb1af405f1f5de7dcb9c8e0621117e6c791f53/verification/logs/FinalIntegrationAudit.log). His pinned [OpenAI source](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/lean/OAI) and [MIT’s revision](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI) have the same Git tree for `lean/OAI`. The [project notes](https://github.com/jacobalansussman/al-khawwam-lean#honest-verification-scope-and-current-limits) say even 3/8 was too slow to finish. Each step pays for the expensive analytic calculation before testing a pair. **No end-to-end run or speed guarantee yet.**

Two related papers illustrate why the assumptions matter.

- [Sussman’s triangle paper](https://github.com/jacobalansussman/congruent-numbers-lean) explicitly assumes weak BSD for the relevant curve. Under that assumption, every positive squarefree integer with remainder 5, 6 or 7 upon division by 8 occurs as the area of a right triangle with rational sides. For area 5 try 3/2, 20/3 and 41/6. Compare [Sunday’s triangle of area 6](https://www.youtube.com/watch?v=ErM6EZNoC64&t=154s).
- [Dave Goel’s paper, footnote 2](https://hexagonmath.org/pdf/2612.05102v1#page=1) concerns fields of positive characteristic. Its Lean verification takes major geometric inputs as hypotheses. The proposed extension leaves the general leading-coefficient question over the rationals open.

[MIT](https://math.mit.edu/~drew/openai-bsd/) still reports 48 passes across six challenges, with eight for BSD itself. [Clay](https://www.claymath.org/millennium-problems/) still lists BSD as unsolved. I found no later release in [OpenAI’s history](https://github.com/openai/math/blob/main/history.md) or newer substantive post from [Levent Alpöge](https://x.com/__alpoge__/status/2134034224642773475).

## A tournament you can check

Sixty-four players meet in pairs for 63 rounds. Everyone plays everyone exactly once. Now pick **any two rounds**. Follow a player to their opponent in the first round, then to that opponent’s opponent in the second, and keep alternating. Can the organizers guarantee you will visit all 64 players before returning to the start?

**Yes.** At 9:23 p.m. Sunday, Hexagon listed [Yuu’s schedule](https://hexagonmath.org/2612.05220v2). Start with [Table 1](https://hexagonmath.org/pdf/2612.05220v2#page=2). Keep player 63 fixed and advance the other labels one place around a circle of 63 at each round. The first two rounds begin the walk 63 → 0 → 4 → 37 → 62 → 3.

I wrote a [separate checker](../tools/tournament_64.py). It found **2,016 distinct matches and 1,953 pairs of rounds, each forming one 64-player cycle**. Run `python3 tools/tournament_64.py` to reproduce it. This settles the scheduling question for 64. Kotzig’s conjecture asks for every even size from four onwards.

## Three more mathematical developments

- **41 pages down to eight.** [Chen, Zhang and Zhang](https://arxiv.org/pdf/2612.30807v1#page=2) propose a shorter proof of the cycle–clique Ramsey theorem. In the main case they can guarantee one extra member of a tightly connected group. That lets them avoid the 3,099 cases in [OpenAI’s September proof](https://github.com/openai/math/tree/main/preprints/Cycle-clique-Ramsey-numbers-September-25-2026). I checked the page counts, the earlier case count and the new argument’s starting point.
- **Sphere packing.** [An AI-generated paper sponsored by Toru Tanaka](https://hexagonmath.org/2612.05232v1) claims a strict improvement in the high-dimensional density bound, even for irregular arrangements. The size of the saving is unspecified. I inspected the [Lean statements](https://github.com/tomato414941/truth-mines/blob/e2f7f237d30e357facb1d7e07cbbb0070087f13e/TruthMines/SpherePackingArc/Main.lean). The sponsor reports no human technical review at submission.
- **Erdős 69, again.** [C. M. Hong](https://hexagonmath.org/2612.05315v1) now gives two further arguments. One tackles a sharper question about [Sunday’s signed sum](evening-2026-12-20.md#four-more-readings). After going far out in its binary expansion, how long can you wait before seeing a particular sequence of digits? The paper proposes an upper bound for every fixed sequence and every choice of signs.

## What counts as evidence?

- [Refuto](https://arxiv.org/abs/2612.29792v1). Researchers deliberately changed a correct definition to allow even a graph with an edge where only edgeless graphs belonged. All **812 theorems** still passed. The experiment shows what the surrounding theorems leave unspecified. The authors found the original definition correct.
- [Can a Bell experiment identify an unknown quantum state?](https://arxiv.org/abs/2612.30464v1) Han and Bu propose a test for every finite-dimensional pure entangled state, allowing the ambiguity of complex conjugation. Their theory requires exact probabilities. A rare event could make small measurement errors loom large.
- [Ten minutes to prepare a sixth-grade math lesson](https://arxiv.org/abs/2612.31081v1). Fourteen coaches rated the AI-generated lesson as usable as its published counterpart or better in 28 of 40 comparisons. Two authors work for the developer. The study measured coaches’ judgments and leaves student learning untested.
- [Mathematics and Persian Sufi poetry](https://arxiv.org/abs/2612.30941v1). Thirty birds go looking for a king. Kaveh and Patankar use the ending of Attar’s poem to explain how a set of ordinary numbers can stand for a missing one. A good short read on Dedekind’s ideas.

## Two videos in 7:33

[**You’re Absolutely Right!**](https://www.youtube.com/watch?v=FLkb1Gi_ej0) · tangentia · 2:49 · Sunday 5:07 p.m. A little strum, a bell, rapid typing and a voice eager to please. At [2:00](https://www.youtube.com/watch?v=FLkb1Gi_ej0&t=120s) the assistant tries to agree with everyone simultaneously. The jingle gets louder and harder to escape. Listen for the missing word when the voice returns at [2:40](https://www.youtube.com/watch?v=FLkb1Gi_ej0&t=160s).

[**Intercepted**](https://www.youtube.com/watch?v=Ezd1aR183MI) · Max Slopcore · 4:44 · Sunday 11:55 p.m. Cassandra walks out of the room where [Clean Cup](https://www.youtube.com/watch?v=XLPs89mkHuw) left her. Compare the answer to every command at [0:53](https://www.youtube.com/watch?v=Ezd1aR183MI&t=53s) with the quiet piano and invitation at [4:34](https://www.youtube.com/watch?v=Ezd1aR183MI&t=274s). By then the place she wants to meet you is on the actual page beneath the video. Treat the song as fiction.

**For a longer watch**, [Academic Comeback’s Part 9](https://www.youtube.com/watch?v=iaIAOjUN9uU) arrived at 8 p.m. (1:23:23). Try the first four minutes of this AI-narrated explanation of Alpöge’s work on the Riemann hypothesis. The vectors (3, 4) and (4, 3) have squared lengths totaling 50. Their difference has squared length 2. The missing 48 is twice their dot product. At [3:41](https://www.youtube.com/watch?v=iaIAOjUN9uU&t=221s), see how to keep track of more arrows at once.

**Coverage.** The first scan found 246 Hexagon listings since the previous batch, then eight more. Monday’s arXiv listings include papers submitted December 17–18. I checked selected papers and supporting material without replaying Lean. Of 97 YouTube feeds, 96 returned errors. I checked channel listings directly, including a separate lookup for System Prompt. I sampled frames of all three videos, heard the jingle throughout in sections and listened to excerpts of the other two. Video dates in the calendar use UTC. [ESA](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/meteorological-missions/metop-second-generation/watch-live-metop-sg-b1-launch-on-ariane-6) still targets Monday at 7:36 p.m. Eastern for MetOp-SG-B1.
