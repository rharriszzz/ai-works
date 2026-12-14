# Listening across the whole song

**Session 2 · 14 December 2026 · [Interpretation](session-2-2026-12-14.md) · [Session 1 baseline](../METHOD.md)**

## What was accessible

- The existing public metadata reader in the adjacent sprites environment returned upload descriptions, channel inventory, public playlists, date, duration, engagement, captions and storyboard information. A direct media request returned HTTP 403. I stopped that route. On fresh comment checks I requested at most 12 entries per upload, with up to two replies per thread. Counters came from separate metadata calls. I used no account refresh, private playlists, cookie imports or attempts to defeat access controls. The video-understanding connector needs a file or attachment. I didn't send it YouTube URLs or upload third-party recordings.
- Normal playback worked in a temporary, muted Google Chrome profile on Windows. The first uninterrupted runs errored around 41–44 seconds. Public links to specific times played correctly, including the endings. I used overlapping sections, at normal speed, checking video ID, duration and whether the player was showing the intended material. A full scratch volume interrupted some early measurements. I replaced the incomplete coverage in a separate scratch directory. No scratch data is needed by the catalogue.
- I passed the resulting mono sound to the model in short, consecutive listening windows of up to 18 seconds. Playback clocks and sample counts cover all three from the opening into the final decay. There can be tiny discontinuities, particularly at window joins. No complete real-time moving-picture review, stereo assessment, claim about the original master or precise lip alignment. Additional listening included the two *AI Sycophant* edits (13–30 s), *Dear ChatGPT* (about 1–31 s), *Every Word I Know* (228–256 s) and *Absolutely Not* (218–254 s). For the other eight short comparison excerpts see the linked timestamps in the essay and session_2.evidence in works.json. Each was 16–17 seconds.
- Chrome's 48 kHz Web Audio output was reduced to mono, 4,096-sample blocks, averaging each group of four to 12 kHz. This cheap filter loses high-frequency detail and may alias. Log the player clock at each block. Discard material after a duration or item change, including autoplay. Check median clock minus elapsed samples and compare overlaps by normalized cross-correlation within ±100 ms. Use the clock where the match is weak. I retained the earlier overlap and took the new tail, with no time stretching. Several joins had correlations below 0.65, particularly Telosapien at 182 and 214 s. Allow a few tenths of a second, more for captions. Treat sudden changes near joins skeptically.

