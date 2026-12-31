# OpAmp Breadboard Power Supply

[Rev 10](rev10/README.md) takes 19 V DC and provides five pairs of outputs for op-amp circuits. [Rev 5](rev5/README.md) takes 12 V DC and provides seven outputs plus ground. The Rev B load tester plugs into Rev 5 only.

**Keep the 19 V adapter away from Rev 5. Never connect the Rev B tester to Rev 10.**

| Board | Theory of operation | Supplier test guide |
|---|---|---|
| Rev 10, 19 V | [Markdown](rev10/manual/Theory-of-Operation.md) · [PDF](rev10/manual/Theory-of-Operation.pdf) | [Rev 10 bench tests](rev10/output/pdf/Rev10-Bench-Test-Guide.pdf) |
| Rev 5, 12 V and Rev B tester | [Markdown](rev5/manual/Theory-of-Operation.md) · [PDF](rev5/manual/Theory-of-Operation.pdf) | [Rev 5 and Rev B bench tests](rev5/output/pdf/Rev5-RevB-Bench-Test-Guide.pdf) |

## Rev 10 output sockets and thermal limits

With J1 on the left and the components facing you, [sockets J2 through J6](rev10/renders/socket-guide.pdf) provide ±15 V, ±12 V, ±9 V, ±5 V and ±3.3 V from top to bottom. Each socket has the positive output above the ground contact and the negative output below it.

**Fabrication and student use are on hold.** The six-layer board uses natural convection without heatsinks. At 25 °C ambient, the [U4 and U6 study](rev10/simulation/lm76003/README.md) estimates a peak board temperature of 45.7 or 50.1 °C at idle and 53.2 or 57.6 °C with ten 500 mA loads. The two estimates use different assumptions about bias losses.

The supplier must measure accessible surfaces at idle before testing under load. Page 24 of the [test guide](rev10/output/pdf/Rev10-Bench-Test-Guide.pdf#page=24) gives the contact limits. The 500 mA setting is a target for each rail. The [release checks](rev10/verification/release-checks.txt) and [order checklist](rev10/quotation/order-checklist.md) cover the measurements and supplier approvals required for two complete units.

![Rev 10 power supply, component side](rev10/renders/rev10-3d-top.png)

## Rev 5 supply and Rev B load tester

The supplier uses a separate copy of the [bench test guide](rev5/output/pdf/Rev5-RevB-Bench-Test-Guide.pdf) for each pair and checks each board separately before connecting them. The [inrush assessment](rev5/manual/Theory-of-Operation.md#p76) covers startup current. The [cooling options](rev5/manual/Theory-of-Operation.md#p77) address heat from the input diode D1.

![Rev 5 power supply, component side](rev5/renders/board-top.png)

## Rev 5 guide to the circuit and tests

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

## Rev 5 pin assignments and test limits

Rev 5 is a prototype. The limits below apply to initial tests in open air. The supplier must verify continuous loads, protection and temperatures in the intended enclosure. For commissioning, the engineer uses an isolated bench supply with current limiting and monitoring. The intended adapter supplies isolated, regulated 12 V DC at 3 A through a 5.5 × 2.1 mm plug with a positive center contact.

With the components facing you and J1 on the left, pin 1 is at the bottom of J2. The table follows the socket from bottom to top.

| J2 pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Output V | −15 | −12 | −5 | GND | +3.3 | +5 | GND | +12 | +15 |
| Individual test limit (A) | 0.50 | 0.10 | 0.50 | N/A | 0.25 | 0.50 | N/A | 0.10 | 0.50 |

Rev 5 provides ground at J2.4 and J2.7 and has four more ground contacts at J3. During testing, the engineer must keep measured output below 20 W and DC input below 30 W. The individual limits add up to more power than the board allows. The sum of the current magnitudes must also stay below 1 A for each pair of outputs that shares a converter (+5 V and +3.3 V, +15 V and +12 V, −15 V and −12 V).

SW1 leaves the input circuit live. Before changing connections, the engineer must disconnect J1 and all other sources, including USB VBUS, and verify discharge as described in the [Rev 5 test procedure](rev5/manual/Theory-of-Operation.md#p45).

## Rev 5 board temperatures under the Digital load

![Rev 5 board temperatures in open air and inside the closed Hammond 1591XXSSBK case. Circles mark the area near input diode D1. Both maps use the same temperature scale.](rev5/manual/figures/thermal-digital.png)

In a 25 °C room with still air, the [Rev 5 thermal model](rev5/manual/Theory-of-Operation.md#p74) puts the hottest part of the board near D1. Under a steady Digital load, that area reaches an estimated 62 °C in open air and 76 °C in the closed case. The maps show calculated board temperatures. The silicon inside D1 can run hotter.

## Board files

| Board | Design | Hardware references |
|---|---|---|
| [Rev 10](rev10/README.md) | [KiCad project](rev10/kicad/) · [Schematic](rev10/19v-10rail-rev10-schematic.pdf) · [Assembly locator](rev10/renders/assembly-locator.pdf) | [Fabrication and assembly data](rev10/jlcpcb/) · [Mounting requirements](rev10/mechanical/open-board.md) · [Installation list](rev10/mechanical/integration-bom.csv) |
| [Rev 5](rev5/README.md) | [KiCad project](rev5/kicad/) · [Schematic](rev5/12v-3a-to-8rail-rev5-schematic.pdf) · [Assembly map](rev5/renders/assembly-top.svg) | [Fabrication and assembly data](rev5/jlcpcb/) · [Initial test record](rev5/verification/supplier-test-record.md) |
| Rev B | [KiCad project](rev5_tester_revB/kicad/) · [Schematic](rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf) · [Probe map](rev5_tester_revB/renders/tester-B-probe-points.png) | [Fabrication and assembly data](rev5_tester_revB/jlcpcb/) · [Mechanical drawings](rev5_tester_revB/mechanical/) · [Load sets](rev5_tester_revB/verification/load-sets.csv) |

Open each project in KiCad 10 with the standard libraries and its local library tables. For Rev 5, the [hardware requirements](rev5/manual/Theory-of-Operation.md#p44) cover work beyond the board order. The supplier must fill and cap the thermal vias, solder the headers and all other parts, verify resistor clearances and install the feet, supports, fittings, guard and correct masks. The quote must include electrical and mechanical tests, the adapter and leads, plus any required enclosure machining, installation and testing.

The [assembly drawing](rev5_tester_revB/Rev%20B%20assembly%20drawing.pdf) specifies how the supplier mounts the resistors and connectors. The [clip template](rev5_tester_revB/Rev%20B%20clip%20fit%20template.pdf) shows the spacing between posts, and the [meter guide](rev5_tester_revB/Rev%20B%20DMM%20clip%20guide.pdf) identifies the connections for each switch.

![Rev B switched loads and measurement posts](rev5_tester_revB/renders/tester-B-probe-points.png)

The supplier supports the tester and supply independently and tests Rev 5 outside its case. With power disconnected, the engineer checks the P3 return to J3 on Rev 5 before each run. Every selected switch must belong to one [permitted profile](rev5/manual/Theory-of-Operation.md#p51). Never close all eleven switches. The resistors can get hot enough to burn skin.

## Simulation records

### Rev 10 regulation and startup

The [Rev 10 LTspice studies](rev10/simulation/ltspice/README.md) cover the ten rails and overload protection. The [J6 study](rev10/simulation/ltspice/switching/resistance/README.md) separates voltage drops in the board and leads. The [startup study](rev10/simulation/ltspice/startup/README.md) explains why the supplier must start the board without external demand.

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
