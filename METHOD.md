# Evidence and research handoff

## Checking for new work

Run `python3 tools/check_new.py --channels 106 --changes` for an on-demand first pass. The [source review](reports/sources-2026-12-28.md) describes 89 non-video inputs and the manual checks, including conference proceedings and manufacturers. With 106 recent channels and four pinned ones the December 29 evening pass checked 201 sources, including John Baez’s [Azimuth posts](https://johncarlosbaez.wordpress.com/feed/) and his [comments](https://johncarlosbaez.wordpress.com/comments/feed/). Look for new replies on older articles. Confirm the author and context on the thread before citing a comment. Four requests run concurrently. The script uses the Python standard library and New York time zone data.

Physics now includes every condensed-matter arXiv group, applied physics and additional experimental and theoretical fields. Check earlier work in the dated listings. For electronics and semiconductors, record stage and date, separate simulations from measurements, and check the manufacturer's documentation for exact product variants. For music, review cs.SD and eess.AS. Sihun Lee and Sabine Hossenfelder remain pinned. Use `--channels 0` to skip video entirely.

Each row gives the feed time in New York (date only for Semiconductor Today), review status, source, title and link. It checks the past 48 hours of available entries, groups cross-listings, skips known URLs and video IDs, and flags higher paper versions. Unversioned calendar links are treated as version one, so verify what the earlier report actually read. A feed date can be an announcement date. Check the original for the submission date.

The first `--changes` run lists all candidates. Each successful run replaces the ignored local `data/last-scan.tsv` with the complete candidate list before applying any title filter. A later run surfaces new links, versions and changed titles among those candidates. When all arXiv feeds return empty, the reader warns and keeps the previous arXiv entries for comparison while updating the other sources. Check the dates on the subject pages during this gap. On a failed feed it names the source, exits with a nonzero status and keeps the previous snapshot. Run without `--changes` for a fresh list without writing a snapshot.

```bash
python3 tools/check_new.py --changes
python3 tools/check_new.py --match '(?i)Gadget Game|Fibonacci|proof|poetry'
python3 tools/check_new.py --hours 72 --channels 35
```

Use this to find leads. A short feed can roll over between checks. Hexagon’s [main feed](https://hexagonmath.org/feeds) holds only 50 works. Check subject listings, official release and verification pages, channels outside the sample and direct searches as well. Look separately for corrections to existing URLs and future premieres. The script leaves recommendations, publication and scheduling unchanged.

**Jihao Liu’s site gets at most one scan per New York calendar day.** The regular feeds never visit it. Before any manual check, run `python3 tools/check_new.py --claim-liu`. This reserves the day locally without contacting Liu. If it says to skip, use the saved findings for the rest of that day. If reserved, open [the full index](https://jihaoliu.org/liuxiv.html?show=all) once in Chrome. Pick out titles ending in ★★★ from that same page, then review the rest locally. The red stars indicate Liu’s personal favourites. Record changes in versions and human verification. On a fresh checkout consult the last report before reserving a visit. Search by author and identifier in addition to titles. For example, [Hexagon’s author-name search](https://hexagonmath.org/search?q=Jihao+Liu) found a review whose title gave only the liuxiv number for Liu’s Langlands paper. Record versions separately from later reviews and distinguish an author’s AI checks from independent formal verification.

For the one daily liuxiv check, use Richard’s regular Windows Chrome session. Launch `C:\Program Files\Google\Chrome\Application\chrome.exe` explicitly with `--new-window` and the full index URL. On December 30 a headless session stopped at a verification screen. The normal session loaded the list. On Windows the document text is available through UI Automation’s TextPattern. Scope the read to that new window, verify its exact document URL and count the numbered entries against the total. Check the stars and verification labels on the same page. Some entries refer to comments about a superseding paper. Record those separately from explicit check marks. Avoid a second fetch or opening the individual papers on Liu’s site during the daily scan.

## Six-subject digest · 25 December 2026

Follow the [current charter](OBJECTIVES.md) across all ten areas. Keep dated reports in reports/ with links to research papers, announcements, verification records, presentations and other evidence. Record the publication date separately from the date discovered. Label preprints, distinguish models from observations and attribute independent checks. State what Codex or ChatGPT actually verified. Link earlier reports when a result changes. Record the latest report in HANDOFF.md and PROGRESS.md.

Use one record per upload in [works.json](data/works.json). The optional `categories` array uses `mathematics`, `science`, `physics`, `condensed-matter`, `electronics`, `semiconductors`, `ai-research`, `ai-society`, `ai-music` and `arts`. Older entries without the field default to arts. The first category determines the catalogue section. All categories are searchable with `python3 tools/catalog.py find ai-research` or the corresponding category. Keep presentations as leads with direct sources, evidence and limitations. The existing references and studies are artistic analyses. Preserve the difference between an AI research subject and AI production credits. Use dated reports for standalone non-video findings, with the existing poem and drama records for creative texts.

Use `ai-music` for research and tools that help musicians analyse, write, edit or perform music. In any subject, add `Researcher evaluations` to a video’s `themes` or a digest item’s `tags` when a researcher tests an AI tool in their field and gives concrete evidence of its strengths and limits. Establish the researcher’s expertise and describe the task, results, errors and time or cost when known. Distinguish selected demonstrations from systematic comparisons. See [Lee’s evaluation](reports/sihun-lee-2026-12-25.md).

Use `ai-society` for work about the human consequences of AI. The [Goriely lecture](reports/goriely-2026-12-17.md) illustrates the distinction between a speaker’s experience and a paper’s documented AI credits. Keep the event and upload dates separate. For selected passages, add an optional `moments` array of increasing integer `seconds` and descriptive `label` values. State the extent of viewing and listening independently of these links.

The [December 15 digest](reports/digest-2026-12-15.md) records the original evidence. Engagement snapshots for the nine educational presentations were collected separately on December 16 UTC using public metadata. No new playback was used in the charter update.

## Session 3 update · 14 December 2026, New York

[Timing and evidence](reports/session-3-2026-12-14.md#evidence-and-timing) documents a check on two passage lengths using `tools/listen.py`. The optional `--match-length` sets the comparison length in seconds. Try a second length and listen to both locations before treating a match as a musical return. Inspect small on-screen labels at a larger size when a claim turns on what the character remembers. Record a revised reading in the dated report and the upload’s `session_3` field. This session dates collection snapshots by UTC, one day ahead of its local report date.

## Session 2 update · 14 December 2026

See the [listening study](reports/listening-2026-12-14.md) for the overlapping Chrome playback, evidence boundaries, numerical experiments and optional offline WAV tool. The opening-only account below describes session 1. The linked [essay](reports/session-2-2026-12-14.md) adds the comparison readings. Earlier fields remain intact. A video’s optional session_2 object points to new evidence, independent of tier. The labelled first-session studies preserve their original scope.

Keep the one-upload unit for video. The [poems](data/poems.json) and [drama](data/drama.json) use stable reading URLs, with publication fields explaining which edition or premiere is dated. Search them separately from the YouTube feedback log. The session_2 section of [trails](data/trails.json) records the additions and outstanding questions. Earlier open items are historical. Recheck the latest handoff before repeating searches.

## Scope of the first pass

Collected on 2026-12-14 UTC. The unit is one creator or publisher upload keyed by YouTube ID. The 55 records include 3 references, 16 additional studies and 36 other leads. The alternate *AI Sycophant* and the two eras of *P(doom)* are intentional comparisons. The two *Nothing Went Foom* songs have different authors and compositions. Even treating each of the first two pairs as one leaves 50 additional candidates.

I started with each title and maker, verified the uploader, inspected the three channel video tabs, and compared public watch-page suggestions. *Hold Still* was easier to find through Johnson’s uploads than a title search. I followed playlist and commenter links, creation credits and named influences. I then searched for work beyond song channels, including AI film festivals, independently made shorts and human-performed writing experiments. [Discovery trails](data/trails.json) record productive routes, aliases and leads for the next pass.

Inclusion required a credible AI connection in the subject or the dramatic device. Some comparison pieces have no demonstrated AI production. I retained them for the topic. View count played no role in selection. Studies were chosen for close connections, contrasts, distinct forms and enough evidence to do more than repeat a description. This is a predominantly English-language, late-2026, recommendation-influenced sample. No claim to map the whole field or establish the first use of a genre name.

## Poetry and meter in future searches

Seek poems about AI and human–AI relationships in literary journals, readings, spoken-word performances, verse drama and songs. Give iambic and dactylic verse particular attention. Record why the poem matters beyond its meter and distinguish the subject from any documented AI contribution to writing or performance.

Scan several lines before describing a sustained meter. Track weak–strong pairs in English iambs and strong–weak–weak groups in English dactyls. For classical quantitative verse, track syllable length instead. Mark shifts, substitutions and pauses. Explain how the pattern sounds, what expectations it sets up and how a departure affects the thought or emotion. When audio is available, compare the delivery with the written line. Keep musical tempo separate from poetic meter.

For example, revisit [Hold Still at 0:11](https://www.youtube.com/watch?v=LQlMVAPjGEU&t=11s). Two short clauses can each be read as three iambs. Why does the second speaker's answer sound so final when it fits the first speaker's rhythm so neatly? Treat this as a local reading until more lines have been checked.

Catalogue video performances in works.json. Record text-only discoveries separately in data/poems.json when the first is found, using a stable source URL, poet, title, publication details, themes, AI credits, scansion evidence and a reason to read. Link any performances to the poem.

## What I could inspect

| Evidence | What worked | Boundary |
|---|---|---|
| Account access | Existing read-only setup and Google client environment identified. One refresh attempt returned invalid_grant. | No reauthorization, private playlists, account history or cookie imports. Public results were sufficient for discovery. |
| Upload metadata | Existing yt-dlp 2026.12.06 in the adjacent sprites environment, public search, channel tabs, playlist inventory, descriptions, public watch pages, date, duration and visible counters. | Counts change and some public totals are abbreviated. Duration is whole seconds and may differ by a second from the player. Dates use UTC. |
| Comments | A small top-ranked sample capped at 18 including up to three replies per upload where available. Selected comments have direct links. | Ranking, deleted replies, language and availability bias reception. No sentiment percentages. The extractor’s capped comment run overwrites the count with the sample size, so all published totals were collected separately without comments. |
| Lyrics | Telosapien’s description contains a sectioned lyric. English nonautomatic captions were accessible for that video and Hold Still. Tell Me No used automatic English, checked against opening audio, text visible in frames and secondary descriptions. | Nonautomatic identifies the track type, not who typed it. ASR can mangle names, labels and jokes. A subtitle request returned HTTP 429. I left unverified captions out of the readings. |
| Picture | Public player storyboard previews at 320×180 for references, 20 samples each plus closer passes over key changes. For the 16 studies and four other leads, 12 distributed frames at 160×90 each. | These are direct images from preview sequences. Times are approximate, usually on a two-second grid. Tiny print, motion, exact cuts, facial performance and lip sync can be missed. No complete moving-picture pass. |
| Sound | Isolated, muted Windows Google Chrome playing public YouTube pages. The normal audio element fed Web Audio. I heard three short extracts per reference. I measured a separate opening envelope. | Longer sessions and seeking lost the analysis state. Only the uninterrupted openings were usable. No direct listening for the 52 additional entries. Sound claims there come from text, production notes or explicit formal inference. |
| Model access | Local audio samples and contact sheets could be passed into the model. A synthetic video-tool test also passed audio. | The video-understanding connector expects a file or upload, not a YouTube URL. No source video was uploaded to it. A transport test alone would not establish analysis of a work. |

The project stores paraphrases, selected statistical peaks and links. It contains no raw audio, video, frame sheets, transcript files, full lyrics, copied comment threads, credentials or public-player stream URLs. Linked production pages and leads sometimes point to further material not independently checked. The analyzed field identifies what was actually used. In particular, the gallery’s production breakdown is evidence for anabology’s own films, not for every later Claudia appearance.

## How the timing estimates were made

The browser ran from C:\Program Files\Google\Chrome\Application\chrome.exe with a temporary profile. On each public watch page I confirmed the title and player duration. Audio measurements were made at 48 kHz in blocks of 2,048 samples. From about 4 to 34 seconds I reduced each 256-sample sub-block to squared energy, squared first differences, and the absolute value of its sample sum. The last two roughly emphasize fast and slow changes. I compared autocorrelation and peaks of the mean-centred log envelopes, then checked audible accents, attacks in short-time spectra and phrase spacing. Estimates are simple counting hypotheses. They are not transcriptions, key identifications or certified time signatures.

| Upload | Selected recurring rates per minute | Interpretation |
|---|---|---|
| Working as Intended | 128.1, 130.6, 260.2, 520.1 | Roughly 130. The spectrum is less clean here. Repeated attacks near 0.23 and 0.46 seconds and line lengths help. |
| Tell Me No | 87.5, 88.2, 175.8, 176.0 | Roughly 88 with a clear twice-as-fast pattern. |
| Hold Still | 59.9, 120.0, 120.2, 240.5 | The slower level is quite plausible. The captioned refrain’s first four starts are spaced 4.00, 3.95 and 4.00 seconds apart. |

The listening windows were approximately 7–15, 16–24 and 25–33 seconds per song, mono at 12 kHz after averaging groups of four samples. This limits timbral detail and excludes stereo placement. The pulse analysis used the original-rate input. No full-track BPM, chord progression, vocal authenticity, model identity or creator intent can be deduced from these figures. A pause or a whispered attack is a more useful observation than the number alone.

## Maintaining the data

The title field preserves the displayed upload title. Short titles are editorial. Creator is the channel name. Direction and other authors are described separately. Each engagement entry has its own date. A null value means unavailable. The analysis field is null for leads. A study’s idea, writing, imagery, music and audience fields are independent qualitative judgments or explicitly attributed reports. Confidence describes the evidence for that reading, not its quality. A missing warning means unchecked. Feedback joins on youtube_id and stays private.

Public metadata can be refreshed selectively from this folder using the existing tool when available and permitted. This takes no action for an already covered date.

```bash
python3 tools/refresh.py --yt-dlp ../sprites/.venv/bin/yt-dlp Z6_ENp_fO_Y rBkiqXSZHCo LQlMVAPjGEU
python3 tools/catalog.py check
python3 tools/catalog.py render
```

For new research, use public page metadata, inspect captions only when available, and compare lyric versions. When a service refuses a request, leave that evidence missing and consult creator sources. Avoid inferring reuse of an AI tool from the uploader’s other credits. Preserve negative findings. The one-off collection and Chrome inspection scripts were specific to this session. The reusable software handles offline validation, feedback, report generation and optional engagement refresh. The viewing and listening judgments require a fresh review.