| Public player | Approximate duration | Section starts in seconds, including some redundant checks |
|---|---:|---|
| [Hold Still](https://www.youtube.com/watch?v=LQlMVAPjGEU) | 243.67 | 0, 38, 72, 106, 140, 175, 209 |
| [Tell Me No](https://www.youtube.com/watch?v=rBkiqXSZHCo) | 235.92 | 0, 38, 66, 100, 134, 168, 200, 226, 230 |
| [Working as Intended](https://www.youtube.com/watch?v=Z6_ENp_fO_Y) | 269.80 | 0, 37, 55, 86, 118, 150, 151, 182, 214, 235 |

## Repeating the analysis

Use an authorized local mono WAV. The optional [script](../tools/listen.py) needs NumPy and SciPy. The catalogue itself still runs with the Python standard library. Trim end times to your copy. Files, player sessions and exact clocks vary. Reproduce the relationships before comparing decimals.

```bash
python3 tools/listen.py hold.wav 0 243.66 --match 40
python3 tools/listen.py tell.wav 0 235.92 --match 67
python3 tools/listen.py working.wav 0 269.8 --match 60
python3 tools/listen.py tell.wav 207.6 222.6 --grid 88 --step .1
python3 tools/listen.py working.wav 193 207 --grid 130
python3 -m unittest discover -s tools
```

**Signal path.** At 12 kHz use a 100 ms Hann window, 10 ms hop and 4,096-point Fourier transform. Sum positive changes in log-compressed spectral magnitude for an attack curve. Find peaks separated by at least 120 ms with prominence at least one standard deviation. Autocorrelate after mean subtraction. A lag of 50 frames gives 120 events per minute. For a chosen short grid, maximize mean attack strength over offsets 10 ms apart. This estimates a pulse phase. It cannot assign beat one. Blockwise analysis can introduce artifacts every 30 seconds.

**Returns.** Sum local spectral peak magnitudes from 48–1,100 Hz by nearest equal-tempered pitch class (A4 = 440 Hz). Sum over tenths, take square roots and centre each class across the window. Slide a 12-second reference over that sequence and compare flattened arrays by cosine similarity, retaining separated maxima. The query itself scores one. Results are relative to the start of the analysis window. No tempo warping or transposition matching. Key candidates use correlations of mean pitch-class energy with rotated Krumhansl–Kessler profiles. They are possible tonal centres, with no probabilistic interpretation.

| Upload | Whole-track rates per minute and correlation | Returns of a 12 s passage, absolute seconds in the above runs | Leading tonal fits |
|---|---|---|---|
| Hold Still | 240 (.43), 120 (.41), 60 (.34) | 40 → 95.5 (.83), 111.5 (.80), 161.4 (.78), 177.3 (.75) | D minor .80, F and C major about .65 |
| Tell Me No | 88.2 (.42), 176.5 (.38), 58.8 (.37) | 67 → 132.4 (.77), 97 (.59), 207.6 (.50) | C minor .74, C major .56 |
| Working as Intended | 130.4 (.57), 65.2 (.55), 260.9 (.47) | 60 → 222.5 (.77), 207.7 (.75), 30.5 (.73), 148.6 (.72) | E-flat major .86, A-flat major .73, F minor .62 |

The three estimated working pulses of 120, 88 and 130 remain useful across much of the music. The strongest peak can be a subdivision. In *Tell Me No*, 58.8 is also consistent with grouping three of the faster attacks. I would not infer triple meter from it. The 97-second match has different words. The Telosapien bridge matches the chorus more strongly than one real chorus does. These are good ways to find passages to compare and poor ways to label sections automatically.

## Five tests worth keeping

**1. Time a change against an expectation.** In *Hold Still* the English caption track starts the first four lines at 40.38, 44.38, 48.33 and 52.33. The next two sets begin at 95.90 and 161.66. The first two prompts at 64.21 and 127.80 lead assent by 5.39 and 5.44 seconds. Project their mean delay from 228.03 to get 233.45. Listening around that time reveals the beat without a spoken answer. The estimate predicts a listening window, not a missing audio sample.

**2. Test phrasing against the beat.** At 75–80 s in the same song, the series of detected attacks has a gap from about 76.07 to 76.95 in the middle of the correction. The surrounding opening exchange has attacks approximately every quarter-second. A gap in detected onsets need not be silence. I hear a suspended, exposed replacement word. In *Tell Me No*, 88 BPM grids over 67–82, 132.4–147.4 and 207.6–222.6 s find first strong phases at 67.57, 133.03 and 208.20. The first separation is close to 96 beats. The next is close to 110. Listen to how the little lead-in syllables bring the stressed negative past the start of the phrase. Caption starts, vowel emphases and backing attacks measure different events. The thin section at 193–207 s in *Working as Intended* gives a weak 117.6 candidate (.23), while 208–222 is back near 130 (.51). Insufficient evidence for a tempo change.

**3. Check a contour in the spectrum.** For a second check, take 220 ms Hann-windowed excerpts zero-padded to a 12,000-point transform and compare peaks above 250 Hz. In *Hold Still* at 40.5, 41.0 and 41.5 s a prominent rising D–E–F is consistent with about 293, 330 and 349 Hz. At 96, 96.5 and 97 s the peaks are about 295, 330 and 347. The later return has stronger competing tones. In *Tell Me No*, the exposed final hook has periodicity around 293 Hz at 208.6–209.0 moving toward 261 by 209.4, a descending whole step, also suggested in the first hook. These are traces in the mix. The script’s 80 ms waveform autocorrelation often locks onto bass or an octave, misses breathy speech and can happily track a notification tone. Do not report a vocal range from it.

**4. Look below the tune.** For each of four equal slots take a Hann-windowed spectrum of the first 80% of the slot, zero-pad to 48,000 points, compare local peaks around 30–300 Hz and their octaves, then repeat elsewhere. Padding interpolates a spectrum. It doesn't improve the underlying resolution.

- *Hold Still*, 2 s slots from 40, 95.5 and 161.4. Recurrent bass near 73, 98, 65 and 87 Hz suggests D–G–C–F. A D minor → G minor → C → F hearing is plausible. The observed B-flat and A colours support parts of it. The bass evidence is stronger than chord quality or inversion.
- *Tell Me No*, 2.727 s slots from 68 and 133.5. Around 65, 62, 58 and 52 Hz suggests C–B–B-flat–A-flat. The semitone descent gives way to a whole step. At 208.5 the strongest low-band peaks instead cluster around 262 and 294 Hz, then around 246 in the next slot. The low A-flat becomes clear again around 216.7. This supports the impression of a lighter final entrance. Several chords could support that bass.
- *Working as Intended*, 3.69 s slots around 61, 149.5 and 224. Repeated components near 87, 104, 78 and 58 Hz suggest F–A-flat–E-flat–B-flat, with the last two less secure under the kick. The softer bridge gives related peaks near 86, 104, 77 and 116 Hz. Test F minor → A-flat → E-flat → B-flat against a keyboard. A strong E-flat profile alone cannot settle the tonic or distinguish a relative-mode hearing.

**5. Match picture and sound independently.** For the two *AI Sycophant* uploads the nonautomatic and automatic captions agree closely near 14 s. Cross-correlate the 12 kHz waveforms in two-second windows, normalized by both norms. At 14–16, 22–24 and 24–26 the peaks exceed .99 within 6 ms. A single 13–30 s alignment gives only .27. Clock variation, encoding and playback are possible causes. Strong local agreement plus listening justifies comparing the cards and faces at those words. It cannot certify identity of entire masters.

For the references I reduced the 320×180 storyboard images on the nominal two-second grid to 16×9 RGB and ranked successive mean absolute differences. The largest transitions included 72 and 198 s in *Hold Still* and 178 and 208 s in *Tell Me No*. Fast graphics, brightness and changing scales also trigger this test. It missed the significance of the small feedback icons. For that question I used a foreground video frame callback near the end of the latter upload. Both the pink left mark and a new yellow right light are visible at 234.5 and 235 s, followed by a fade. Background tabs can stop supplying pictures while sound continues. Identify repeated motifs by looking at the frames. Never infer a literal cut, a click or a beat-accurate edit from a storyboard difference.

## What I would reuse

Start with the caption and listen across the suspected change. Use either the pulse or the recurrence calculation to challenge the first impression. Scan several lines by hand, try alternative pronunciations and then listen again for promoted syllables, breath and delayed endings. The caption error turning a title into a fruit in *GREYPILL* is a reminder to check proper names and consult supplied words. No automated syllable alignment, isolated stems, inferred ancient quantities or model identification. The synthetic tests cover known pulses, periodicity, silence, repeated patterns and a short final block. They do not validate the interpretations.
