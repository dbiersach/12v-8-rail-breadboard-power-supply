# OpAmp Breadboard Power Supply

[Rev 10](rev10/README.md) takes 19 V DC and provides five pairs of outputs for op-amp circuits. [Rev 5](rev5/README.md) takes 12 V DC and provides seven outputs plus ground. The Rev B load tester plugs into Rev 5 only.

**Keep the 19 V adapter away from Rev 5. Never connect the Rev B tester to Rev 10.**

| Board | Theory of operation | Supplier test guide |
|---|---|---|
| Rev 10, 19 V | [Markdown](rev10/manual/Theory-of-Operation.md) · [PDF](rev10/manual/Theory-of-Operation.pdf) | [Rev 10 bench tests](rev10/output/pdf/Rev10-Bench-Test-Guide.pdf) |
| Rev 5, 12 V and Rev B tester | [Markdown](rev5/manual/Theory-of-Operation.md) · [PDF](rev5/manual/Theory-of-Operation.pdf) | [Rev 5 and Rev B bench tests](rev5/output/pdf/Rev5-RevB-Bench-Test-Guide.pdf) |

## Rev 10 supply for a 19 V adapter

**The Rev 10 design is frozen. Fabrication and student use remain on hold.** The [185 × 115 mm six-layer board](rev10/kicad/19v-10rail-rev10.kicad_pcb) has ten rails, four selectable trip settings, flyback diodes at J6 and 16 underside heatsinks. The [final design review](rev10/simulation/final-review.md) covers the limits of the protection and cooling. No bench measurements establish a continuous current rating, noise floor or ripple limit.

The design specifies a Mean Well GST90A19-P1M adapter (19 V DC, 4.74 A) with a 5.5 × 2.5 mm center-positive plug and a grounded US power cord. The adapter rating describes the source. The board has its own input and output limits.

![Rev 10 power supply, component side](rev10/renders/rev10-3d-top.png)

### Rev 10 sockets and returns

With the components facing you and J1 on the left, [J2 through J6](rev10/renders/socket-guide.pdf) run down the right edge. Each socket has a positive output at the top and a negative output at the bottom. All five center contacts share ground at TP4.

| Socket | Top, pin 3 | Center, pin 2 | Bottom, pin 1 | Voltage between outer pins |
|---|---:|---|---:|---:|
| J2 | +15 V | GND | -15 V | 30 V |
| J3 | +12 V | GND | -12 V | 24 V |
| J4 | +9 V | GND | -9 V | 18 V |
| J5 | +5 V | GND | -5 V | 10 V |
| J6 | +3.3 V | GND | -3.3 V | 6.6 V |

