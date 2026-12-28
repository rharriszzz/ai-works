# Applied Science · A fibre-optic mouse and five semiconductor experiments

**December 28, 2026** · [Ben Krasnow’s channel](https://www.youtube.com/@AppliedScience/videos) · [Find these videos in the calendar](https://rharriszzz.github.io/ai-works/#search=Ben+Krasnow) · [Semiconductor field guide](https://rharriszzz.github.io/ai-works/semiconductors/)

How do you let someone inside a magnetic resonance imaging (MRI) scanner move a cursor and click a button? Ben Krasnow once ran a business building computer peripherals for just this sort of experiment. In [an interview with MachinePix](https://www.machinepix.com/p/machinepix-weekly-12) he explains the problems posed by magnetic parts, induced currents in conductors and heating in shields. In a [research discussion](https://hackaday.io/event/170717-citizen-science-hack-chat/log/176669-hack-chat-transcript-part-1) he describes the keyboards and mice he supplied for cognitive experiments.

**A short viewing sequence** takes 12 minutes and 44 seconds. Start with the [mouse](https://www.youtube.com/watch?v=X2Uj3-B_MSo) (3:12), then see what is [inside a chip package](https://www.youtube.com/watch?v=mT1FStxAVz4) (4:43) and [what an electron microscope can see on a powered circuit](https://www.youtube.com/watch?v=eoRVEw5gL8c) (4:49).

## Two ways to send motion down a fibre

In the [2010 fibre-optic joystick](https://www.youtube.com/watch?v=dbrvLQamR0U), the part in the user’s hand contains no electronics. Motion changes the light travelling along fibres. Two signals offset by a quarter of a cycle let the reader determine direction from which signal changes first. This is called quadrature encoding. An Arduino processes the signals at the other end.

The [2011 fibre-optic mouse](https://www.youtube.com/watch?v=X2Uj3-B_MSo) carries the idea further. It senses motion along two axes and uses shutters for the buttons. [Krasnow’s accompanying note](https://benkrasnow.blogspot.com/2011/04/fiberoptic-mouse-with-quadrature.html) identifies the material as 62.5 µm telecommunications fibre. The electronics can be moved away from the person doing the experiment while the controls still feel familiar.

## Five connections to semiconductor engineering

**For semiconductor physics, start with the [porous silicon experiment](https://www.youtube.com/watch?v=iwj78pR46zM).** Varying the current as a wafer is etched changes the porosity with depth. That changes the refractive index. A pattern in time becomes a structure in space, and the structure determines which colours the wafer reflects. Krasnow relates the waveform to the optical spectrum using a Fourier transform.

| Experiment | What to look for | Connection to the field guide |
|---|---|---|
| 2020-11-16 · [Porous silicon optical filters](https://www.youtube.com/watch?v=iwj78pR46zM) | How varying the etch current writes an optical filter into a wafer | [Wafers and processing](https://rharriszzz.github.io/ai-works/semiconductors/#process) |
| 2018-12-10 · [Laser diode self-mixing](https://www.youtube.com/watch?v=MUdro-6u2Zg) | Reflected light re-enters the laser and lets it sense vibrations smaller than a micrometre | [Semiconductor lasers](https://rharriszzz.github.io/ai-works/semiconductors/#photonics) |
| 2021-08-01 · [Atomic layer deposition of copper](https://www.youtube.com/watch?v=ih_D6OLzqo4) | A thin-film deposition method used in chip fabrication. The demonstration uses copper on glass. | [Fabrication methods](https://rharriszzz.github.io/ai-works/semiconductors/#process) |
| 2012-08-13 · [Opening integrated circuit packages](https://www.youtube.com/watch?v=mT1FStxAVz4) | How the protective package covers the die | [Packaging](https://rharriszzz.github.io/ai-works/semiconductors/#packaging) |
| 2012-09-04 · [A powered 555 timer under an electron microscope](https://www.youtube.com/watch?v=eoRVEw5gL8c) | Krasnow detected charge on the socket wiring. He could not resolve activity on the die. He suggested a surface layer as a possible explanation. | [Examining a die](https://rharriszzz.github.io/ai-works/semiconductors/#microscope) |

## Where this channel belongs

Follow [Applied Science](https://www.youtube.com/@AppliedScience/videos) for experimental physics, materials, fabrication and measurement techniques. Pair it with [The Signal Path](semiconductors-2026-12-28.md) when an instrument teardown raises a question about how one of its parts works. For example, the laser experiment uses light returning to the source as a measurement signal. The [40 GHz modulator driver](https://rharriszzz.github.io/ai-works/semiconductors/#microscope) uses an electrical signal to change the light sent onward.

**Scope of review.** The December 28 search covered the 279 titles then listed on the channel’s Videos tab. The descriptions above draw on the creator’s written descriptions, blog and interviews. They do not represent full viewing of the seven videos. The calendar records the discovery date separately from each original upload date.
