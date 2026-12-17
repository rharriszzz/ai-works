# LateHolocene’s Hold Still · What the brush preserves

December 16, 2026 · [Read Keats’s ode](https://poets.org/poem/ode-grecian-urn) · [Watch the film](https://www.youtube.com/watch?v=y9RlD4GiNHY) · **[Read the full illustrated essay](https://rharriszzz.github.io/ai-works/hold-still/)**

If you have just read the poem, notice who gets to finish an action. A lover can almost kiss, a bird can almost fly out of the frame and a visitor can raise a phone. The brush gives each of them the permanence of art at the expense of the next moment. This is my reading of LateHolocene’s December 11 upload. [Nick Johnson’s November work](https://www.youtube.com/watch?v=LQlMVAPjGEU) shares the title. It concerns the editing of a patient’s dispositions. These are separate works.

## A map from the poem to the music

Times are approximate. Numbering follows the five ten-line stanzas of the [Academy of American Poets text](https://poets.org/poem/ode-grecian-urn). The screen credits the work as an adaptation. Pronouns and diction sometimes change.

| Start | Passage | What the rearrangement does |
|---|---|---|
| [0:14](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=14s) | I, lines 1–2 and selected questions from 8–10 | The opening adjective can mean motionless, or suggest the bride remains as she was. In the title the same word becomes an instruction. |
| [0:45](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=45s) | II, lines 11–12 in part | The voice drops toward speech to tell us about imagined music. |
| [0:50](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=50s) | III, lines 23–24, with a new refrain | The tireless musician comes before the lovers. The promise of youth acquires a condition. |
| [1:17](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=77s) | II, lines 17–20 | The song doubles back. The boundary between living movement and decoration sits between two mouths. |
| [1:47](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=107s) | III, lines 21–22, with refrain | The text promises trees that keep their leaves. The picture lets leaves fall until the brush catches them in midair. |
| [2:13](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=133s) | IV, selection from lines 35–40 | The procession and sacrifice drop out. An empty swing suggests a recent departure. The printed words at 2:34 use “can ever”. The joined sounds can easily be heard as “can never”. Read back to the negative subject in the previous line. |
| [2:35](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=155s) | III, lines 25–27 and refrain | The musical return sounds exuberant against a town whose people cannot return. The physical aftermath of passion in lines 28–30 is omitted. |
| [3:09](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=189s) | V, closing lines 49–50, then refrain | The explicit comparison between the urn and an aging generation in lines 46–48 disappears. A present-day visitor supplies that generation in person. |

## Two inscriptions to pause on

At [1:35](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=95s), ΚΑΛΗ appears beside the woman. At [3:29](https://www.youtube.com/watch?v=y9RlD4GiNHY&t=209s), pause after the vertical letters finish appearing beside the visitor. ΚΑΛΟΣ is the masculine counterpart. Both forms can mean beautiful. See the [discussion of praise inscriptions in Greece & Rome](https://www.cambridge.org/core/journals/greece-and-rome/article/beautiful-hephaistos-a-representation-of-a-kalosinscription/F242B241B1A62BD5C7D53FAF1C37A3D0). The final bilingual maker’s line recalls a vessel speaking in the first person, as on [Hermogenes’ cup](https://www.ngv.vic.gov.au/explore/collection/work/451/). These are historical parallels. I cannot identify a single particular vessel as the artist’s model.

## Listening check

The 3:40 upload yielded a 640 × 360 public rendition with sound. I listened through the soundtrack in consecutive windows, checked images across the duration and inspected the lovers, swing and visitor more closely. Automatic captions insert lines from the ode that are missing from the performance and place others too early. The map above follows the sound and the words drawn into the picture.

For the musical estimates I used a mono 12 kHz WAV and the existing [listening functions](../tools/listen.py). The following check can be run from the repository root with an authorized local copy. The 100 Hz attack envelope has strong subdivisions. The calculation searches for two attacks per proposed beat in a narrow range selected after listening. It cannot determine the meter on its own.

```python
import sys
sys.path.insert(0, 'tools')
import listen
import numpy as np
from scipy.signal import zoom_fft

_, attacks, chroma = listen.track_features(listen.read('hold.wav'))
for lo, hi in [(0, 16), (50, 74), (107, 130), (154, 179), (202, 218)]:
    v = attacks[lo*100:hi*100]
    power = abs(zoom_fft((v-v.mean()) * np.hanning(len(v)),
                         [2*118/60, 2*135/60], 1700, fs=100))
    print(lo, hi, round(118 + .01*power.argmax(), 1))
print(listen.repeats(chroma, 65, 7.5))
```

Those five estimates were 123.9, 125.9, 126.7, 127.5 and 127.8 BPM. The end repetitions roughly 7.5 seconds apart fit 16 beats near 128 BPM. The 7.5-second passage starting at 1:05 has a strong pitch-class match at 2:02 (cosine 0.802). The third return sounds related but has a weaker match. No inference about an identical vocal take, exact key, intended acceleration or ancient quantitative meter.

## Before the urn

The [three-part sequence](https://www.youtube.com/channel/UCAH_sLrNC3W8_zYIURSwlxQ/videos) takes 12:20 at the listed runtimes. I checked descriptions, caption tracks and preview frames for the first two films. Their soundtracks were outside this close reading.

- [Getting Old](https://www.youtube.com/watch?v=5djT6VegKIo) · December 10 UTC. Birthday numbers climb while the setting repeats. The creator names Claude, Suno and Higgsfield for this installment.
- [Tell It Again](https://www.youtube.com/watch?v=yOimin9a0oU) · December 10 UTC. Compare the yellow dress [at the ball](https://www.youtube.com/watch?v=yOimin9a0oU&t=78s) with [the second dance](https://www.youtube.com/watch?v=yOimin9a0oU&t=216s). The creator explicitly asks whether a keeper of memories might invent the past. The record player near the beginning anticipates Part III.
- [Hold Still](https://www.youtube.com/watch?v=y9RlD4GiNHY) · December 11 UTC. The description credits Keats. The film gives Claudia a maker’s signature. Neither specifies which tools made this installment or who decided how to edit the ode. I found no basis for assigning all Part I credits to Part III.

Only observations and links are published. No media, caption tracks or personal reactions are included.
