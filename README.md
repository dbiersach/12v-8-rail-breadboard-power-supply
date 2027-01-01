# OpAmp Breadboard Power Supply

[Rev 10](rev10/README.md) takes 19 V DC and provides five pairs of outputs for op-amp circuits. [Rev 5](rev5/README.md) takes 12 V DC and provides seven outputs plus ground. The Rev B load tester plugs into Rev 5 only.

**Keep the 19 V adapter away from Rev 5. Never connect the Rev B tester to Rev 10.**

| Board | Design and operation | Supplier requirements |
|---|---|---|
| Rev 10, 19 V | [Frozen design](rev10/engineering/protected/README.md) · [Design review](rev10/engineering/protected/review.md) | [Assembly and acceptance](rev10/engineering/protected/assembly.md) |
| Rev 5, 12 V and Rev B tester | [Theory of operation](rev5/manual/Theory-of-Operation.md) · [PDF](rev5/manual/Theory-of-Operation.pdf) | [Rev 5 and Rev B bench tests](rev5/output/pdf/Rev5-RevB-Bench-Test-Guide.pdf) |

## Rev 10 supply for a 19 V adapter

**Rev 10 is frozen for engineering reference. Fabrication, ordering and student use are on hold.** The [365 × 115 mm six-layer board](rev10/engineering/protected/rev10-protected.kicad_pcb) requires a guarded socket panel, six insulated supports and 16 underside heatsinks. The supplier must deliver and test the complete assembly. No continuous rating has been verified.

The design specifies a Mean Well GST90A19-P1M adapter (19 V DC, 4.74 A) with a 5.5 × 2.5 mm center-positive plug and a grounded US power cord. The adapter rating describes the source. The board has its own input and output limits.

![Frozen Rev 10 board with J1 at left, five paired output headers and J7 at right](rev10/engineering/protected/top.png)

### Rev 10 sockets and returns

The supplier wires the panel to J2 through J7 and encloses the headers behind the guard. Each pair of signed sockets has two independent current returns and a separate sense wire called a pilot. A continuous copper bar joins the returns at the sockets. The [25-wire schedule](rev10/engineering/protected/verification/harness.csv) identifies each connection and socket capacitor.

| Board header | Positive, pin 3 | Negative, pin 1 | Return, pin 2 | Second return | Pilot, pin 4 |
|---|---:|---:|---|---|---|
| J2 | +15 V | -15 V | J2.2 | J7.1 | J2.4 |
| J3 | +12 V | -12 V | J3.2 | J7.2 | J3.4 |
| J4 | +9 V | -9 V | J4.2 | J7.3 | J4.4 |
| J5 | +5 V | -5 V | J5.2 | J7.4 | J5.4 |
| J6 | +3.3 V | -3.3 V | J6.2 | J7.5 | J6.4 |

For example, a circuit designed for one 9 V battery takes +9 V and the return at the same socket pair. The voltage between the +9 V and -9 V sockets is 18 V.

