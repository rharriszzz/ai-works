# A field guide to semiconductors

**First edition · 28 December 2026** · [Web edition](https://rharriszzz.github.io/ai-works/semiconductors/) · [Printable PDF](https://rharriszzz.github.io/ai-works/semiconductors/guide-2026-12-28.pdf) · [Research calendar](https://rharriszzz.github.io/ai-works/#subject=semiconductors)

A diamond transistor, a diamond heat spreader and a diamond anvil can all appear in a paper about electronics. In only one of those examples does current have to flow through the diamond.

**Start by asking which part of the device does the work.** Then ask what the researchers actually built, under which conditions, and whether anyone else can get one.

<!-- wafer -->

### Four ways into the subject

- **Open an instrument.** Follow [a 110 GHz oscilloscope](https://rharriszzz.github.io/ai-works/semiconductors/#oscilloscope) from the connector to memory. Then look inside an optical modulator driver.
- **Read for the physics.** Start with the bandgap, follow electrons and holes through a switch, then see what happens on Venus.
- **Read as a designer.** Compare silicon, silicon carbide and gallium nitride at the same job. Try the power calculation and then look at the package.
- **Read for discoveries.** Try the diamond, oxide, atomic sheet and nanotube chapters. Each identifies a measurement that would make the next claim more convincing.

This guide covers the main material families, device designs, fabrication methods and applications, including technologies still in the laboratory. It is a selective survey. Thousands of alloy compositions, process variants and proprietary part numbers lie within these families.

**Scope of the evidence.** Device values refer to the stated experiments or manufacturer ratings. Product examples establish commercial availability or production at the cited date. They carry no promise of current stock. The named sources are clickable in the PDF.

## Find a technology by the job it does

A single phone can contain silicon logic, a compound semiconductor radio amplifier, oxide display transistors, organic light emitters and a silicon image sensor. Each solves a different problem.

| Job | Usual starting points | What to compare |
|---|---|---|
| Compute at high density | Silicon CMOS, FinFET, nanosheet | Energy per operation, yield |
| Mix analog and control | Bipolar, CMOS, BCD, SOI | Noise, isolation, output voltage |
| Switch power | Silicon MOSFET, IGBT, SiC, GaN | Loss at load, voltage margin |
| Work in extreme heat | SiC circuits, experimental diamond | Hours under realistic conditions |
| Amplify radio signals | SiGe, GaAs, GaN, InP | Noise, linearity, efficiency |
| Send light through fibre | InP, InGaAsP, silicon photonics, Ge | Energy per bit, coupling loss |
| Detect light or radiation | Si, InGaAs, InSb, HgCdTe, CdTe | Wavelength, dark current, cooling |
| Harvest sunlight | Crystalline Si, CdTe, CIGS, tandem cells | Energy over a module’s life |
| Address a display | Amorphous Si, LTPS, IGZO | Leakage, uniformity, refresh |
| Emit visible light | InGaN, AlGaInP, OLED, quantum dots | Light out, lifetime, colour |
| Store data | SRAM, DRAM, NAND, MRAM, PCM, RRAM | Latency, retention, endurance |
| Make flexible electronics | Organics, thin films, nanotubes | Performance during strain |
| Shrink logic further | Stacked CMOS, MoS₂, WSe₂ | Contacts, variation, circuits |
| Move heat or measure motion | Thermoelectrics, silicon MEMS | Heat rejected, drift, packaging |

**How to read a claim.** A simulation makes a prediction. A measured device demonstrates a physical effect. A circuit connects several devices. A process demonstration asks whether they can be made together. A product needs a specified variant and a way to obtain it. One material can occupy several of these stages at once.

In the [calendar](https://rharriszzz.github.io/ai-works/#subject=electronics), choose a stage or [look beyond silicon](https://rharriszzz.github.io/ai-works/#subject=semiconductors&beyond=1). The latter includes silicon carbide and hybrids that retain a silicon substrate.

## Decoding the alphabet on a data sheet

An unfamiliar string of letters usually tells you one of four things. **InP** is a material, **HBT** is a transistor design, **BiCMOS** is a process combining bipolar and complementary MOS devices, and **MMIC** means a monolithic microwave integrated circuit. One chip can carry several of these descriptions.

### A pocket periodic table

| Family | Examples | What the shorthand hides |
|---|---|---|
| Group IV | C, Si, Ge, SiGe, SiC | Single elements, alloys and compounds. Diamond and graphite are both carbon. |
| III–V arsenides and phosphides | GaAs, InP, AlGaAs, InGaAs, InGaAsP | Tailored layers for fast transistors, lasers and detectors |
| III–V nitrides | GaN, InN, AlN and alloys | Wide variation in optical gap and internal polarization |
| III–V antimonides | GaSb, InSb, AlSb | Infrared applications, often with alternating layers |
| II–VI compounds | CdTe, ZnSe, HgCdTe, ZnO | Strong optical absorption, emission or tunable infrared sensitivity |
| Other oxides | Ga₂O₃, IGZO, NiO | Power, transparent electronics, junction layers |
| Layered chalcogenides | MoS₂, WS₂, WSe₂ | The number of atomic layers can change the gap |
| Molecular and ionic materials | Organic crystals, conjugated polymers, halide perovskites | Structure, interfaces and processing history strongly influence transport |

III–V is the historical shorthand for compounds combining elements in modern groups 13 and 15. The name refers to columns of the periodic table. It gives no voltage rating.

### What “an InP chip” can mean

Indium phosphide can provide the underlying crystal. An [In₀.₅₃Ga₀.₄₇As layer][lattice] has nearly the same lattice spacing. About 53% of its group III sites hold indium and the rest gallium. A layer with a different gap can therefore fit the substrate while supplying the conducting channel or absorbing light.

Researchers can even engineer an effective gap by repeating thin layers. [InAs/GaSb superlattices][antimonide] exploit an unusual arrangement of band edges to detect infrared light. In [resonant tunnelling diodes][rdtl] two barriers around a well admit electrons particularly well at selected energies. Increasing bias past alignment can **reduce** current.

## What does a bandgap buy you?

The **bandgap** is the energy between the top of the valence band and the bottom of the conduction band. A photon with enough energy can lift an electron across it, leaving a mobile vacancy called a hole. In a solar cell you want to collect that pair. In a transistor that is supposed to be off, unwanted pairs contribute leakage.

<!-- gap -->

| Semiconductor | Approximate gap at 300 K | One implication |
|---|---:|---|
| Germanium · Ge | 0.66 eV | Can absorb telecom light |
| Silicon · Si | 1.12 eV | Visible imaging and logic |
| Indium phosphide · InP | 1.34 eV | Platform for optical alloys |
| Gallium arsenide · GaAs | 1.42 eV | Direct gap, efficient emission |
| 4H silicon carbide · SiC | 3.26 eV | Power devices and hot circuits |
| Gallium nitride · GaN | 3.4 eV | Direct gap, blue LED family |
| Beta gallium oxide · β-Ga₂O₃ | about 4.8 eV | High electric-field potential |
| Diamond · C | 5.47 eV | Very few intrinsic carriers |
| Aluminium nitride · AlN | about 6.1 eV | Deep ultraviolet materials |

### An optical rule you can use

Divide 1,240 by the gap in electron volts to estimate the wavelength in nanometres of a photon with that energy. At 1,550 nm a photon has about **0.80 eV**. It can excite a pair in bulk Ge but falls below the ordinary silicon absorption edge. This explains why a silicon photonics platform may add a germanium detector.

In a **direct-gap** crystal, the electron can make the transition without a large change in crystal momentum. In an **indirect-gap** crystal such as silicon, a lattice vibration usually has to help. Absorption near the edge may be weak. Alloy composition, crystal form, temperature and thickness also matter. This estimate is neither a measured detector cutoff nor a voltage rating.

**Sources** · [Material properties][wide1] · [InP data][gasip] · [Gap table][wbgn] · [Indirect transitions][optical] · [Ge detectors][sip]

## From impurities to a switch

Silicon and diamond both have four valence electrons per atom. Substitute an atom with one more and it may **donate** a mobile electron. Substitute one with one fewer and it may **accept** an electron, leaving a hole. The crystal remains nearly neutral away from junctions. Fixed charged impurities balance the mobile carriers.

### Why the same recipe can fail in another crystal

The lattice determines how tightly an impurity binds its carrier. A phosphorus donor releases electrons readily in ordinary silicon. In diamond many stay bound at room temperature. In compounds the site an impurity occupies matters too. Boron and phosphorus illustrate the principle in group IV crystals.

Conductivity depends on **carrier density × mobility × charge magnitude** for each carrier species. Mobility measures drift speed per unit electric field. Scattering by defects or charged impurities can make a heavily doped sample a poor channel.

| Building block | Mechanism | Where it earns its place |
|---|---|---|
| p–n diode | Diffusion leaves a depleted region and internal field. Forward bias lowers the barrier. | Rectifiers, light sources, solar cells |
| Schottky diode | A metal–semiconductor barrier controls majority carriers. | Fast rectification, RF detection |
| PIN diode | A wide, lightly doped region between p and n sides changes the active volume. | Photodetection, RF switches |
| Bipolar transistor · BJT | Carriers injected across a thin base control a larger collector current. | Precision analog, amplification |
| Junction FET · JFET | A reverse-biased junction narrows a conducting channel. | High-impedance inputs, hot electronics |
| Insulated-gate FET · MOSFET | The gate field changes the carrier population under an insulator. | Logic, memory access, power |

A **heterojunction** joins different semiconductors. Their band edges can confine electrons to a very thin sheet, or confine light-producing carriers inside a laser. Much of modern electronics depends on choosing two materials that work well together.

**Sources** · [Semiconductor devices][cbasic1] · [RF diodes][gunn2] · [Analog noise][fg] · [Heterojunctions][hemt1] · [Diamond donors][diamond-bhp]

## Why silicon still wins at logic

A digital circuit needs a switch that turns off, drives its neighbours and behaves predictably across an enormous number of copies. Silicon combines controlled doping, a useful insulating oxide, high-quality wafers and a mature manufacturing system. Modern gates also use metal electrodes and high-permittivity dielectrics.

In **complementary MOS**, or CMOS, an n-channel device pulls an output down and a p-channel partner pulls it up. In an ideal settled inverter one path is off. Real chips leak and draw energy each time a node charges. For a given switching activity, dynamic power scales approximately as capacitance × voltage² × frequency. A 10% reduction in voltage cuts that component by 19% if the other terms stay fixed.

<!-- gates -->

### Moving the gate closer

- **Planar MOSFET.** The gate controls the channel from above. Mature processes remain valuable for controllers, sensors and analog circuits.
- **FinFET.** A fin rises from the wafer, allowing the gate to control three sides.
- **Gate-all-around.** Stacked nanosheets let the gate surround the channel. TSMC reports that its N2 nanosheet process entered volume manufacturing in the fourth quarter of 2025. Its node name does not specify a single physical dimension.
- **Complementary FET, or CFET.** Researchers stack the n and p devices vertically. This introduces alignment, heat and wiring problems even if each transistor works alone.

### Three other ways to use silicon

**Silicon on insulator (SOI)** puts a buried insulator under a silicon film. Fully depleted SOI permits control of the threshold from below. RF SOI helps isolate radio switches. **Silicon–germanium** alloys tune strain and carrier transport. **BCD** combines bipolar, CMOS and high-voltage DMOS transistors so that a chip can sense, decide and drive a load.

**Sources** · [TSMC production][silicon] · [imec logic][transistors] · [CFET][transistors1] · [FD-SOI][soi] · [Ge channels][german] · [ST BCD][fab]

## A power switch has two bills to pay

A switch wastes energy while conducting and during the transitions between on and off. A silicon part with very low resistance can win at one switching frequency and lose at another.

**A worked example.** Both hypothetical switches carry 10 A RMS over the full cycle. A has 20 mΩ resistance and spends 40 µJ on each complete switching cycle. B has 40 mΩ and spends 10 µJ. These numbers illustrate the arithmetic and do not describe any specific product.

<!-- loss -->

| Frequency | A · conduction + switching | B · conduction + switching |
|---|---:|---:|
| 20 kHz | 2 + 0.8 = **2.8 W** | 4 + 0.2 = 4.2 W |
| 66.7 kHz | ≈ 4.67 W | ≈ 4.67 W |
| 100 kHz | 2 + 4 = 6 W | 4 + 1 = **5 W** |

The crossover comes from dividing the 2 W conduction advantage by the 30 µJ switching penalty. The result is roughly **67,000 cycles per second**. The [web calculator](https://rharriszzz.github.io/ai-works/semiconductors/#losses) lets you vary the current and frequency while keeping the assumed resistance and energy per cycle fixed.

### What the example leaves out

On-resistance rises with temperature in many power MOSFETs. Switching energy depends on voltage, current, driver, layout and circuit topology. Include reverse recovery, output capacitance, drive power and cooling. Check which losses the published switching energy already includes. A faster device may permit smaller magnetics but make interference harder to control.

For an **IGBT**, an insulated gate controls a bipolar conduction path. Injected carriers can lower high-voltage conduction losses but take time to clear at turn-off. Model its on-state voltage drop directly. At very high power, a **thyristor** can latch on until current falls below its holding level. Phase-controlled versions still serve in grid converters.

**Sources** · [TI loss comparison][power2] · [Infineon comparison][powers] · [IGBT tail current][fet1] · [Grid thyristors][scr]

## Silicon, SiC or GaN?

In a high-voltage device the region that blocks the electric field often adds resistance when the switch conducts. A material that tolerates a stronger field can make that region thinner and more heavily doped. The contacts, channel and package still contribute their own losses.

| Family | A good reason to choose it | A real example |
|---|---|---|
| Silicon MOSFET | Cost, mature drive circuitry and low resistance at modest voltage. Superjunctions use alternating columns of charge to block higher voltage. | [600 V CoolMOS P7][sil] |
| Silicon IGBT | Established modules for industrial drives and high power at moderate switching rates. | [Turn-off behaviour][fet1] |
| Vertical 4H-SiC MOSFET | High blocking voltage and a short path through the wafer. Useful for traction and fast chargers. | [ST 1,200 V MOSFET][sic] |
| Lateral GaN transistor | Small switching charge and fast edges. Useful in compact converters, including low-voltage ones. | [TI 650 V integrated device][gon] and [EPC 100 V switch][epc-100] |

### The substrate is part of the story

A common GaN **high-electron-mobility transistor**, or HEMT, confines electrons near an AlGaN/GaN interface. Polarization helps create a conducting sheet without conventional doping of that channel. Designers can use a p-GaN gate to make the device normally off.

GaN grown on silicon can use large silicon wafers. GaN on SiC is attractive when heat extraction matters, especially in radio amplifiers. In both cases the channel remains in the nitride structure. A commercial vertical SiC switch makes a different use of SiC as the active crystal.

### Read the ordering information twice

[onsemi’s November release][sic-traction] offered a 750 V SiC **bare die** for traction. Its announcement placed higher-voltage members of that family on a later roadmap. The ST example above is a packaged 1,200 V product from another family. A voltage rating alone cannot tell you whether you can put the part on a board.

**Sources** · [GaN channel design][hemt1] · [SiC fabrication and devices][cryst] · [Power comparisons][power2]

## Diamond can carry the current

The most persuasive answer to a question about feasibility is a working device. In 2001 Koizumi and colleagues joined boron-doped p-type diamond to phosphorus-doped n-type diamond. Under forward bias their [all-diamond junction][diamondled] emitted ultraviolet light at 235 nm.

### Why the n side is difficult

Boron creates an acceptor level about 0.37 eV above the valence band. An isolated phosphorus donor is about 0.57 eV below the conduction band. At 27 °C the thermal energy scale is about 0.026 eV. Heating can free more carriers even as scattering increases. The energy ratio alone cannot tell you what fraction will conduct.

A [phosphorus-doped transistor][diamondfet] showed gate control even at room temperature. At a gate bias of 10 V the authors estimated width-normalized on-resistance near 5 GΩ·mm at room temperature and 160 kΩ·mm at 300 °C. That striking improvement still leaves a large resistance. Other diamond transistors conduct through a layer associated with a hydrogen-terminated surface.

### A finding to watch

[Bi and colleagues, December 8][diamond-bhp], combined boron, hydrogen and phosphorus. In Table 1 sample D250114 has roughly 10¹⁹ electrons/cm³, resistivity 0.249 Ω·cm and mobility just 2.45 cm²/(V·s). There are plenty of carriers, but they move relatively slowly. The group’s test diode paired n-diamond with p-GaN. Independent reproduction and a low-resistance transistor would be especially informative.

A separate [December 9 company report][diamond-15a] gave 15 A of drain current for a diamond MOSFET. That measurement does not establish its switching losses, voltage rating at that current or lifetime.

### Must growth take place under high pressure?

No. The December researchers grew layers on a diamond seed at roughly 100 Torr and 930 °C by microwave plasma chemical vapour deposition. A [2024 liquid-metal experiment][seedless] grew crystals and polycrystalline films without diamond seeds at one atmosphere and 1,025 °C. Neither result establishes economical production of large, flawless wafers.

**Read further** · [NIMS introduction][diamond-nims] · [Diamond as a heat spreader][diamond-spreader] · [Doping and devices][wide1]

## Which electronics would you send to Venus?

**For a long-lived surface instrument, I would start with silicon carbide.** That judgment rests on the complexity of circuits tested under realistic conditions. I found no direct experiment showing that a diamond crystal is inherently less stable there.

| Evidence | What operated | What the experiment establishes |
|---|---|---|
| [NASA Glenn · 60 days][venus60] | Two SiC chips with 175 junction FETs each | Circuit operation without cooling or protective chip enclosures in a simulation near 460 °C and 9.3 MPa, with reactive gases |
| [NASA HOTTech · 30-day run][hottech] | A diamond diode measured once per hour | It continued to conduct much more readily in one direction than the other throughout the exposure |
| [Same HOTTech campaign][hottech] | A 16-bit SiC random-access memory prototype | The team could store and retrieve bits under simulated surface conditions. The chip outlasted the test. |
| [Separate amplifier study][amp] | A diamond transistor preamplifier at 300 °C for eight days | A useful circuit for research on nuclear instrumentation. The test did not recreate Venus. |

### Why the dates and durations matter

Sixty divided by thirty does **not** show a twofold lifetime advantage. These were different devices and different test runs. The hour-by-hour diode scans measured rectification. An integrated circuit also needs many thresholds, contacts, interconnections and insulating layers to keep working together.

A Venus instrument must start up, sense something, preserve information and pass it on. A temperature rating in dry air leaves out the dense CO₂ and reactive trace gases. NASA’s [package study][packagevenus] found degraded insulation in a prototype support material. A semiconductor can survive while leakage elsewhere makes its signal unreadable.

**The next comparison I would trust** would use the same electrical task, load, atmosphere and duration. It would report the package construction, number of samples, drift and failure modes. A test stopped on schedule gives a lower bound on survival.

## Materials with ultrawide bandgaps

A large energy gap can suppress leakage and permit high fields. It can also make it exceedingly difficult to introduce mobile carriers of both signs. These four examples show why picking the largest number in a table is a poor design method.

### Beta gallium oxide · β-Ga₂O₃

Large crystals can be pulled from a melt. The promise is high-voltage switching on affordable substrates. The problems are poor heat conduction and the lack of a practical, reproducible p-type layer in the same crystal. Researchers have joined **p-type nickel oxide** to n-type gallium oxide to obtain a junction. This shifts attention to the interface.

A [vertical oxide transistor preprint][vertical-oxide] demonstrates normally off behaviour. A separate [sensor study][oxide-aging] tracked gallium oxide devices at 600 °C for 800 to 1,800 hours. Looking at aged platinum contacts revealed grain growth and voids. Reliability depends on what touches the crystal.

### Aluminium nitride and aluminium-rich AlGaN

Changing the aluminium fraction changes the gap, polarization and ease of doping. AlGaN is valuable for deep-ultraviolet emitters and barriers in radio transistors. Supplying holes becomes difficult at high aluminium content. AlN is also used as an insulating ceramic and piezoelectric film. A sale of an AlN substrate says little about the maturity of AlN power transistors.

### Two more materials worth distinguishing

**Cubic boron nitride** has a very wide gap. Epitaxy experiments on diamond probe one route to useful films. Its layered relative, hexagonal BN, often serves as an insulator around atomically thin channels.

**Cubic boron arsenide** attracts interest for exceptional heat transport. Growing high-quality crystals in useful sizes is a key challenge. Heat spreading is already an interesting research question without making a transistor in the material.

**Sources** · [Gallium oxide review][tco2] · [Oxide junction experiment][uw1] · [Deep UV][uv1] · [Cubic BN][bn2] · [Boron arsenide][boron1]

## A quiet input or a powerful transmitter?

Suppose an amplifier has an input voltage noise density of 2 nV/√Hz and a current noise density of 1 pA/√Hz. Through a 100 Ω source that current adds only 0.1 nV/√Hz. Through 100 kΩ it adds **100 nV/√Hz**. Merely changing the sensor can change your choice of input transistor.

Bipolar inputs often excel at low voltage noise. Junction FET or CMOS inputs can help with very small currents and high source impedance. Real comparisons include the sensor’s own thermal noise, frequency range, input capacitance, bias current and drift.

### What the radio designer buys

| Technology | Why use it? | What to check |
|---|---|---|
| RF CMOS or SOI | Integrate the radio with processing or isolate switches | Power handling and insertion loss |
| SiGe BiCMOS | Combine fast heterojunction bipolar transistors (HBTs) with CMOS | Noise and gain at the operating frequency |
| GaAs pHEMT or HBT | Low-noise receivers or efficient handset amplifiers | Linearity at the required output |
| GaN on SiC | High power density and heat removal for transmitters | Efficiency with a realistic modulated signal |
| InP and InGaAs | Very high carrier speeds in tailored layers for millimetre waves | Bandwidth, packaging and cost |

The **HBT** changes the material across the emitter–base junction to improve carrier injection. A **pHEMT** uses a thin, strained channel in a high-electron-mobility transistor. The letters describe different physical mechanisms.

### Two experiments, two kinds of evidence

A [GaN-on-sapphire preprint][gan-sapphire] reports 3.75 W per millimetre of gate width at 94 GHz with 31.8% power-added efficiency. That is a transistor measurement. A [Karlsruhe link][inp-radio] combined optical signal generation with an electronic receiver to transmit **256 Gbit/s gross over 56 m**. That is a system measurement. Neither gives the net throughput of a mobile network.

**Sources** · [Analog Devices noise guide][fg] · [SiGe foundry][rf] · [GaAs and GaN in one amplifier][gaas] · [RF diodes][gunn2]

## Inside a 110 GHz oscilloscope

[The Signal Path episode 133][tsps] looks inside a Keysight Infiniium UXR. Follow **one channel of the 110 GHz model**. The stages below come from [Keysight’s technical overview, pp. 8–12][uxr]. Other UXR versions use different front ends. See the [annotated paths at 15:00][uxr15] and the [exposed package at 27:00][uxr27].

<!-- signal -->

| Stage | What the instrument uses | Why the technology changes |
|---|---|---|
| Input and preamplifier | Indium phosphide (InP) integrated circuits | Preserve a continuous signal from DC to 110 GHz before dividing the work |
| First sampler | One InP sampler at 256 billion samples per second (GSa/s) | Define precise instants just 3.91 ps apart |
| Second samplers | Four silicon–germanium (SiGe) samplers at 64 GSa/s each | Pass staggered sequences to parallel paths |
| Quantization | Sixteen 10-bit converter lanes across four ADC chips. Keysight lists 65 nm CMOS and a 130 nm BiCMOS buffer. | Lower rate per lane makes accurate conversion manageable |
| Storage and correction | Parallel memory, programmable logic and a dedicated CMOS processor | Reassemble the samples, correct the response and perform measurements |

### The trick is dividing up time

Label four consecutive samples A, B, C, D. A given secondary path receives every fourth sample, 15.625 ps apart. Another four-way split gives **16 GSa/s per converter lane**. No single lane has to convert 256 billion values a second.

One channel produces a nominal 256 × 10 = 2,560 Gbit/s of sample codes. Four channels give **10.24 Tbit/s** before overhead. This describes internal acquisition during a capture. It says nothing about how fast the instrument can save a file.

The difficult part happens before that division. The input and first sampler must still preserve the fastest signal. An error in the timing of one branch repeats periodically and can put a false tone in a measured spectrum.

**Read and watch** · [Interleaving errors][sampler] · [Keysight UXR][uxr] · [Compare a Tektronix teardown at 8:03][tekvideo]

## How much time is a picosecond worth?

The slope of a sine wave is steepest as it crosses zero. A small uncertainty in sampling time turns into a large uncertainty in measured voltage there. This is one reason the clock and the first sampler deserve so much care.

For a sine wave with frequency *f* and small, uncorrelated RMS timing uncertainty *t*, the [jitter limit][jitt] on signal-to-noise ratio in decibels is approximately **−20 log₁₀(2π f t)**. Use hertz and seconds.

<!-- jitter -->

| Input frequency | 100 fs RMS timing uncertainty | 20 fs RMS timing uncertainty |
|---|---:|---:|
| 1 GHz | 64 dB | 78 dB |
| 10 GHz | 44 dB | 58 dB |
| 100 GHz | 24 dB | 38 dB |

These are illustrative calculations. They exclude amplifier noise, quantization, nonlinearity and systematic timing errors. They are **not measured specifications for the UXR**.

### Reading an instrument specification

- **Analog bandwidth** measures the response to a continuous signal. At a conventional −3 dB point, a sine wave’s voltage amplitude is about 71% of the reference value.
- **Sample rate** says how often values are captured. For a 256 GSa/s real sampler, half the rate is 128 GHz. Filtering and the analog response determine what information gets through.
- **Resolution** tells you the number of codes. Ten bits give 1,024 possible codes. Effective resolution depends on noise and distortion at the frequency and amplitude you care about.
- **Jitter** is random timing variation. **Skew** between lanes is a relative timing offset. Calibration can reduce a stable offset.

### A revealing thought experiment

Reduce the input from 100 GHz to 10 GHz at unchanged amplitude and jitter. The voltage error due to jitter becomes ten times smaller, gaining 20 dB. An instrument can have the same ADC and deliver much better precision on the slower signal.

**Sources** · [Analog Devices AN-501][jitt] · [Time interleaving][sampler] · [Instrument specifications][uxr]

## The mystery chip under the microscope

[The Signal Path episode 343][tsp343] describes a 40 GHz driver for a lithium niobate modulator. The phrase “lithium niobate driver” tells you what the circuit drives. To learn what the transistors are made of, open the module.

### Follow the electrical signal into the optical fibre

1. The [module teardown at 33:08][open343] exposes the amplifier assembly. [Shahriar’s notes][tspe] identify **two GaAs distributed amplifiers**.
2. Pause the [microscope view at 38:00][die343]. Look for short wire bonds on either side of the die, two rows of repeated structures and a winding line. The geometry is visible. A photograph alone cannot establish the chemical composition.
3. In a distributed amplifier the input travels along a transmission line. Successive transistors add to a wave on the output line. With the delays matched, their contributions arrive together. This arrangement incorporates device capacitance into the lines and preserves gain over a broad band.
4. The output drives electrodes on an optical modulator. In **lithium niobate (LiNbO₃)** an electric field changes refractive index. In a Mach–Zehnder modulator the two light paths recombine, turning a phase change into an intensity change.

[At 43:25][sheet343] the episode turns to identifying the parts. For a separate, documented example see Analog Devices’ [HMC1144][uhspeed], a GaAs pHEMT distributed amplifier sold as a bare die for 35–70 GHz. This is a comparison part.

### Same material, different device

[Episode 212][tspsch] describes a 75–110 GHz waveguide mixer. A pair of **GaAs Schottky diodes** combines the incoming wave with a local oscillator. A nonlinear current produces a difference frequency that is easier to measure. Here the useful property is a fast nonlinear junction. There is no need for transistor gain in that mixing element.

**Sources** · [Amplifier design][ampwide] · [Electro-optic modulation][tspln] · [Episode 343 notes and chapters][tspe]

## A microwave bench vocabulary

A microwave instrument needs something to generate a tone, select a frequency, change it and measure what remains. These jobs explain several unfamiliar names in equipment manuals.

### Why go to the trouble of using InP?

The current in a bipolar transistor has to cross a very thin base and pass through a collector. Transit time matters at microwave frequencies. So do the time needed to charge parasitic capacitances and the voltage a collector can withstand. Shrinking one dimension can improve one limit and worsen another.

An [NTT account of InP heterojunction bipolar circuits][inphbt] explains the value of combining speed and breakdown voltage. A broadband driver needs voltage swing as well as speed. A dense digital memory has a different requirement. That difference helps explain why an instrument designer might pay for a small InP front end and use silicon elsewhere.

### Three unfamiliar diodes

| Name | Why it works | What it can do |
|---|---|---|
| [Gunn device][gunn] | In suitable n-type GaAs or InP, higher fields can transfer electrons into less mobile states. Drift velocity can fall as the field rises. | Supply microwave oscillation in a resonant circuit without a p–n junction |
| [Step-recovery diode][step] | Stored charge keeps current flowing briefly after polarity reverses. When the charge is exhausted the current stops abruptly. | Generate a sharp transition and a comb of harmonics |
| [Varactor][tsprf] | Reverse bias changes a junction’s depletion width and hence its capacitance. | Tune a resonator or produce harmonics using a nonlinear capacitance |

### One name that belongs in a different column

**YIG** means yttrium iron garnet. A magnetic field tunes its resonance. A [spectrum analyser preselector][yig] can track the desired frequency and reject unwanted signals before they reach the mixer. A switched filter bank makes a different compromise between tuning speed and selectivity. The garnet provides the magnetic resonance. The diodes or transistors elsewhere in the instrument provide electronic switching and gain.

**Further viewing** · [The Signal Path episode 217][tsprf] compares microwave filter designs.

## Making light and sending it down a fibre

A photon from an LED usually begins with an electron falling into an empty state. In a semiconductor laser an existing photon can stimulate the emission of another with the same frequency and phase. An optical cavity supplies feedback. Current must replace the lost carriers fast enough to sustain lasing.

### Colour comes from the active layers

- **Red and amber.** Aluminium gallium indium phosphide (AlGaInP) is an established material system. Red also presents an interesting challenge for nitride emitters.
- **Blue and green.** InGaN quantum wells confine electrons and holes in thin layers. Achieving useful p-type GaN with magnesium was a crucial step towards efficient blue LEDs. A phosphor can convert some blue light to longer wavelengths to make white.
- **Deep ultraviolet.** Aluminium-rich AlGaN raises the transition energy. Hole injection, defects and getting the light out of the chip become difficult.

A [red InGaN experiment][red-indium] measured peak external quantum efficiency rising from 13.2% to 21.5% as emitter dimensions fell from 30 to 2.5 µm. The 615 nm devices extracted light particularly well. External quantum efficiency counts photons leaving per electron supplied. Electrical-to-optical energy efficiency also depends on drive voltage and photon energy.

### One optical link can use four material systems

1. A short link can use a GaAs-based **vertical-cavity surface-emitting laser** (VCSEL). Longer fibre links often use InP-based lasers with active alloys such as InGaAsP. A distributed-feedback grating selects a narrow range of wavelengths.
2. Silicon waveguides route telecom light. A modulator changes the transmitted signal under electrical control.
3. A germanium photodiode converts the incoming light to current. A silicon amplifier reads it.

**Integration question.** When a company says “silicon photonics”, find where the laser sits. It can arrive as a separate component, a bonded layer or an external light supply.

**Sources** · [Red LEDs][alga] · [Blue LED history][led] · [UV devices][uv1] · [InP lasers][lasers1] · [VCSELs][vcsel] · [Photonic interposer][sip] · [InP foundry plans][inp-foundry]

## Seeing a photon and measuring its energy

A camera usually counts accumulated charge. A spectrometer may need the energy of each individual interaction. A depth sensor needs the arrival time. These are different reasons to choose a detector.

| Task | Typical active material | Decisive consideration |
|---|---|---|
| Visible camera | Silicon CMOS or charge-coupled device (CCD) | Noise, speed, pixel size |
| Near and short-wave infrared | Ge or InGaAs | Sensitivity beyond the Si absorption edge |
| Thermal infrared | InSb or mercury cadmium telluride (HgCdTe) | Spectral band and cooling |
| Ultraviolet | SiC or AlGaN | Suppressing visible response and false counts |
| X-ray counting | CdTe or cadmium zinc telluride (CZT) | Absorption, charge sharing and pile-up |
| Precision gamma spectroscopy | High-purity germanium | Energy resolution and cooling |

### Three ways to read the signal

**Image.** A CCD shifts packets of charge towards a readout. A CMOS sensor can address pixels through electronic circuits on the array. Rolling shutters expose different rows at different times. A global shutter helps freeze a moving object.

**Time.** An avalanche photodiode uses impact ionization to multiply carriers. A single-photon avalanche diode can turn one trigger into a timed pulse. A 1 ns round trip in air corresponds to about 15 cm of range. ST’s [VL53LB ranging announcement][vl53lb] describes selected-customer samples. Check the illumination and target reflectivity behind the range claim.

**Energy.** In a conventional scintillator detector an X-ray first yields light. Direct-conversion CdTe can produce charge in the absorber itself. Measuring pulse height allows a photon-counting CT scanner to sort events into energy ranges.

**Laboratory benchmark.** A [SiC detector report][sic-ultraviolet] gives a minimum of 44 dark counts per second at room temperature and a peak detection efficiency of 20.6% at 310 nm. Look for both values at the same bias and active area before comparing detectors.

**Sources** · [Shutters][simg] · [SWIR][inga] · [Infrared materials][ir] · [CT detectors][xray1] · [Ge spectrometry][geo1]

## Getting more electricity from sunlight

A solar cell faces a bargain. A small gap captures more of the solar spectrum, but limits the voltage. A large gap can support more voltage, but lets low-energy photons through. In a single absorber, much of a high-energy photon’s excess energy becomes heat as the carriers relax.

### What changes from one panel to another?

| Architecture | What does the work? | Trade-off |
|---|---|---|
| Crystalline silicon | A silicon wafer absorbs the light. Passivated surfaces reduce loss of carriers. | A mature supply chain, with continuing work on contacts |
| CdTe thin film | A few micrometres of cadmium telluride absorb strongly. | Manufacturing scale, material supply and recycling |
| CIGS thin film | Copper indium gallium diselenide allows composition tuning on a substrate. | Uniformity and process control over large areas |
| III–V multijunction | Several different bandgaps use different slices of the spectrum. | Substantial cost can be justified in space |
| Halide perovskite on silicon | A tunable upper absorber delivers extra voltage while transmitting redder light. | Stability, encapsulation, lead management and yield |

**PERC, TOPCon and heterojunction** modules can all use crystalline silicon. PERC passivates the back surface. TOPCon uses an ultrathin tunnel oxide and a doped silicon contact layer. Silicon heterojunction cells put thin amorphous silicon layers against the crystalline wafer.

### When tandem cells leave the laboratory

Two series-connected cells share a current. The weaker one can limit the whole stack when the spectrum changes. Separate terminals give more freedom at the cost of wiring and conversion complexity.

[Oxford PV reports commercial shipments][newpv1] of tandem modules. That establishes a milestone for one design. It takes time to learn how much energy a field installation will deliver in twenty years. A [recent imaging study][solar-screen] links impurities to early degradation, pointing to a possible manufacturing screen.

**Sources** · [Cell families][solar] · [Silicon contacts][aram2] · [Space PV][solar1] · [Perovskite research challenges][perov2]

## Three jobs for semiconductors in a display

Look closely at a display specification. It can describe the **backplane** that addresses a pixel, the **emitter** that makes light or a **converter** that changes the colour. A single panel can legitimately carry three different material labels.

### A switch spread over a square metre

A thin-film transistor (TFT) can be deposited on a large sheet of glass. Very low leakage lets charge remain on a pixel between updates. High mobility helps a small transistor drive more current or switch faster.

| Backplane | Why choose it? | Limitation to investigate |
|---|---|---|
| Hydrogenated amorphous silicon | Economical, uniform large areas | Low carrier mobility |
| Low-temperature polycrystalline silicon (LTPS) | Faster switching and high drive current | Grain-to-grain variation |
| Indium gallium zinc oxide (IGZO) | Low leakage and useful electron mobility | Drift under bias, light and heat |
| Hybrid LTPS and oxide | Use different transistors to drive and retain the pixel state | Extra process steps |

A [measurement study][oxide-traps] shows why contact resistance can obscure trapping in an oxide film. Transparent conducting oxides such as heavily doped indium tin oxide can also act as electrodes. The material’s role depends on its conductivity and location.

### Where the light comes from

A liquid crystal modulates an existing light source. In an **OLED**, injected electrons and holes recombine in organic layers. In a **microLED**, microscopic inorganic diodes supply the light. Transferring many tiny emitters while keeping defective pixels rare is a manufacturing challenge.

A semiconductor **quantum dot** confines electrons and holes in three dimensions. Smaller dots of a given composition generally emit bluer light. A dot excited by a blue LED is a colour converter. Directly injecting current into a dot layer makes a different device.

Organic molecules and polymers can be transistor channels too. A [research device][organic-platinum] uses platinum particles near an organic channel to retain multiple electrical states.

**Sources** · [Amorphous silicon][display] · [IGZO][display2] · [Oxide films][zinc] · [OLED][oled] · [Quantum dots][qdot] · [Organic circuits][org]

## How thin can a switch become?

An ordinary transistor can lose gate control when the source and drain get close together. A very thin channel helps. The attraction of a layered semiconductor is that nature can supply a thin sheet with a well-defined surface. What happens at its edges and contacts can still dominate its performance.

### Graphene, MoS₂ and WSe₂

Ordinary monolayer graphene has no useful bandgap for switching off digital logic. Molybdenum disulfide (MoS₂) and tungsten diselenide (WSe₂) are layered compounds with a gap. Researchers explore electron and hole devices in this family. Metal contacts can impede injection, and a gate insulator must cover a chemically quiet surface without damaging it.

A [short-channel paper][mos2-length] reports monolayer MoS₂ transistors with less than 5 nm between source and drain. A gate can be very short while the current still travels much farther. Check the micrograph, the authors’ definition of length and how many devices they measured.

In a [complementary inverter][cfet-tio2], single-crystal titanium dioxide serves as the **gate insulator** beside thin semiconductor sheets. Static power below a picowatt is encouraging. To estimate energy per operation one would also need the load, speed and switching energy.

### Rolling a sheet into a tube

The wrapping direction of a carbon nanotube helps determine whether it is metallic or semiconducting. A film with metallic paths can leak when off. Sorting, alignment and contact consistency matter.

A [stretchable nanotube study][cnt-stretch] reports a 26.3 MHz ring oscillator and logic operation down to 110 mV. The paper also gives much higher transistor cutoff frequencies. An oscillator has to charge other gates through real wiring. Ask which measurement was made under strain, at what voltage and for how many cycles.

**Sources** · [Monolayer MoS₂][graphene] · [Integrating 2D channels][transistors2] · [Stacked logic][transistors1]

## Where a bit lives

A computer uses several kinds of memory because the fastest bit can occupy a lot of area, and the densest bit can be slow to rewrite. The first question to ask is what physical quantity must survive after the write pulse.

| Technology | Physical state | What sets the trade-off? |
|---|---|---|
| SRAM | Feedback between transistor circuits | Very fast cache, many transistors per bit, needs power |
| DRAM | Charge on a tiny capacitor | Dense working memory, needs refresh |
| NOR flash | Charge shifts a transistor threshold | Random reads for code, costly area per bit |
| 3D NAND flash | Charge in cells along vertical strings | Dense storage, erase blocks and wear |
| MRAM | Relative orientation of magnetic layers in a tunnel junction | Fast nonvolatile reads, write current and retention |
| Phase-change memory (PCM) | Different degrees of crystalline order in a heated material | Programming energy and resistance drift |
| Resistive RAM (RRAM) | Adjustable conduction path in a thin film, often an oxide | Forming, variation and cycling |
| Ferroelectric memory | Persistent electric polarization in a capacitor or transistor gate | Sensing margin, fatigue and retention |

**Commercial examples.** [Everspin’s serial MRAM][memproduct], [Infineon’s embedded RRAM][res1] and [ST’s automotive PCM][ifx] illustrate three routes to retaining data. A product in one niche leaves open whether the technology can compete with commodity DRAM or NAND.

### Can the memory also compute?

In a crossbar, voltage on a row drives current through cells with different conductances. Each column sums currents, approximating a weighted sum. [IBM’s 64-core prototype][neurom] used PCM for neural inference. Conversion between digital and analog signals costs energy too.

An [aluminium scandium nitride diode array][alscn-array] showed eight conductance levels in a 200 nm cell. Eight distinguishable states could encode three bits. Demonstrating that capacity in a complete memory requires readings across many cells after cycling, aging and temperature changes.

**Sources** · [Memory basics][draml] · [3D NAND][array2] · [MRAM][memory] · [Memory roadmap][cmos1]

## Motion, heat and a single spin

Some of the most useful things made in a semiconductor factory work by moving a mass, pumping heat or storing a quantum state. The wafer may supply a mechanical structure, an electrical channel or both.

### Motion in silicon

A silicon **microelectromechanical system** (MEMS) accelerometer contains a suspended mass. Acceleration displaces the mass, changing the capacitance to fixed electrodes. An electronic circuit measures the difference. The [ADXL150 documentation][sense2] illustrates the principle. Packaging stress and temperature drift can matter as much as the circuit’s noise.

### Heat from charge

Put p-type and n-type thermoelectric legs electrically in series and thermally in parallel. Current transfers heat from one face to the other by the **Peltier effect**. The reverse use of a temperature difference to generate voltage is the Seebeck effect. [Bismuth telluride alloys][thermo2] are common near room temperature.

A cooler moving 3 W from a detector while consuming 5 W of electricity must reject **8 W** at the hot face in steady state. Cooling a detector can increase the total thermal load on an instrument.

### When a semiconductor is a quantum host

[Intel’s Tunnel Falls][qubit] is a research chip in which gates confine electrons in silicon quantum dots. Their spins provide quantum states. A [different experiment][single-spin-squeeze] manipulated a single antimony nucleus in silicon. The measured 6.6 dB reduction in spin noise along one axis came with increased uncertainty along another.

In a superconducting [transmon][sq2], a Josephson junction supplies the essential nonlinearity. Silicon can support the circuit while the quantum behaviour comes from superconductivity. [Topological insulators][topol] offer another instructive distinction. The interior can be insulating even when special states conduct at the surface. Demonstrating surface transport is only one step towards a usable device.

## How to make a billion copies

### First make a crystal

In the **Czochralski** process a seed rotates and rises from molten silicon. The ingot is sliced into wafers and polished. Float-zone growth moves a small molten region through a rod and avoids a crucible. Silicon carbide is often grown by sublimation and vapour transport. Diamond can grow from a plasma. A good growth method for one crystal may be completely unsuitable for another.

**Epitaxy** grows an ordered layer on a crystal. Metalorganic chemical vapour deposition delivers reactive precursors in a gas. Molecular beam epitaxy directs atomic or molecular beams at the surface in vacuum. Both allow deliberate changes of composition with depth. Strain from a lattice mismatch can be useful in a thin layer and generate defects in a thick one.

### Then repeat a set of operations

1. Deposit material or grow an oxide. Atomic layer deposition can coat deep features by repeating self-limiting chemical reactions.
2. Coat with light-sensitive resist. Project a pattern using deep ultraviolet or extreme ultraviolet light. Develop the resist and transfer the pattern by etching or other selective processing.
3. Introduce dopants by implantation, diffusion or during growth. Annealing can repair damage and activate dopants.
4. Form contacts and interconnects. Fill holes between levels with conductors and polish the surface flat for the next layer.
5. Measure dimensions, alignment and defects throughout. Electrically test the wafer, separate the dies, package them and test again.

### What a larger wafer proves

A 300 mm wafer has **2.25 times** the area of a 200 mm one. [Infineon reports functional SiC devices on 300 mm wafers][sic-wafer]. To predict costs, also ask how many complete dies fit around the edge, how uniform the epitaxy is, how many pass electrical tests and how long the factory takes per wafer.

**Sources** · [Silicon crystals][cryst1] · [SiC growth][cryst] · [Compound epitaxy][fabchem] · [ASML fabrication sequence][fabrication]

## Where chips meet and where the heat goes

Cutting a large chip into pieces lets each piece use a suitable process. A dense logic die can share a package with memory, analog circuitry and optical interfaces. The seams cost energy and area. Every bond introduces another potential point of failure.

| Method | What is joined? | What becomes difficult? |
|---|---|---|
| Wire bonding | Fine wires from die pads to the package | Inductance, high-frequency return paths |
| Flip chip | An array of bumps across the face of a die | Stress, routing, inspection |
| 2.5D integration | Dies side by side on a fine-wiring interposer or bridge | Large substrates, bandwidth and cost |
| 3D stacking | Dies above one another with vertical connections | Heat, alignment and testing buried dies |
| Hybrid bonding | Very fine direct metal and dielectric connections | Cleanliness and flatness |

**High-bandwidth memory (HBM)** stacks DRAM dies and connects them through many vertical conductors. A wide interface links the stack to the processor. HBM describes how memory is assembled and accessed. Its bits are still DRAM bits.

### Why smaller dies can help

Suppose fatal defects occur independently at random with density 0.2 per cm². The simple Poisson model gives a defect-free probability of exp(−density × area). A 4 cm² die yields about 45%. A 1 cm² die yields 82%. Cutting first, testing and sorting lets you assemble four **known-good** small dies from different locations. You still pay for four dies, the extra links, assembly and its yield losses.

### The thermal budget

At steady state, a package dissipating 20 W through a total thermal resistance of 3 K/W runs about 60 °C above its surroundings. A thin, poorly bonded interface can dominate the result. A [diamond heat-spreader simulation][diamond-spreader] illustrates why the thermal boundary matters. A separate [GaN experiment][gan-copper] transferred active devices onto a silicon wafer and measured radio-frequency performance.

**Sources** · [CoWoS packaging][pack2] · [Chiplet integration][chiplet1] · [Yield and cost][yield]

## When can you buy one?

A spectacular transistor in a paper can be ten years from a useful instrument. A less spectacular device may already be available inside a system. Check the form in which the technology can actually be obtained.

| Public evidence | What you can conclude | Next thing to request |
|---|---|---|
| Simulation | A model predicts an effect under stated assumptions. | Fabrication and an independent measurement |
| Measured device | A sample did something under test. | Distribution across a wafer and after stress |
| Working circuit | Devices operated together. | Load, clock, voltage, temperature and duration |
| Process demonstration | A fabrication route exists. | Yield, reproducibility and access to the process |
| Selected samples | Some customers can evaluate a part. | Eligibility, package and qualification status |
| Production announcement | A supplier reports manufacture. | Exact order code, stock and delivery |
| Data sheet and evaluation kit | There is a defined part and a way to test it. | Latest revision, test conditions and errata |

### Try it on two GaN parts

**[EPC2370][epc-low].** The launch describes a low-voltage switch. The [dated data sheet][epcds] gives 18 V as the drain-to-source maximum and 0.28 mΩ as typical on-resistance. A typical resistance, an absolute maximum and the recommended conditions for a converter serve different purposes. Keep the revision you used.

**[EPC2375][epc-100].** A production announcement for this 100 V device identifies an EPC90189 evaluation board. The board lets you investigate the influence of layout, gate drive and cooling. The observed result belongs to that whole circuit.

### A short checklist for the next discovery

Record **which layer**, **which device**, **what job**, **measured against what**, **under which conditions**, **how many samples** and **how to get it**. Keep the earlier evidence when a status changes. This makes it possible to follow a technology from the first observation to an instrument someone can use.

[Browse electronics by availability](https://rharriszzz.github.io/ai-works/#subject=electronics&stage=product) · [Follow semiconductors beyond silicon](https://rharriszzz.github.io/ai-works/#subject=semiconductors&beyond=1)

[alga]: https://look.ams-osram.com/m/1ba8a9f36d947e9e/original/-TOPLED-E1608-LEDs-for-automotive-interior-design.pdf#page=5
[alscn-array]: https://arxiv.org/abs/2611.21381v1
[amp]: https://www.sciencedirect.com/science/article/abs/pii/S0925963525012300
[ampwide]: https://www.analog.com/en/resources/analog-dialogue/articles/rf-power-amplifiers-go-wide-and-high.html
[antimonide]: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/318ab4e3-f1dc-4848-a5eb-01c07607f18e/content#page=2
[aram2]: https://www.energy.gov/cmei/systems/crystalline-silicon-photovoltaics-research
[array2]: https://www.micron.com/products/storage/nand-flash/176-layer-nand
[bn2]: https://www.nature.com/articles/nmat870
[boron1]: https://meetings-archive.aps.org/mar/2024/m13/6/
[cbasic1]: https://www.physicsbook.gatech.edu/Semiconductor_Devices
[cfet-tio2]: https://www.nature.com/articles/s41586-026-11272-2
[chiplet1]: https://www.imec-int.com/en/articles/chiplets-piecing-together-next-generation-chips-part-i
[cmos1]: https://www.imec-int.com/en/articles/view-memory-and-storage-technology-roadmaps
[cnt-stretch]: https://arxiv.org/abs/2612.40218v1
[cryst]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11721906/
[cryst1]: https://www.siltronic.com/en/products
[diamond-15a]: https://prtimes.com/main/html/rd/p/000000023.000118415.html
[diamond-bhp]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13848695/
[diamond-nims]: https://nimsnow.nims.go.jp/en/contents/2025no2_c03/
[diamond-spreader]: https://arxiv.org/abs/2608.20506v1
[diamondfet]: https://doi.org/10.1002/advs.202306013
[diamondled]: https://pubmed.ncbi.nlm.nih.gov/11397942/
[die343]: https://www.youtube.com/watch?v=2GBXDwmsotI&t=2280s
[display]: https://global.samsungdisplay.com/29193?category=67&page=1&type=list
[display2]: https://global.sharp/brand/eshowroom/item/b19.html
[draml]: https://www.micron.com/content/dam/micron/educatorhub/intro-to-memory/MicronIntroduction-to-Memory-Presentation.pdf#page=16
[epc-100]: https://epc-co.com/epc/about-epc/events-and-news/news/artmid/1627/articleid/3393/epc-announces-mass-production-of-epc2375-100-v-gan-fet-for-ai-data-center-industrial-and-motor-drive-power-systems
[epc-low]: https://epc-co.com/epc/about-epc/events-and-news/news/artmid/1627/articleid/3353/x
[epcds]: https://epc-co.com/epc/documents/datasheets/EPC2370_datasheet.pdf?v=1
[fab]: https://www.st.com/resource/en/brochure/st12686_brautocs1118_do_web.pdf#page=18
[fabchem]: https://chtm.unm.edu/facilities/crystal-growth-facility.html
[fabrication]: https://www.asml.com/en/technology/all-about-microchips/how-microchips-are-made
[fet1]: https://toshiba.semicon-storage.com/us/semiconductor/knowledge/faq/mosfet_igbt/igbt-010.html
[fg]: https://www.analog.com/en/resources/technical-articles/2022/07/16/09/23/choosing-a-lownoise-amplifier.html
[gaas]: https://www.qorvo.com/products/p/RFPP3870
[gan-copper]: https://www.cea.fr/cea-tech/leti/english/Documents/Press/IEDM_2026_NR_GaN_Hybrid_Bonding_FINAL_14-12-26.pdf
[gan-sapphire]: https://arxiv.org/abs/2610.36492v1
[gasip]: https://www.ioffe.ru/SVA/NSM/Semicond/InP/bandstr.html
[geo1]: https://www.nist.gov/laboratories/tools-instruments/calibrations-gamma-ray-spectrometry-system
[german]: https://www.imec-int.com/en/work-at-imec/job-opportunities/nanoic-topic-admittance-modeling-scoping-defects-advanced-germanium
[gon]: https://www.ti.com/product/LMG3522R030
[graphene]: https://www.nature.com/articles/nnano.2010.279
[gunn2]: https://www.microchip.com/en-us/products/rf-and-microwave/silicon-gaas-diodes
[hemt1]: https://www.infineon.com/product-information/gan-hemt-structure-architecture-physics-operation
[hottech]: https://science.nasa.gov/science-research/science-enabling-technology/hottech-attempts-to-tackle-venus/
[ifx]: https://newsroom.st.com/media-center/press-item.html/p4477.html
[inga]: https://hub.hamamatsu.com/us/en/ask-an-engineer/imaging/nir-and-swir-questions-and-answers.html
[inp-foundry]: https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-acquires-laser-capabilities-from-almae-and-unveils-st-lumiere-2026-c3430.html
[inp-radio]: https://www.iaf.fraunhofer.de/en/media-library/press-releases/thz-modules-for-6g-mobile-communications.html
[ir]: https://www.teledyneimaging.com/en/company/about-teledyne-imaging/about-teledyne-judson/
[jitt]: https://www.analog.com/media/en/technical-documentation/application-notes/AN-501.pdf#page=2
[lasers1]: https://www.coherent.com/datacenter-and-communications/optoelectronic-devices/inp-optoelectronics/10-ghz-fp-and-dfb-laser-diode-chips.html
[lattice]: https://weewave.mer.utexas.edu/MED_files/Former_Students/thesis_dssrtns/Reddy_VK_diss/chap_2.pdf#page=34
[led]: https://www.nobelprize.org/uploads/2018/06/advanced-physicsprize2014.pdf#page=5
[memory]: https://www.imec-int.com/en/articles/mram-technologies-space-applications-unified-cache-memory
[memproduct]: https://www.everspin.com/products/series/em004lxq
[mos2-length]: https://www.nature.com/articles/s41467-026-77186-9
[neurom]: https://research.ibm.com/publications/a-64-core-mixed-signal-in-memory-compute-chip-based-on-phase-change-memory-for-deep-neural-network-inference
[newpv1]: https://www.oxfordpv.com/press-releases/oxford-pv-recognised-in-2026-global-cleantech-100-for-breakthrough-solar-innovation
[oled]: https://www.energy.gov/cmei/ssl/oled-basics
[open343]: https://www.youtube.com/watch?v=2GBXDwmsotI&t=1988s
[optical]: https://cfyang.stanford.edu/notes/ug/ss/ssp.pdf#page=87
[org]: https://www.nature.com/articles/s41928-021-00642-5
[organic-platinum]: https://arxiv.org/abs/2608.20245v1
[oxide-aging]: https://arxiv.org/abs/2609.15881v1
[oxide-traps]: https://arxiv.org/abs/2610.16438v1
[pack2]: https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm
[packagevenus]: https://ntrs.nasa.gov/citations/20180006762
[perov2]: https://www.energy.gov/cmei/systems/perovskite-solar-cells
[power2]: https://www.ti.com/lit/an/slyt801/slyt801.pdf
[powers]: https://www.infineon.com/assets/row/public/documents/24/54/infineon-article-wide-bandgap-how-wide-bandgap-technologies-stack-up-article-en.pdf#page=3
[qdot]: https://www.nobelprize.org/uploads/2023/12/popular-chemistryprize2023-3.pdf#page=1
[qubit]: https://www.intel.com/content/www/us/en/newsroom/news/quantum-computing-chip-to-advance-research.html
[rdtl]: https://ieeexplore.ieee.org/abstract/document/8279410
[red-indium]: https://doi.org/10.1038/s41566-026-02058-z
[res1]: https://documentation.infineon.com/psocedge/docs/bwb1750411526047
[rf]: https://gf.com/technologies/rf/sige/
[sampler]: https://www.analog.com/en/resources/analog-dialogue/articles/interleaving-adcs.html
[scr]: https://www.hitachienergy.com/us/en/products-and-solutions/semiconductors/thyristors/phase-controlled-thyristors-pct
[seedless]: https://www.nature.com/articles/s41586-024-07339-7
[sense2]: https://www.analog.com/media/en/technical-documentation/obsolete-data-sheets/adxl150_250.pdf#page=7
[sheet343]: https://www.youtube.com/watch?v=2GBXDwmsotI&t=2605s
[sic]: https://www.st.com/content/st_com/en/products/power-transistors/sic-mosfets/sct025w120g3ag.html
[sic-traction]: https://www.onsemi.com/company/newsroom/news-and-insights/onsemi-s-elitesic-m4-pushes-power-density-higher-as-energy-demands-grow
[sic-ultraviolet]: https://ieee-iedm.org/wp-content/uploads/2026/11/2026_IEDM_Program_v3.pdf#page=35
[sic-wafer]: https://www.infineon.com/press-release/2026/infpr202611-028
[sil]: https://www.infineon.com/products/power/mosfet/n-channel/500v-950v/coolmos-p7/600v-coolmos-p7
[silicon]: https://investor.tsmc.com/static/annualReports/2025/english/index.html
[simg]: https://www.onsemi.com/download/application-notes/pdf/and9195-d.pdf#page=2
[single-spin-squeeze]: https://arxiv.org/abs/2612.35974v1
[sip]: https://www.imec-int.com/en/imec-magazine/imec-magazine-october-2018/silicon-photonic-interposers-for-400gb-s-and-beyond-optical-interconnects
[soi]: https://gf.com/technologies/cmos/fdx-fd-soi/
[solar]: https://www.energy.gov/cmei/systems/solar-photovoltaic-cell-basics
[solar-screen]: https://arxiv.org/abs/2609.35510v1
[solar1]: https://www.energy.gov/cmei/systems/space-photovoltaics-basics
[sq2]: https://research.ibm.com/publications/the-merged-element-transmon
[tco2]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11997563/
[tekvideo]: https://www.youtube.com/watch?v=HV140Y8VU1s&t=483s
[thermo2]: https://thermal.ferrotec.com/technology/thermoelectric-reference-guide/thermalref02/
[topol]: https://www.nist.gov/programs-projects/topological-insulators
[transistors]: https://www.imec-int.com/en/expertise/cmos-advanced/compute/cmos-scaling
[transistors1]: https://www.imec-int.com/en/articles/advancing-cfet-based-device-roadmap-novel-integration-modules-and-standard-cell
[transistors2]: https://www.imec-int.com/en/articles/introducing-2d-material-based-devices-logic-scaling-roadmap
[tsp343]: https://www.youtube.com/watch?v=2GBXDwmsotI
[tspe]: https://thesignalpath.com/2705/
[tspln]: https://www.exail.com/resources/knowledge-center/what-is-a-lithium-niobate-electro-optical-modulator
[tsps]: https://www.youtube.com/watch?v=DXYje2B04xE
[tspsch]: https://thesignalpath.com/2836/
[uhspeed]: https://www.analog.com/en/products/hmc1144-die.html
[uv1]: https://www.nature.com/articles/s41566-019-0359-9
[uw1]: https://www.nature.com/articles/s41467-023-40194-0
[uxr]: https://www.keysight.com/content/dam/keysight/en/doc/ungate/technical-overviews/Infiniium-UXR-Series-Oscilloscopes.pdf#page=9
[uxr15]: https://www.youtube.com/watch?v=DXYje2B04xE&t=900s
[uxr27]: https://www.youtube.com/watch?v=DXYje2B04xE&t=1620s
[vcsel]: https://www.coherent.com/news/press-releases/coherent-introduces-100g-pam4-vcsel-and-photodiode-arrays
[venus60]: https://ntrs.nasa.gov/citations/20205004603
[vertical-oxide]: https://arxiv.org/abs/2608.12797v1
[vl53lb]: https://newsroom.st.com/media-center/press-item.html/stmicroelectronics-introduces-vl53lb-its-smallest-time-of-flight-ranging-sensor-p4806.html
[wbgn]: https://www.mdpi.com/2076-3417/15/2/645
[wide1]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13514444/
[xray1]: https://www.siemens-healthineers.com/en-us/computed-tomography/ct-technologies-and-innovations/photon-counting-ct-facts?stc=ushc209332
[yield]: https://staging.imec-int.com/en/articles/when-does-it-make-sense-move-monolithic-asic-chiplet-based-design
[zinc]: https://iopscience.iop.org/article/10.1149/2162-8777/ada3a2/meta
[gunn]: https://web.ece.ucsb.edu/Faculty/Kroemer/pubs/4_64GunnEffect.pdf#page=1
[inphbt]: https://www.ntt-review.jp/archive/ntttechnical.php?contents=ntr202604ri1.html
[step]: https://www.macom.com/products/product-detail/MA144769-287T
[tsprf]: https://thesignalpath.com/2831/
[yig]: https://www.keysight.com/zz/en/use-cases/optimize-spectrum-analyzer-preselection.html
