# 12 V breadboard power supply with eight rails

The Rev 5 and Rev 6 boards each convert one isolated, regulated 12 V DC input into seven fixed voltages. All seven share a common ground, which counts as the eighth rail. The Rev B tester plugs directly into Rev 5. Rev 6 uses a [reusable test cable](rev6/README.md#rev-b-test-cable). Never plug the tester directly into Rev 6 because the load resistors would have no ground return.

| Supply | Theory of operation | Design status |
|---|---|---|
| Rev 5 | [Markdown](rev5/manual/Theory-of-Operation.md) · [Rev 5 PDF](rev5/manual/Theory-of-Operation.pdf) | See the [inrush assessment](rev5/manual/Theory-of-Operation.md#p76) and [D1 cooling options](rev5/manual/Theory-of-Operation.md#p77). |
| Rev 6 | [Markdown](rev6/manual/Theory-of-Operation.md) · [Rev 6 PDF](rev6/manual/Theory-of-Operation.pdf) | [Unbuilt prototype](rev6/README.md) with an input eFuse and delayed inverter startup. Supplier review and qualification remain open. |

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

## Pin assignments and test limits

Both boards are prototypes. The limits below apply to initial tests in open air. The supplier must verify continuous loads, protection and temperatures in the intended enclosure. For commissioning, the engineer uses an isolated bench supply with current limiting and monitoring. The intended adapter supplies isolated, regulated 12 V DC at 3 A through a 5.5 × 2.1 mm plug with a positive center contact.

With the components facing you and J1 on the left, pin 1 is at the bottom of J2. The table follows the socket from bottom to top.

| J2 pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Output V | −15 | −12 | −5 | GND | +3.3 | +5 | GND | +12 | +15 |
| Individual test limit (A) | 0.50 | 0.10 | 0.50 | N/A | 0.25 | 0.50 | N/A | 0.10 | 0.50 |

Both boards provide ground at J2.4 and J2.7. Only Rev 5 has four more ground contacts at J3. During testing, the engineer must keep measured output below 20 W and DC input below 30 W. The individual limits add up to more power than the board allows. The sum of the current magnitudes must also stay below 1 A for each pair of outputs that shares a converter (+5 V and +3.3 V, +15 V and +12 V, −15 V and −12 V).

SW1 leaves the input circuit live. Before changing connections, the engineer must disconnect J1 and all other sources, including USB VBUS, and verify discharge as described in the [Rev 5](rev5/manual/Theory-of-Operation.md#p45) or [Rev 6](rev6/manual/Theory-of-Operation.md#p45) test procedure.

## Rev 5 board temperatures under the Digital load

![Rev 5 board temperatures in open air and inside the closed Hammond 1591XXSSBK case. Circles mark the area near input diode D1. Both maps use the same temperature scale.](rev5/manual/figures/thermal-digital.png)

In a 25 °C room with still air, the [Rev 5 thermal model](rev5/manual/Theory-of-Operation.md#p74) puts the hottest part of the board near D1. Under a steady Digital load, that area reaches an estimated 62 °C in open air and 76 °C in the closed case. The maps show calculated board temperatures. The silicon inside D1 can run hotter.

## Board files

| Board | Design | Hardware references |
|---|---|---|
| [Rev 5](rev5/README.md) | [KiCad project](rev5/kicad/) · [Schematic](rev5/12v-3a-to-8rail-rev5-schematic.pdf) · [Assembly map](rev5/renders/assembly-top.svg) | [Fabrication and assembly data](rev5/jlcpcb/) · [Initial test record](rev5/verification/supplier-test-record.md) |
| [Rev 6](rev6/README.md) | [KiCad project](rev6/kicad/) · [Schematic](rev6/12v-3a-to-8rail-rev6-schematic.pdf) · [Assembly locator](rev6/renders/assembly-locator.pdf) | [Supplier requirements](rev6/README.md) · [Fabrication and assembly data](rev6/jlcpcb/) · [Checks](rev6/verification/release-checks.txt) |
| Rev B | [KiCad project](rev5_tester_revB/kicad/) · [Schematic](rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf) · [Probe map](rev5_tester_revB/renders/tester-B-probe-points.png) | [Fabrication and assembly data](rev5_tester_revB/jlcpcb/) · [Mechanical drawings](rev5_tester_revB/mechanical/) · [Load sets](rev5_tester_revB/verification/load-sets.csv) |

Open each project in KiCad 10 with the standard libraries and its local library tables. The [hardware requirements](rev5/manual/Theory-of-Operation.md#p44) cover work beyond the board order. The supplier must fill and cap the thermal vias, solder the headers and all other parts, verify resistor clearances and install the feet, supports, fittings, guard and correct masks. The quote must include electrical and mechanical tests, the adapter and leads, plus any required enclosure machining, installation and testing.

The [assembly drawing](rev5_tester_revB/Rev%20B%20assembly%20drawing.pdf) specifies how the supplier mounts the resistors and connectors. The [clip template](rev5_tester_revB/Rev%20B%20clip%20fit%20template.pdf) shows the spacing between posts, and the [meter guide](rev5_tester_revB/Rev%20B%20DMM%20clip%20guide.pdf) identifies the connections for each switch.

![Rev B switched loads and measurement posts](rev5_tester_revB/renders/tester-B-probe-points.png)

The tester and supply need independent supports with the supply outside its case. With power disconnected, the engineer checks the P3 return to J3 on Rev 5 or through the cable to J2.4 on Rev 6 before each run. Every selected switch must belong to one [permitted profile](rev5/manual/Theory-of-Operation.md#p51). Never close all eleven switches. The resistors can get hot enough to burn skin.

## Simulation records

### Rev 6 input and load studies

The [Rev 6 decks and data](rev6/simulation/ltspice/) cover the three profiles, delayed turn-on, a line disturbance, timing variation and a [729-case R56 pulse study](rev6/simulation/ltspice/README.md#r56-pulse-rating). The [TI comparison](rev6/simulation/ltspice/manufacturer/) starts with charged rails. Read the [model limits](rev6/manual/Theory-of-Operation.md#p37) before interpreting the input and output power difference as heat.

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

The [Earlier hardware revisions](.archive/) document other circuits. Keep their parts lists and fabrication files separate from those for Rev 5, Rev 6 and Rev B.
