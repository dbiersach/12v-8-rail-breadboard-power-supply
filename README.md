# 12 V 8-Rail Breadboard Power Supply

The Rev 5 supply turns one isolated, regulated 12 V DC input into seven fixed voltages and a common ground. The Rev B plug-in tester uses eleven switched resistor loads to check the outputs without risking a breadboard project.

**[Read the theory of operation](output/pdf/Theory-of-Operation.md) · [Download the illustrated PDF](output/pdf/Theory-of-Operation.pdf)**

![Rev 5 power supply, component side](rev5/renders/board-top.png)

## Start here

| Topic | Guide |
|---|---|
| Voltage ranges, individual current ceilings and shared power | [Pin table](output/pdf/Theory-of-Operation.md#p5) |
| Energy flow, feedback and protection | [Supply walkthrough](output/pdf/Theory-of-Operation.md#p9) |
| Noise, thermal limits and simulation evidence | [Failure modes](output/pdf/Theory-of-Operation.md#p23) |
| Rev 5 with the Rev B tester under Base, Analog and Digital loads | [LTspice waveforms and results](output/pdf/Theory-of-Operation.md#p30) |
| TI transient models, pin mapping and limitations | [TI model comparison](output/pdf/Theory-of-Operation.md#p65) |
| Tester wiring and resistor combinations | [Rev B tester](output/pdf/Theory-of-Operation.md#p40) |
| Supplier and instructor verification | [Checks, stop conditions and recording sheets](output/pdf/Theory-of-Operation.md#p45) |
| Using split and single supplies | [Three op-amp examples](output/pdf/Theory-of-Operation.md#p57) |
| Datasheets and tutorials | [Reading list](output/pdf/Theory-of-Operation.md#p63) |

## Electrical boundaries

These are engineering prototypes. The limits below are initial open-air screening ceilings. Continuous load capability, protection behavior and enclosure temperatures require physical qualification. Use a monitored isolated bench supply for commissioning. The intended adapter is isolated, regulated 12 V DC, 3 A, 5.5 × 2.1 mm center positive.

With J1 on the left and components facing up, J2 runs **bottom to top** in the following order.

| J2 pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Output V | −15 | −12 | −5 | GND | +3.3 | +5 | GND | +12 | +15 |
| Individual test ceiling (A) | 0.50 | 0.10 | 0.50 | — | 0.25 | 0.50 | — | 0.10 | 0.50 |

J3 provides four additional ground contacts. Keep measured output below 20 W and measured DC input below 30 W. Keep the sums of current magnitudes below 1 A on each shared pair (+5/+3.3, +15/+12 and −15/−12). Individual ceilings cannot all be used at once. Disconnect USB VBUS and other sources. SW1 leaves the input circuit live. Unplug and confirm discharge before changing connections.

## Board files

| Board | Design | Hardware references |
|---|---|---|
| Rev 5 | [KiCad project](rev5/kicad/) · [Schematic](rev5/12v-3a-to-8rail-rev5-schematic.pdf) · [Assembly map](rev5/renders/assembly-top.svg) | [Fabrication and assembly data](rev5/jlcpcb/) · [First-power record](rev5/first-power-up.md) |
| Rev B | [KiCad project](rev5_tester_revB/kicad/) · [Schematic](rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf) · [Probe map](rev5_tester_revB/renders/tester-B-probe-points.png) | [Fabrication and assembly data](rev5_tester_revB/jlcpcb/) · [Mechanical drawings](rev5_tester_revB/mechanical/) · [Load sets](rev5_tester_revB/verification/load-sets.csv) |

Open each project in KiCad 10 with the standard libraries and accompanying local tables. The PCB and assembly data alone do not define a ready-to-use order. The supplier must confirm capped and filled thermal vias, all through-hole work, headers, resistor clearances, feet, supports, fittings, guard, correct masks and complete electrical and mechanical testing. The adapter, leads and any enclosure work also need separate coverage. See [hardware requirements](output/pdf/Theory-of-Operation.md#p44).

![Rev B switched loads and measurement posts](rev5_tester_revB/renders/tester-B-probe-points.png)

The tester mates to an open, supported supply. Check P3 continuity before every run. Only subsets of one [permitted profile](output/pdf/Theory-of-Operation.md#p51) may be selected. Never close all eleven switches. The load bank gets hot.

## Simulation records

### Manufacturer model comparison

The [TI model study](rev5/simulation/ltspice/manufacturer/) uses five public transient libraries at U1, U3, U4, U7, U8, U9 and U10. The three linear regulators and U11 retain approximations. The [preparation script](rev5/simulation/ltspice/manufacturer/Prepare-TIModels.ps1) downloads libraries directly from TI and keeps them outside version control. [Appendix C of the guide](output/pdf/Theory-of-Operation.md#p65) explains the adaptations and compares the waveforms on [pages 65 to 70 of the PDF](output/pdf/Theory-of-Operation.pdf#page=65).

The three 1.2 ms load tests use precharged capacitors, 25 µs between commands and the same Rev B branch combinations. A [separate startup case](rev5/simulation/ltspice/manufacturer/startup.cir) covers the first 5 ms with the board discharged and the tester open. The short tests leave efficiency under a sustained load and full startup timing unverified.

### Behavioral baseline

The [paired LTspice model](rev5/simulation/ltspice/) connects the Rev 5 switching stages and linear regulators to all eleven Rev B branches. Open a profile deck with its local include files, then run the transient analysis. The [waveform guide](output/pdf/Theory-of-Operation.md#p30) explains the setup, predictions and solver warnings.

| Load profile | J1 input | J2 output | Resistor bank |
|---|---:|---:|---:|
| [Base](rev5/simulation/ltspice/base.cir) | 16.25 W | 13.71 W | 13.70 W |
| [Analog](rev5/simulation/ltspice/analog.cir) | 17.47 W | 15.03 W | 15.01 W |
| [Digital](rev5/simulation/ltspice/digital.cir) | 18.43 W | 15.62 W | 15.60 W |

These [modeled means](rev5/simulation/ltspice/profiles.csv) cover 49–50 ms at a nominal 12 V source and 27 °C. Behavioral IC models and estimated parasitics limit the accuracy of ripple, inrush and efficiency. The simulation cannot qualify hardware or set continuous ratings.

Use LTspice for the [Rev 3 switching decks](.archive/rev3/simulation/) and [Rev 4 cutoff decks](.archive/rev4/simulation/). Read the first comment of each deck for its model assumptions. For the return-path comparison use cases 05 and 13 and plot V(o5,gm) and V(o33,gm). [Exported waveform samples](output/pdf/figures/ltspice-window.csv) support the plot in the guide.

The [Rev 5 numerical studies](rev5/simulation/) and [Rev B load calculations](rev5_tester_revB/verification/) have separate assumptions. Their CSV results can be read directly. Neither KiCad nor LTspice requires a Python environment. The optional numerical scripts use standard Python, with NumPy and Numba for the switching study.

[Earlier hardware revisions](.archive/) are for comparison only. Keep their parts lists and manufacturing data separate from the active pair.
