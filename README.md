# OpAmp Breadboard Power Supply

[Rev 10](rev10/README.md) is the 19 V, ten-rail design for op-amp circuits. Its five sockets supply paired positive and negative outputs at 15, 12, 9, 5 and 3.3 V. The [release checks](rev10/verification/release-checks.txt) list the limits that require supplier qualification. The [archive](.archive/README.md) contains the earlier designs and the Rev 10 review.

Rev 5 takes 12 V and supplies seven voltages plus ground. **Keep the 19 V adapter away from Rev 5.** The Rev 6 and Rev 7 prototypes take 19 V and supply eight voltages plus one ground. The Rev B tester plugs directly into Rev 5. Its ground contacts land on live outputs on both 19 V boards. Use a supplier-verified cable for [Rev 6](.archive/rev6/README.md#rev-b-test-cable) or [Rev 7](.archive/rev7/manual/Theory-of-Operation.md#the-rev-b-tester-and-its-return-cable).

| Supply | Theory of operation | Design status |
|---|---|---|
| Rev 5 | [Markdown](rev5/manual/Theory-of-Operation.md) · [Rev 5 PDF](rev5/manual/Theory-of-Operation.pdf) | See the [inrush assessment](rev5/manual/Theory-of-Operation.md#p76) and [D1 cooling options](rev5/manual/Theory-of-Operation.md#p77). |
| Rev 6 | [Markdown](.archive/rev6/manual/Theory-of-Operation.md) · [Rev 6 PDF](.archive/rev6/manual/Theory-of-Operation.pdf) | [Unbuilt prototype](.archive/rev6/README.md) with eight 500 mA design targets. Eight synchronous converters share a [passive heat sink](.archive/rev6/mechanical/passive-cooling.pdf). The board can restart after a thermal trip. Adapter and thermal qualification remain open. |
| Rev 7 | [Markdown](.archive/rev7/manual/Theory-of-Operation.md) · [Rev 7 PDF](.archive/rev7/manual/Theory-of-Operation.pdf) | [185 × 115 mm prototype](.archive/rev7/README.md) with four current ranges, latched fault lights and manual reset. The [quote package](.archive/rev7/quotation/Rev7-turnkey-RFQ.zip) excludes a heat sink. The INA214C monitors share a buffered reference. Full-load thermal qualification remains open. |
| Rev 8 | [Markdown](.archive/rev8/manual/Theory-of-Operation.md) · [Rev 8 PDF](.archive/rev8/manual/Theory-of-Operation.pdf) | [Ten-rail prototype](.archive/rev8/README.md) with five three-pin sockets and [four heatsinks bonded underneath](.archive/rev8/mechanical/REV8-bonding.pdf). Use the Mean Well GST90A19-P1M (19 V DC, 4.74 A, 90 W) and a grounded US cord. Never connect the Rev B tester directly. The [temperature maps](.archive/rev8/verification/thermal/REV8-four-heatsinks.pdf) show estimates. Simultaneous 500 mA operation awaits bench qualification. |
| Rev 9 | [Markdown](.archive/rev9/manual/Theory-of-Operation.md) · [Rev 9 PDF](.archive/rev9/manual/Theory-of-Operation.pdf) | [Six-layer ten-rail prototype](.archive/rev9/README.md), 19 V DC, four bonded heatsinks. The [thermal model](.archive/rev9/verification/thermal/REV9-four-heatsinks.pdf) predicts a 43.6 °C board peak at 25 °C ambient with ten 500 mA loads. Use the [test guide](.archive/rev9/output/pdf/Rev9-Bench-Test-Guide.pdf) before assigning a continuous rating. |
| Rev 10 | [Markdown](rev10/manual/Theory-of-Operation.md) · [Rev 10 PDF](rev10/manual/Theory-of-Operation.pdf) | [Six-layer open board](rev10/README.md) without heatsinks. **Thermal hold.** At 25 °C ambient with ten 500 mA loads the [U4 and U6 study](rev10/simulation/lm76003/README.md) predicts 53.2 or 57.6 °C on top, depending on bias loss. The [test guide](rev10/output/pdf/Rev10-Bench-Test-Guide.pdf) covers qualification. |

## Fillable bench test guides

Use a separate copy of the [Rev 5 supply and Rev B tester guide](rev5/output/pdf/Rev5-RevB-Bench-Test-Guide.pdf) for each pair. Check the tester while detached and the supply alone before connecting them. The [Rev 7 guide](.archive/rev7/output/pdf/Rev7-Bench-Test-Guide.pdf) covers the 19 V prototype and its selectable current protection.

Use the [Rev 8 guide](.archive/rev8/output/pdf/Rev8-Bench-Test-Guide.pdf) for each board and its paired GST90A19-P1M. Check the supplier's bond inspection record on page 25 before applying power. Page 22 records adapter performance with all ten rails loaded.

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

## Rev 6 connector and power budget

With J1 on the left and the components facing you, the right-hand socket reads from top to bottom as follows.

| J2 pin | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|---|
| Output V | +15 | +12 | +5 | +3.3 | GND | -3.3 | -5 | -12 | -15 |

The design calls for an isolated, regulated 19 V, 3.42 A adapter with a 5.5 × 2.5 mm center-positive plug. A load of 500 mA on all eight outputs would draw 35.3 W at nominal voltage. One polarity alone can put 2 A on J2.5. The [guide](.archive/rev6/manual/Theory-of-Operation.md) covers input protection, return current and open-air temperature estimates. Disconnect all power before mating the plug.

![19 V Rev 6 supply](.archive/rev6/renders/rev6-3d-top.png)

## Rev 5 pin assignments and test limits

Rev 5 is a prototype. The limits below apply to initial tests in open air. The supplier must verify continuous loads, protection and temperatures in the intended enclosure. For commissioning, the engineer uses an isolated bench supply with current limiting and monitoring. The intended adapter supplies isolated, regulated 12 V DC at 3 A through a 5.5 × 2.1 mm plug with a positive center contact.

With the components facing you and J1 on the left, pin 1 is at the bottom of J2. The table follows the socket from bottom to top.

| J2 pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Output V | −15 | −12 | −5 | GND | +3.3 | +5 | GND | +12 | +15 |
| Individual test limit (A) | 0.50 | 0.10 | 0.50 | N/A | 0.25 | 0.50 | N/A | 0.10 | 0.50 |

Rev 5 provides ground at J2.4 and J2.7 and has four more ground contacts at J3. During testing, the engineer must keep measured output below 20 W and DC input below 30 W. The individual limits add up to more power than the board allows. The sum of the current magnitudes must also stay below 1 A for each pair of outputs that shares a converter (+5 V and +3.3 V, +15 V and +12 V, −15 V and −12 V).

SW1 leaves the input circuit live. Before changing connections, the engineer must disconnect J1 and all other sources, including USB VBUS, and verify discharge as described in the [Rev 5](rev5/manual/Theory-of-Operation.md#p45) or [Rev 6](.archive/rev6/manual/Theory-of-Operation.md#supplier-tests) test procedure.

## Rev 5 board temperatures under the Digital load

![Rev 5 board temperatures in open air and inside the closed Hammond 1591XXSSBK case. Circles mark the area near input diode D1. Both maps use the same temperature scale.](rev5/manual/figures/thermal-digital.png)

In a 25 °C room with still air, the [Rev 5 thermal model](rev5/manual/Theory-of-Operation.md#p74) puts the hottest part of the board near D1. Under a steady Digital load, that area reaches an estimated 62 °C in open air and 76 °C in the closed case. The maps show calculated board temperatures. The silicon inside D1 can run hotter.

## Board files

| Board | Design | Hardware references |
|---|---|---|
| [Rev 5](rev5/README.md) | [KiCad project](rev5/kicad/) · [Schematic](rev5/12v-3a-to-8rail-rev5-schematic.pdf) · [Assembly map](rev5/renders/assembly-top.svg) | [Fabrication and assembly data](rev5/jlcpcb/) · [Initial test record](rev5/verification/supplier-test-record.md) |
| [Rev 6](.archive/rev6/README.md) | [KiCad project](.archive/rev6/kicad/) · [Schematic](.archive/rev6/19v-8rail-rev6-schematic.pdf) · [Assembly locator](.archive/rev6/renders/assembly-locator.pdf) | [Turnkey quotation package](.archive/rev6/quotation/Rev6-turnkey-RFQ.zip) · [Supplier requirements](.archive/rev6/README.md) · [Fabrication and assembly data](.archive/rev6/jlcpcb/) · [Checks](.archive/rev6/verification/release-checks.txt) |
| Rev B | [KiCad project](rev5_tester_revB/kicad/) · [Schematic](rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf) · [Probe map](rev5_tester_revB/renders/tester-B-probe-points.png) | [Fabrication and assembly data](rev5_tester_revB/jlcpcb/) · [Mechanical drawings](rev5_tester_revB/mechanical/) · [Load sets](rev5_tester_revB/verification/load-sets.csv) |

Open each project in KiCad 10 with the standard libraries and its local library tables. For Rev 5, the [hardware requirements](rev5/manual/Theory-of-Operation.md#p44) cover work beyond the board order. The supplier must fill and cap the thermal vias, solder the headers and all other parts, verify resistor clearances and install the feet, supports, fittings, guard and correct masks. The quote must include electrical and mechanical tests, the adapter and leads, plus any required enclosure machining, installation and testing.

The [assembly drawing](rev5_tester_revB/Rev%20B%20assembly%20drawing.pdf) specifies how the supplier mounts the resistors and connectors. The [clip template](rev5_tester_revB/Rev%20B%20clip%20fit%20template.pdf) shows the spacing between posts, and the [meter guide](rev5_tester_revB/Rev%20B%20DMM%20clip%20guide.pdf) identifies the connections for each switch.

![Rev B switched loads and measurement posts](rev5_tester_revB/renders/tester-B-probe-points.png)

The tester and supply need independent supports. Test Rev 5 outside its case. Keep the passive cooler installed on Rev 6. With power disconnected, the engineer checks the P3 return to J3 on Rev 5 or through the cable to J2.5 on Rev 6 before each run. Every selected switch must belong to one [permitted profile](rev5/manual/Theory-of-Operation.md#p51). Never close all eleven switches. The resistors can get hot enough to burn skin.

## Simulation records

### Rev 6 input and load studies

The [Rev 6 LTspice studies](.archive/rev6/simulation/ltspice/) cover startup, the three tester profiles, single-polarity loads, all eight outputs together, line variation, higher resistance and input interruptions. The [results](.archive/rev6/simulation/ltspice/results.csv) separate jack power from socket power. The [fanless thermal study](.archive/rev6/simulation/ltspice/passive.csv) estimates local PCB temperatures at 30 °C ambient and three cooling conditions.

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
