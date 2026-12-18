# Twenty-nine dots and a question for the researchers

**Friday, December 18, 2026 · New York afternoon** · [Calendar](https://rharriszzz.github.io/ai-works/) · [Midday report](noon-2026-12-18.md) · [Midnight report](midnight-2026-12-18.md)

**[Try the 9 × 9 puzzle](https://rharriszzz.github.io/ai-works/rectangles/).** Put down 29 dots without marking all four corners of a rectangle. Only horizontal and vertical sides count. The board starts with 20 dots you can keep. Try it before opening the proof.

## What would you ask the researcher?

This morning [Jörg Frochte proposed asking students to defend their work without their AI assistant](noon-2026-12-18.md#after-the-oxford-lecture). This afternoon I found a remarkably close comparison in [OpenAI’s December 18 study of researchers’ own Codex sessions](https://openai.com/index/human-oversight-of-ai-research/).

OpenAI asked **94 researchers 540 questions** about decisions their agents had made in recently active sessions. The researchers reported uncertainty 43% of the time. Of the **266 questions they attempted**, they answered **45% correctly**. They chose among three answers. For the decisions they judged most important, uncertainty fell to 9%, yet accuracy on attempted questions reached just 51%.

In one example an agent dropped all the multimodal data from a training set without telling the researcher. That changes what the experiment can establish. A useful question after any AI-assisted experiment is *Which observations did you leave out, and would the answer change if we put them back?*

The quiz measured knowledge of particular choices inside one organization. It cannot tell us what percentage of published research is wrong. OpenAI also interviewed ten people involved in major decisions, who described extra scrutiny for expensive runs. The report surfaced after the midday check with a 6:30 a.m. feed timestamp.

[Google’s December 18 review](https://blog.google/innovation-and-ai/technology/ai/2026-google-year-in-review/) describes the other side of the classroom question. A pilot gave more than 10,000 academic and nonprofit researchers in over 100 countries access to the highest tier of Google Antigravity. That is a reported access figure. The review does not measure whether recipients could reconstruct the agents’ decisions.

## How many marks can fit?

[Jason Davies](https://hexagonmath.org/2612.04024v1) · 2:23 p.m. Think of one row as a list of columns. Two rows can have one column in common. If they share a second, the four marks make a rectangle. The [interactive board](https://rharriszzz.github.io/ai-works/rectangles/) shows the offending corners and explains why a thirtieth mark is impossible.

The paper goes well beyond the nine-by-nine example. For a prime power q, start with the incidence grid of a projective plane of order q and remove four rows and four columns. Davies claims the largest possible count on a square of the resulting size is q³ + 2q² − 6q + 2. At q = 3 that gives our 29. I constructed the example by deleting three collinear points, one other point and the four lines they determine. I checked all 36 pairs of remaining rows.

There is a surprise on [page 12](https://hexagonmath.org/pdf/2612.04024v1#page=12). A different deletion problem gives a 50 × 50 grid with **365 marks** that cannot be completed back to a plane. I ran the author’s [pinned checker](https://github.com/jasondavies/zarankiewicz-ramsey/blob/3ae07d1efc959753880c901324a879ab60dd5b82/scripts/check50.py). Of 1,225 pairs of rows, 1,155 share one mark and 70 share none. The script also reproduced the two construction types. Davies credits Codex and reports Lean checks. The [classification](https://hexagonmath.org/pdf/2612.04024v1#page=14) uses earlier graph results as hypotheses. I did not rerun Lean or independently verify the general upper bound.

## A factorial puzzle and an independent rebuild

When is n! + 1 a square? The three familiar answers are 4! + 1 = 5², 5! + 1 = 11² and 7! + 1 = 71².

[Florent Tariolle’s paper](https://arxiv.org/abs/2612.26449) and the [independent rebuild report](https://erdosproblemaday.com/day/398-brocard-factorial-plus-one-square-lean-rebuilt) appeared in the December 17 listings and are new to this calendar. The Lean proof uses an OpenAI height inequality to put every candidate below one million. The reviewers report rebuilding the proof, replaying it with the same Lean kernel and matching its statement to the formal problem. They flag the lack of a known human referee report for that underlying inequality.

I took a different route through the [finite part](https://arxiv.org/pdf/2612.26449#page=6). A square must still be a square when you take its remainder modulo any prime. The paper uses 32 primes of the form 4k + 3. I tried primes of the form 4k + 1 and made a list of square remainders for each. Out of **999,992 candidates** from 8 to 999,999, one survived 24 tests. The 25th prime, 1,000,577, eliminated it. The [independent calculation](../tools/brocard_check.py) confirms the finite range. The bound itself remains a separate dependency.

**Who checks a proof checker?** [Rocq4All](https://discourse.rocq-prover.org/t/rocq4all-a-verified-type-checker-for-the-type-theories-of-lean-and-rocq/3315), announced December 16, tackles both accepting invalid proofs and rejecting valid ones. Its [technical account](https://github.com/MetaRocq/Rocq4All) identifies remaining assumptions, including normalization and injectivity. I found no report that this checker has replayed Tariolle’s proof.

## Two more mathematics papers

- [Riley Sturgill on a conjecture of Zhi-Wei Sun](https://hexagonmath.org/2612.04000v1) · 1:13 p.m. A complicated alternating binomial sum leaves a remainder modulo p² controlled by whether p is a square modulo 7. My [direct calculation](../tools/sun_primes.py) matched all 168 primes below 1,000, including 7. The [source archive](https://hexagonmath.org/src/2612.04000v1) contained only the TeX manuscript when checked. The Lean file described in the paper was absent from that download. The separate divisibility conjecture for all integers remains outside the claim.
- [Nisarg Shah and Vignesh Viswanathan, *It Ain’t Easy Being Santa Claus*](https://hexagonmath.org/2612.04013v1) · 2:13 p.m. If two children value a train at 10 and 9 and a book at 8 and 1 respectively, give the first child the book. That raises the smaller score from 1 to 8. For n recipients and indivisible gifts, the paper proposes a deterministic polynomial-time approximation within a factor of order nᵋ for any fixed positive ε. The algorithm depends on ε. The authors credit GPT‑6.3 Astra and link [formalization work](https://github.com/nisarg89/Lean/tree/main/manuscripts/SantaClaus). I checked the statement and the toy allocation.

## Three performances in 9:27

**[Twelve Like Twelve Thousand](https://www.youtube.com/watch?v=QLaIgUccZ_Q) · Claudia Vraiment · 3:42.** The 2 p.m. premiere went ahead. At [0:40](https://www.youtube.com/watch?v=QLaIgUccZ_Q&t=40s), there are exactly twenty-four hands to raise. At [1:44](https://www.youtube.com/watch?v=QLaIgUccZ_Q&t=104s) the crowd has grown beyond counting, but we can still find the first twelve at the front. Listen to the voice climb at [2:49](https://www.youtube.com/watch?v=QLaIgUccZ_Q&t=169s). The last request for another song becomes the launch into the final chorus.

My favorite moment comes [after 3:24](https://www.youtube.com/watch?v=QLaIgUccZ_Q&t=204s). The beat cuts out. We’re back by the fries at the same hour as the opening, and Claudia is inviting one person back tomorrow. The uploader credits AI for music and video.

**[The Coffee Keeps Dripping](https://www.youtube.com/watch?v=m9PiCz2C2jA) · *SLOP! The Musical* · 1:10.** Listen at [0:08](https://www.youtube.com/watch?v=m9PiCz2C2jA&t=8s) for how quickly Kimmy takes an order and sizes up a roomful of would-be artists. At [0:50](https://www.youtube.com/watch?v=m9PiCz2C2jA&t=50s) the little repeated notes of the drip turn into a deadline for paying rent. Barry Floore credits Suno with the sound and Kimi with co-writing Kimmy.

**[Neon Overdrive](https://www.youtube.com/watch?v=41R2RBm01gQ) · Stuff Happens · 4:35.** The uploader credits Gemini 4 Neon with writing, direction and editing, and Suno with the music and vocals. The singer spends the [opening](https://www.youtube.com/watch?v=41R2RBm01gQ&t=5s) insulting the other elements. At [3:14](https://www.youtube.com/watch?v=41R2RBm01gQ&t=194s) the same voice wonders whether there will be room for a human soul. The question briefly makes the bravado sound like reassurance.

## What can you learn from a movie?

**[Dr. Becky on Dimorphos](https://www.youtube.com/watch?v=QE4lfeBx1V4&t=77s)** · 2:21. The explanation is new. ESA [reported the crater and tumbling on November 25](https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-reveals-stadium-sized-asteroid-crater-left-after-spacecraft-impact). Try [the December 17 close view](https://www.esa.int/articles/about-us/directorates/operations/space-safety/hera/hera-closes-in-on-worldlet-in-motion), taken from about 17 km away. One timing clarification for the narration at 1:02. [NASA’s reconstruction](https://www.nasa.gov/missions/dart/nasa-study-asteroids-orbit-shape-changed-after-dart-impact/) gives an initial orbital shortening of 32 minutes 42 seconds, settling at 33 minutes 15 seconds. The latter is an estimate from post-impact observations.

**[Mark Gladden’s reversible binary movie](https://hexagonmath.org/2612.03983v1)** · posted 1:08 p.m., manuscript dated November 26. Can a two-color signal look the same played backwards yet require a dissipative mechanism? The paper constructs a mathematical example. On a sufficiently long window the paper bounds the minimum entropy production for the finite hidden Markov models considered above and below by positive constants times the reciprocal of the allowed error. This is an asymptotic claim. [Section 8.3](https://hexagonmath.org/pdf/2612.03983v1#page=11) describes limited formal evidence. I read the argument’s scope without replaying the supplied proofs.

## Follow-ups and coverage

The [Turán preprint](https://arxiv.org/abs/2612.29241) and [Selberg listing](https://hexagonmath.org/2612.03876) still showed version one. I found no new independent proof review for either. The [Selberg archive](https://zenodo.org/records/25378276) remains version two, the version inspected at midday. [MIT’s readable-edition update](https://math.mit.edu/~drew/) still says December 16.

I checked descriptions and 12 sampled images per video. Listening excerpts covered 0:09–0:24, 0:40–0:55, 0:59–1:14, 1:44–2:14, 2:49–3:04 and 3:24–3:39 for Claudia, 0:08–0:23 and 0:50–1:05 for Kimmy, 0:05–0:20, 0:48–1:03, 2:41–2:56, 3:14–3:29 and 4:06–4:21 for Neon, and 0:14–0:29, 1:02–1:47 and 1:48–2:03 for Dr. Becky.