For a +9 V circuit, J4.3 supplies the circuit and J4.2 carries the return. Leave J4.1 unused. The [voltage between the outer pins](rev10/manual/Theory-of-Operation.md#voltage-between-socket-pins) is 18 V.

### Rev 10 protection and test limits

The [classroom guide to known limitations](rev10/known-limitations.md) ranks the hazards students and teachers need to recognize and explains what to do if an output disappears or a fault light comes on.

SW2 selects a nominal trip setting of 25, 50, 100 or 500 mA per rail. A forward overload on one rail requests shutdown of all ten rails. The red TRIP light identifies the affected rail. The green ON light draws current before the sensing resistor, so it can stay lit when a lead breaks. The board can restart automatically after a thermal trip.

The supplier must disconnect all sources and verify discharge before changing connections or moving SW2. Start without external demand. Never parallel outputs or feed a socket from another source. The [startup study](rev10/simulation/ltspice/startup/README.md) covers capacitor charging, reverse current and failure to start under load.

**Startup trips.** At 25 mA, charging 10 µF alone can request shutdown on +12 V or any negative rail in the [startup model](rev10/simulation/ltspice/startup/charging.csv). With 10 µF and 20 mA of steady demand per rail, the [ten-rail simulation](rev10/simulation/ltspice/startup/range100/README.md) predicts five rails above threshold at 50 mA and none at 100 mA. The separate -15 V model crosses the 100 mA threshold at 12 µF and 20 mA under unfavorable startup conditions. These crossings do not tell us whether the hardware will latch. Consider 100 mA only for circuits that can tolerate the higher fault current.

**External power and inductive loads.** D55 and D56 give a connected winding at J6 a [flyback path](rev10/simulation/ltspice/j6_flyback/README.md) through F13 or F14. That path requires both leads to stay connected. The diodes cannot block an external supply. Even with Rev 10 off, a reversed 5 V source can overstress [current monitors U23 and U24](rev10/simulation/ltspice/j6_flyback/monitor/README.md). The trip circuit cannot guarantee protection for the board or a connected circuit.

| Topic | Rev 10 guide |
|---|---|
| Indicator lights, test points and returns | [Pin and LED table](rev10/manual/Theory-of-Operation.md#how-to-read-the-two-lights-beside-each-pin) · [Probe map](rev10/renders/probe-map.pdf) |
| Input protection and the converter bus | [From J1 to the bus](rev10/manual/Theory-of-Operation.md#from-the-19-v-jack-to-the-converter-bus) · [Low-line margin](rev10/verification/input-margin.md) |
| Feedback and negative rail references | [Regulation](rev10/manual/Theory-of-Operation.md#what-each-converter-regulates) · [Local grounds](rev10/manual/Theory-of-Operation.md#why-the-negative-stages-need-local-grounds) |
| Current sensing and shutdown | [SW2 thresholds](rev10/manual/Theory-of-Operation.md#how-sw2-sets-the-overload-threshold) · [Reset and automatic restart](rev10/manual/Theory-of-Operation.md#shutdown-reset-and-automatic-restart) |
| Supplier inspection and qualification | [Bench test guide](rev10/output/pdf/Rev10-Bench-Test-Guide.pdf) · [Contact temperature limits](rev10/output/pdf/Rev10-Bench-Test-Guide.pdf#page=24) |

### Rev 10 board temperatures in open air

The supplier installs 16 XSD188-541 heatsinks in a [4 × 4 grid on 27 mm centers](rev10/mechanical/open-board.md). The board relies on natural convection. The [thermal model](rev10/simulation/lm76003/installed_sinks.csv) includes two estimates of the regulators’ internal power draw. In 25 °C air, the higher estimate puts the peak board temperature at 45.2 °C at idle and 49.1 °C with ten 500 mA loads. Simultaneous full load is a stress case.

![Rev 10 underside with 16 XSD188-541 heatsinks in four rows of four](rev10/renders/rev10-3d-bottom-angle.png)

At the modeled 49.1 °C peak, the [hottest sensor pad](rev10/simulation/thermal/sensor_sites/README.md) reaches only 36.3 °C. The nominal 60 °C thermal shutdown cannot establish safe touch temperatures. The supplier must measure both faces and accessible surfaces with the heatsinks and guard installed, starting at idle.

### Rev 10 mounting and inspection

The supplier mounts each board on four 35 mm M3 standoffs with insulating washers and nuts, then fits the insulating base, nonslip feet and ventilated guard. The [mounting instructions](rev10/mechanical/open-board.md) specify the clearances. The supplier checks the lowest soldered lead against the base and verifies that the guard leaves all five sockets accessible.

The [installation list](rev10/mechanical/integration-bom.csv) covers the hardware, adapter, grounded cord and output leads. The supplier records the underside inspection on [page 25 of the test guide](rev10/output/pdf/Rev10-Bench-Test-Guide.pdf#page=25) before applying power.

The [order checklist](rev10/quotation/order-checklist.md) covers two complete, supplier-assembled and tested units. The [release checks](rev10/verification/release-checks.txt) list the remaining manufacturing and qualification requirements, including startup, fault response, voltage regulation, ripple and noise with the specified adapter and leads.

## Rev 5 supply and Rev B load tester

The [Rev 5 and Rev B classroom guide](rev5/known-limitations.md) ranks the hazards for both boards and explains why seven correct voltage readings can hide a missing tester return.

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
| [Rev 10](rev10/README.md) | [KiCad project](rev10/kicad/) · [Schematic](rev10/19v-10rail-rev10-schematic.pdf) · [Assembly locator](rev10/renders/assembly-locator.pdf) | [Fabrication and assembly data](rev10/jlcpcb/) · [Mounting requirements](rev10/mechanical/open-board.md) · [Installation list](rev10/mechanical/integration-bom.csv) |
| [Rev 5](rev5/README.md) | [KiCad project](rev5/kicad/) · [Schematic](rev5/12v-3a-to-8rail-rev5-schematic.pdf) · [Assembly map](rev5/renders/assembly-top.svg) | [Fabrication and assembly data](rev5/jlcpcb/) · [Initial test record](rev5/verification/supplier-test-record.md) |
| Rev B | [KiCad project](rev5_tester_revB/kicad/) · [Schematic](rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf) · [Probe map](rev5_tester_revB/renders/tester-B-probe-points.png) | [Fabrication and assembly data](rev5_tester_revB/jlcpcb/) · [Mechanical drawings](rev5_tester_revB/mechanical/) · [Load sets](rev5_tester_revB/verification/load-sets.csv) |

Open each project in KiCad 10 with the standard libraries and its local library tables.

## Simulation records

### Rev 10 voltage and current during load changes

The [ten-rail LTspice study](rev10/simulation/ltspice/rail_steps/README.md) compares the voltage at the load with the current through each sensing resistor. When demand rises quickly, the outgoing lead and the return lead both contribute to the voltage drop. The table shows how three sets of assumptions affect the same +3.3 V output at J6.3, measured relative to the load end of the J6.2 return.

| Load transition time and deck | Inductance per lead | Capacitor at load | Lowest voltage | Highest voltage |
|---|---:|---:|---:|---:|
| 10 µs (base.cir) | 100 nH | 1 µF | 3.212 V | 3.331 V |
| 1 µs (long_dense.cir) | 500 nH | 1 µF | 2.950 V | 3.617 V |
| 1 µs (bulk.cir) | 500 nH | 10 µF | 3.178 V | 3.364 V |

![Rev 10 simulated voltage at the load and current through R203 during a 1 µs change](rev10/simulation/ltspice/rail_steps/j6_step.png)

The [averaged model](rev10/simulation/ltspice/rail_steps/rails.csv) changes the resistive loads from 25 to 500 mA at nominal voltage. The larger capacitor reduces the voltage swing in the 500 nH case, but the [protection simulation](rev10/simulation/ltspice/rail_steps/protection.csv) predicts more possible trips. The supplier must verify the actual leads and loads together.

The [switching model](rev10/simulation/ltspice/rail_steps/switching.csv) checks each J6 rail separately. See the [output resistance study](rev10/simulation/ltspice/switching/resistance/README.md) for steady voltage drops and the [mixed-load study](rev10/simulation/ltspice/mixed_load/README.md) for the ±9 V pair while other loads change.

### Rev 5 manufacturer model comparison

The [TI model study](rev5/simulation/ltspice/manufacturer/) uses five public libraries for U1, U3, U4, U7, U8, U9 and U10. The models for the three linear regulators and U11 still use approximations. The [preparation script](rev5/simulation/ltspice/manufacturer/Prepare-TIModels.ps1) downloads the libraries from TI and keeps them outside version control. [Appendix C of the guide](rev5/manual/Theory-of-Operation.md#p65) explains the adaptations and compares the waveforms on [pages 65 to 70 of the PDF](rev5/manual/Theory-of-Operation.pdf#page=80).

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
