# A field guide to semiconductors

**December 28, 2026** · [Search the guide](https://rharriszzz.github.io/ai-works/semiconductors/) · [Download the illustrated PDF](https://rharriszzz.github.io/ai-works/semiconductors/guide-2026-12-28.pdf) · [Read the manuscript](../semiconductors/README.md)

A 110 GHz oscilloscope is an unusually good introduction to semiconductors. Open one and you can see why a manufacturer would use several different technologies within a few centimetres.

## Follow one channel

In the high-bandwidth Keysight UXR the first sampler uses indium phosphide. Four silicon–germanium samplers share the next stage. Sixteen converter lanes turn the measurements into ten-bit numbers. A single lane has 62.5 picoseconds between samples, sixteen times as long as the first stage. The instrument must keep those paths precisely aligned.

[Start at the diagram in the guide](https://rharriszzz.github.io/ai-works/semiconductors/#oscilloscope), [look at the annotated module](https://www.youtube.com/watch?v=DXYje2B04xE&t=900s) and [check the manufacturer’s diagram and ratings on pages 8–12](https://www.keysight.com/content/dam/keysight/en/doc/ungate/technical-overviews/Infiniium-UXR-Series-Oscilloscopes.pdf#page=9). Then [change the clock jitter](https://rharriszzz.github.io/ai-works/semiconductors/#jitter) and see why a high-frequency measurement is so demanding.

## What the video evidence supports

| The Signal Path | What was checked | Where the material identification comes from |
|---|---|---|
| [133 · Keysight oscilloscope](https://www.youtube.com/watch?v=DXYje2B04xE) | Silent frames at three-minute intervals from 3:00 through 36:00. Compare the overview at 3:00, annotated front end at 15:00 and package at 27:00. | The channel description identifies several processes. Keysight specifies the individual stages. |
| [343 · Anritsu driver](https://www.youtube.com/watch?v=2GBXDwmsotI&t=2280s) | Silent frames sampled from 37:13 through 38:33. The 38:00 view shows a repeated pattern and wire bonds. | [The episode notes](https://thesignalpath.com/2705/) identify two GaAs amplifiers and give chapter times. The lithium niobate is in the optical modulator. |
| [212 · Waveguide mixer](https://thesignalpath.com/2836/) and [217 · Microwave filters](https://thesignalpath.com/2831/) | Creator descriptions only | The author describes GaAs Schottky diodes in the mixer and compares filter architectures. |

The review used selected images and written evidence. It did not include audio or full-length viewing. The two calendar video references retain their original upload dates. They describe existing commercial instruments. Availability of a particular used module can change.

## Scope and maintenance

This first edition surveys the major families through selected examples. The [material key](https://rharriszzz.github.io/ai-works/semiconductors/#materials) decodes unfamiliar formulas. The [Venus comparison](https://rharriszzz.github.io/ai-works/semiconductors/#venus) distinguishes circuit endurance from a direct test of chemical stability. The [procurement checklist](https://rharriszzz.github.io/ai-works/semiconductors/#evidence) separates a production claim from a part that can actually be ordered.

The guide draws on original papers, preprints, manufacturer documentation, public agency reports and teaching resources. The calculations are illustrative unless a source supplies a device measurement. The source links sit beside each topic. The [source survey](sources-2026-12-28.md) and [earlier diamond report](diamond-2026-12-28.md) give additional background.

The [guide directory](../semiconductors/) keeps the manuscript, reader and dated PDF together. The [calendar](https://rharriszzz.github.io/ai-works/#subject=semiconductors) records new evidence as it arrives. Future on-demand video checks include The Signal Path. A useful next example would be a documented comparison of two generations of the same instrument that shows which stages moved to a new process and which stayed put.
