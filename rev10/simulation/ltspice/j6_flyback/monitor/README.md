# Rev 10 J6 current monitor protection

Keep the present U23 and U24 sense paths for supplier evaluation. The most promising passive option for U23 cuts input current substantially but consumes most of the remaining +3.3 V regulation margin. It cannot address the separate reverse supply risk at U24. The results do not qualify J6 for an external power source.

## What each monitor sees

The [schematic](../../../../19v-10rail-rev10-schematic.pdf), [board](../../../../kicad/19v-10rail-rev10.kicad_pcb), [BOM](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) and [placement list](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) identify U23 and U24 as INA214CIDCKR. Their references differ.

- U23 pin 2 connects to GND_IN. Pins 4 and 5 sense R203 pins 1 and 2 respectively. When a connected coil drives J6.3 negative, both inputs can fall below GND_IN.
- U24 pin 2 and pin 5 connect to R204 pin 1, the local -3.3 V reference. Pin 4 senses R204 pin 2. If another supply drives J6.1 positive while Rev 10 is off, the local reference can rise above AUX5 and V_ZERO.

The [INA214 data sheet](https://www.ti.com/lit/ds/symlink/ina210.pdf), section 5.1, sets the version C common-mode minimum at 0.1 V below the device ground. Footnote 3 permits excursions when terminal current is limited to 5 mA. The REF range starts 0.3 V below device ground. Neither a simulated current below 5 mA nor a small transient voltage demonstrates survival.

## U23 input current

The table gives the larger peak magnitude at pin 4 or 5. Each resistance applies to both inputs. The 130 Ω case also changes R203 from 50 to 56 mΩ to compensate for lost gain. The table uses the [nominal faults](fault.csv), [temperature sensitivity](temperature.csv) and [compensated cases](margin.csv).

| Inputs | 480 mA winding at 27 °C | Reversed 5 V, supply off at 27 °C | Reversed 5 V, supply off at 75 °C with 50 mV return shift |
|---|---:|---:|---:|
| Fitted | 4.87 mA | 19.76 mA | 32.39 mA |
| 10 Ω | 2.82 mA | 10.34 mA | 16.77 mA |
| 47 Ω | 1.20 mA | 3.87 mA | 6.17 mA |
| 120 Ω | 0.60 mA | 1.78 mA | 2.80 mA |
| 130 Ω and 56 mΩ shunt | 0.56 mA | 1.67 mA | 2.62 mA |

The [powered cases](powered.csv) give about 19.6 mA at the fitted U23 during reversal. The 130 Ω trial gives 1.66 mA. The 5 V source has 1 Ω series resistance and ramps in 10 µs. Neither input resistor limits current at the socket. The [J6 fault study](../README.md) covers heating, fuse limits and reverse power on the bus.

The fitted circuit also reaches 15.54 mA in the winding case at 75 °C with the same return shift. This estimate uses only the input clamp model. The 4.87 mA result at 27 °C leaves little margin for temperature, ground offset or component variation.

### Protection versus measurement accuracy

TI recommends keeping input resistors at or below 10 Ω for accuracy. Table 6-2 gives an INA214 gain factor of 10000 / (10000 + 9 × R), where R is each series resistance in ohms. A pair of 130 Ω parts reduces gain by about 10.5%. Multiplying by 56 / 50 gives a nominal combined sensitivity of 1.0027 times the original. The calculation cannot remove bias mismatch, temperature drift or high-frequency errors.

The [ramp measurements](ramp.csv), [paired shunt cases](paired.csv) and [tolerance sweep](tolerances.csv) use a 1 mA/µs ramp after 150 µs at zero load. These are dynamic crossings, including monitor lag. With a 1% shunt the fitted U23 crosses the 100 mA range at 110.1 to 112.2 mA. With 130 Ω and 56 mΩ, all at 1%, the range is 108.5 to 112.6 mA. The 25 mA setting shifts from 30.9 to 31.5 mA to a wider 29.8 to 32.3 mA interval. The sweep varies only the three resistances at 27 °C.

On a 25 to 500 mA step the extra 6 mΩ costs about 3 mV at 500 mA. The [higher resistance case](margin.csv) uses 20 mΩ to the clamp, a 100 mΩ fuse, 80 mΩ from the fuse to the socket and the [parent leads](../README.md). The 130 Ω option reaches +3.13722 V, only 2.22 mV above the provisional +3.135 V limit. Adding 5 mΩ to the route gives +3.13476 V, compared with +3.13772 V on the fitted circuit at the same resistance. The undershoot is too small to predict a physical failure, but the margin is inadequate for a change. A 133 Ω pair produces a similar tradeoff.

## U24 supply reversal

In test_n_offwrong1_0r_27c_0mv.cir the model holds AUX5 and V_ZERO at 0 V relative to the board while the external source drives J6.1 positive. Both pins fall to -0.462 V relative to U24 pin 2. Even an additional SS34 from the local reference to board ground gives -0.413 V and takes 0.90 A peak in local_1_27c.cir. The [extra diode study](margin.csv) spans 0, 27 and 75 °C. Series sense resistors cannot correct reversed supply polarity. Actual unpowered node impedances remain unverified. The supplier must evaluate U24 supply and reference currents as well as both sense pins.

## Parts and cost

The [130 Ω 0805W8F1300T5E](https://jlcpcb.com/partdetail/C17451) and [56 mΩ 1206W3F560MT5E](https://jlcpcb.com/partdetail/C247546) listings give $0.0027 and $0.0199 each, with 21,222 and 4,933 listed. Replacing one [RL1206FR-070R05L](https://jlcpcb.com/partdetail/C375525) at $0.0132 gives a net increase of $0.0121 per board and two placements. The two-board lot needs four input resistors and two replacement shunts before losses. The catalog lists ±800 ppm/°C for the candidate shunt. A 50 °C rise at that limit could add 4% resistance error.

The [133 Ω RGT1608P-1330-B-T5](https://jlcpcb.com/partdetail/C2144849), [ERJ-U03F1330V](https://jlcpcb.com/partdetail/C1859179) and [Vishay WSL1206R0560FEA18](https://jlcpcb.com/partdetail/C3935317) showed no stock. The [10 Ω](https://jlcpcb.com/partdetail/C22859) and [47 Ω](https://jlcpcb.com/partdetail/C23182) parts were $0.0014 each. Prices are small-quantity estimates. Installed cost, losses, feeder charges, allocation, routing and qualification remain unquoted. No candidate is approved for substitution.

## Simulation method and limitations

Use LTspice 26.2.1 and the [TI INA214 TINA-TI model SBOM330A](https://www.ti.com/lit/zip/SBOM330A). Place the local INA214.LIB file in private with normal line endings. Preserve the license and keep the library outside Git. The model approximates an INA214 and does not qualify the C revision's protection structures. LTspice reports small MOSFET geometry cautions in the library. The model notes also flag limitations in common-mode transient behavior.

Run the scripts here with the path to LTspice.exe as the first argument. For [check_inputs.py](check_inputs.py), supply fault, powered, temperature or ramp as the second argument, once each. Then run [match_shunt.py](match_shunt.py), [tolerances.py](tolerances.py) and [check_margin.py](check_margin.py). The scripts create copies of the [parent LTspice decks](../outputs/) in runs. No live fault tests are implied. Follow the [supplier isolation, discharge and stop rules](../../../../output/pdf/Rev10-Bench-Test-Guide.pdf).

- The 100 mH winding starts at 480 mA with 6.6 Ω series resistance and charged output banks. Unpowered external-source cases start discharged. The powered cases use 19 V, a single converter and the parent shutdown model. The fitted powered cases retain the behavioral trip decision while the TI model loads the inputs. The compensated powered cases use the TI output for the decision.
- The unpowered, winding and powered cases use Gear with 50, 100 and 20 ns maximum steps respectively. Measurements cover 1 µs to 4 ms, 1 µs to 8 ms and 1.5 to 5 ms. Load steps use 10 ns and the parent measurement windows. The full model uses 27 °C with GND_IN at board ground. The 0 and 75 °C U23 sensitivities place GND_IN 50 mV above board ground. The temperature and return changes are combined stress assumptions.
- Full-model attempts at extreme temperatures and on several negative-rail fault paths stalled with numerical warnings. The temperature cases and the negative off-feed, powered feed and powered reversal cases use only the TI library's D_Z26V input clamps. They cannot predict amplifier output, supply or reference current. The off-state U24 local diode comparison at 27 °C uses the full model. Some operating points require source stepping. The initial_relaxations column reports tolerance relaxation ending before 1 ps. No late relaxation is accepted.
- The CSV values use SI units. Pin minima and supply and reference voltages use the monitor's own ground. The current columns give absolute peaks. For a fault waveform plot I(Vp4), I(Vp5), V(p4,gin) and V(p5,gin) for U23. Substitute local for gin on U24 and include V(aux,local) and V(zero,local). The ramp plots use I(Iload) and V(sense,gin).