The board tests one return wire at a time while the other nine carry current. This lets it detect a broken wire even when the remaining wires hold the socket bar near ground. Two rising edges from the scanner must arrive after the startup request before the outputs turn on. The [fault simulations](rev10/engineering/protected/README.md#what-happens-when-a-return-opens) cover single breaks, pilot loss and a stalled scanner.

### Rev 10 protection and qualification

SW2 selects 25, 50, 100 or 500 mA per rail. The **qualification target is 100 mA on all ten rails simultaneously at up to 22 °C ambient**. The 500 mA position is a protection setting. The supplier must verify a 27.5 to 29.5 mA rising trip point on every channel at the 25 mA setting and select the feedback resistors for +5 V and ±3.3 V.

The supplier must disconnect all sources and verify discharge before changing connections or moving SW2. Start without external demand. Never parallel outputs or feed a socket from another source. A thermal trip can clear automatically. A break at a winding can interrupt the [flyback path](rev10/engineering/protected/README.md#coils-and-motors).

### Rev 10 board temperatures

![Four rows of four heatsinks under the Rev 10 converter section](rev10/engineering/protected/bottom.png)

The [thermal calculation](rev10/engineering/protected/verification/ambient.csv) assumes 60 °C/W per installed heatsink including its insulating bond for the estimates below. At 25 °C ambient, even idle exceeds the 45 °C board goal. The supplier must check idle before applying loads and measure accessible surfaces separately against the 43 °C contact stop.

| Load on each rail | Estimated PCB peak at 22 °C ambient | Estimated PCB peak at 25 °C ambient |
|---|---:|---:|
| Idle | 43.3 °C | 46.3 °C |
| 100 mA | 42.9 °C | 45.9 °C |
| 250 mA | 44.0 °C | 47.0 °C |
| 500 mA | 48.0 °C | 51.0 °C |

## Rev 5 supply and Rev B load tester

The supplier uses a separate copy of the [bench test guide](rev5/output/pdf/Rev5-RevB-Bench-Test-Guide.pdf) for each pair and checks each board separately before connecting them. The [inrush assessment](rev5/manual/Theory-of-Operation.md#p76) covers startup current. The [cooling options](rev5/manual/Theory-of-Operation.md#p77) address heat from the input diode D1.

![Rev 5 power supply, component side](rev5/renders/board-top.png)

### Rev 5 guide to the circuit and tests

| Topic | Guide |
|---|---|
| Output voltages, current limits and total power | [Pin table](rev5/manual/Theory-of-Operation.md#p5) |
| Energy flow, feedback and protection | [Supply walkthrough](rev5/manual/Theory-of-Operation.md#p9) |
| Noise, heat and the limits of the simulations | [Failure modes](rev5/manual/Theory-of-Operation.md#p23) |
| Rev 5 with the Rev B tester under Base, Analog and Digital loads | [LTspice waveforms and results](rev5/manual/Theory-of-Operation.md#p30) |
| TI transient models, pin mapping and limitations | [TI model comparison](rev5/manual/Theory-of-Operation.md#p65) |
| Tester wiring and resistor combinations | [Rev B tester](rev5/manual/Theory-of-Operation.md#p40) |
| Supplier and instructor verification | [Checks, stop conditions and recording sheets](rev5/manual/Theory-of-Operation.md#p45) |
| Circuits with single and split supplies | [Three operational amplifier examples](rev5/manual/Theory-of-Operation.md#p57) |
| Datasheets and tutorials | [Reading list](rev5/manual/Theory-of-Operation.md#p63) |

### Rev 5 pin assignments and test limits

Rev 5 is a prototype. The limits below apply to initial tests in open air. The supplier must verify continuous loads, protection and temperatures with the final mounting hardware. For commissioning, the engineer uses an isolated bench supply with current limiting and monitoring. The intended adapter supplies isolated, regulated 12 V DC at 3 A through a 5.5 × 2.1 mm plug with a positive center contact.

With the components facing you and J1 on the left, pin 1 is at the bottom of J2. The table follows the socket from bottom to top.

| J2 pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Output V | −15 | −12 | −5 | GND | +3.3 | +5 | GND | +12 | +15 |
| Individual test limit (A) | 0.50 | 0.10 | 0.50 | N/A | 0.25 | 0.50 | N/A | 0.10 | 0.50 |

Rev 5 provides ground at J2.4 and J2.7 and has four more ground contacts at J3. During testing, the engineer must keep measured output below 20 W and DC input below 30 W. The individual limits add up to more power than the board allows. The sum of the current magnitudes must also stay below 1 A for each pair of outputs that shares a converter (+5 V and +3.3 V, +15 V and +12 V, −15 V and −12 V).

SW1 leaves the input circuit live. Before changing connections, the engineer must disconnect J1 and all other sources, including USB VBUS, and verify discharge as described in the [Rev 5 test procedure](rev5/manual/Theory-of-Operation.md#p45).

### Rev 5 board temperatures under the Digital load

In a 25 °C room with still air, the [Rev 5 thermal model](rev5/manual/Theory-of-Operation.md#p74) places the hottest area near input diode D1. Under the Digital load, the board averages about 43 °C and peaks near 62 °C. The silicon inside D1 can run hotter.

![Calculated Rev 5 temperatures in open air under the Digital load, with the hottest area near D1](rev5/manual/figures/thermal-digital.png)

### Rev 5 and Rev B assembly

The [hardware requirements](rev5/manual/Theory-of-Operation.md#p44) cover work beyond the board order. The supplier must fill and cap the thermal vias, solder the headers and all other parts, verify resistor clearances and install the feet, supports, fittings, guard and correct masks. The quote must include electrical and mechanical tests, the adapter and leads, plus machining, installation and testing for any required guard or support.

The [assembly drawing](rev5_tester_revB/Rev%20B%20assembly%20drawing.pdf) specifies how the supplier mounts the resistors and connectors. The [clip template](rev5_tester_revB/Rev%20B%20clip%20fit%20template.pdf) shows the spacing between posts, and the [meter guide](rev5_tester_revB/Rev%20B%20DMM%20clip%20guide.pdf) identifies the connections for each switch.

![Rev B switched loads and measurement posts](rev5_tester_revB/renders/tester-B-probe-points.png)

The supplier supports the tester and supply independently and tests Rev 5 in open air. With power disconnected, the engineer checks the P3 return to J3 on Rev 5 before each run. Every selected switch must belong to one [permitted profile](rev5/manual/Theory-of-Operation.md#p51). Never close all eleven switches. The resistors can get hot enough to burn skin.

## Board files

| Board | Design | Hardware references |
|---|---|---|
| [Rev 10](rev10/README.md) | [KiCad project](rev10/engineering/protected/rev10-protected.kicad_pro) · [Schematic](rev10/engineering/protected/rev10-protected.pdf) · [Layer plots](rev10/engineering/protected/layers.pdf) | [Assembly requirements](rev10/engineering/protected/assembly.md) · [Parts](rev10/engineering/protected/verification/parts.csv) · [Placements](rev10/engineering/protected/verification/placement.csv) |
| [Rev 5](rev5/README.md) | [KiCad project](rev5/kicad/) · [Schematic](rev5/12v-3a-to-8rail-rev5-schematic.pdf) · [Assembly map](rev5/renders/assembly-top.svg) | [Fabrication and assembly data](rev5/jlcpcb/) · [Initial test record](rev5/verification/supplier-test-record.md) |
| Rev B | [KiCad project](rev5_tester_revB/kicad/) · [Schematic](rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf) · [Probe map](rev5_tester_revB/renders/tester-B-probe-points.png) | [Fabrication and assembly data](rev5_tester_revB/jlcpcb/) · [Mechanical drawings](rev5_tester_revB/mechanical/) · [Load sets](rev5_tester_revB/verification/load-sets.csv) |

Open each project in KiCad 10 with the standard libraries and its local library tables.

## Simulation records

### Rev 10 voltage and current under load

The [Rev 10 design review](rev10/engineering/protected/review.md) covers 120 LTspice cases and 48 separate thermal calculations. These examples use the guarded panel. Each voltage is relative to the return at the corresponding socket.

| Rev 10 deck | Condition | Simulated result |
|---|---|---|
| [continuous100.cir](rev10/engineering/protected/verification/acceptance.csv) | Ten constant 100 mA loads | The +5 V socket averages 5.015 V before the line step. |
| [high_constant.cir](rev10/engineering/protected/verification/socket_panel.csv) | Ten constant 500 mA loads with extra trace and switch resistance | The +5 V socket reaches a minimum of 4.812 V. |
| [j5_stress.cir](rev10/engineering/protected/verification/acceptance.csv) | Same load and losses, 5.025 V regulator setting and 30 mΩ leads | The +5 V socket reaches 4.777 V, about 27 mV above the lower limit. |
| [wide_early.cir](rev10/engineering/protected/verification/acceptance.csv) | 25 mA setting, 750 µA local demand per socket and adverse component tolerances | The supply trips during startup. The supplier must screen all ten channels. |

The [study methods](rev10/engineering/protected/methods.md) link the circuit files, models, plots and result tables. The averaged models cannot establish switching ripple, noise or a continuous rating.

### Rev 5 manufacturer model comparison

The [TI model study](rev5/simulation/ltspice/manufacturer/) uses five public libraries for U1, U3, U4, U7, U8, U9 and U10. The models for the three linear regulators and U11 still use approximations. The [preparation script](rev5/simulation/ltspice/manufacturer/Prepare-TIModels.ps1) downloads the libraries from TI and keeps them outside version control. [Appendix C of the guide](rev5/manual/Theory-of-Operation.md#p65) explains the adaptations and compares the waveforms on [pages 65 to 70 of the PDF](rev5/manual/Theory-of-Operation.pdf#page=65).

Each 1.2 ms simulation starts with charged capacitors and adds loads at 25 µs intervals. A [separate startup case](rev5/simulation/ltspice/manufacturer/startup.cir) follows the first 5 ms with the board discharged and all tester switches open. These short runs cannot establish efficiency under sustained load or the time needed for all seven outputs to settle.

### Rev 5 and the Rev B tester for 50 ms

The [paired LTspice model](rev5/simulation/ltspice/) connects the switching converters and linear regulators to all eleven Rev B branches. To run a profile, open its circuit file in LTspice with the include files beside it and start the transient analysis. The [waveform guide](rev5/manual/Theory-of-Operation.md#p30) explains the circuit assumptions and solver warnings.

| Load profile | J1 input | J2 output | Resistor bank |
|---|---:|---:|---:|
| [Base](rev5/simulation/ltspice/base.cir) | 16.25 W | 13.71 W | 13.70 W |
| [Analog](rev5/simulation/ltspice/analog.cir) | 17.47 W | 15.03 W | 15.01 W |
| [Digital](rev5/simulation/ltspice/digital.cir) | 18.43 W | 15.62 W | 15.60 W |

The [modeled means](rev5/simulation/ltspice/profiles.csv) cover 49 to 50 ms with a nominal 12 V source at 27 °C. The model approximates the ICs and the resistance and inductance of the connections. These assumptions affect ripple, inrush and efficiency. Only measurements on the assembled boards can establish continuous ratings.

The [ripple plot](rev5/manual/Theory-of-Operation.md#p27) uses [samples from the Digital run](rev5/manual/figures/ltspice-window.csv) between 49.940 and 49.960 ms. Compare I(L1), V(p5) and V(tst4,tst3) over the same interval. The [return voltage plot](rev5/manual/Theory-of-Operation.md#p28) uses the tst10 column in [digital-staircase.csv](rev5/simulation/ltspice/digital-staircase.csv). TST3 stays at 0 V in the model.

You can read the CSV files from the [Rev 5 numerical studies](rev5/simulation/) and [Rev B load calculations](rev5_tester_revB/verification/) directly. To repeat the optional calculations, use Python with NumPy and Numba for the switching study. KiCad and LTspice run independently of Python.
