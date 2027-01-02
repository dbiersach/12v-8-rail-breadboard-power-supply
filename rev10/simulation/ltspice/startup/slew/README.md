# Rev 10 capacitor charging on the 25 mA range

Keep the existing protection timing. None of the simple ramp changes prevents shutdown requests with 10 µF on every rail. Seven separate output switches help with a 5 mA load, but their timing can leave one side of a split supply powered for nearly 0.2 s before the other reaches its target. The switches and timing parts appear only in these simulations.

## Why the same capacitor behaves differently on each rail

A 10 µF capacitor charged to +12 V in 4 ms draws an average of 30 mA. U5 has a [fixed 3.2 to 5.4 ms soft start](https://www.ti.com/lit/ds/symlink/lmr51420.pdf). At 5 mA of additional demand the [ten-rail model](averaged/lowload.cir) predicts a +12 V monitor peak equivalent to 35.0 mA. The nominal trip threshold on this range is about 27.1 mA. Even an ideal linear rise would need more than 5.4 ms for 10 µF with 5 mA of demand, or 16.9 ms with 20 mA. Real waveforms need margin for peak current and part tolerances.

On the negative stages, the rising bus couples through the local input capacitors. Bias current also flows into the local references. Before U4 starts, its reservoir rises about 0.225 V above board ground in [fitted.cir](averaged/fitted.cir). The regulator first reverses that voltage. Extending the reference ramp has little effect on the peak during this interval.

The [schematic](../../../../19v-10rail-rev10-schematic.pdf), [PCB](../../../../kicad/19v-10rail-rev10.kicad_pcb), [BOM](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) and [placements](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) identify U4 and U6 as LM76003RNPR. Both leave SS/TRK pin 11 open. The 47 nF trials connect that pin to the individual converter reference, -15V_REG or -12V_REG. The [LM76003 data sheet, section 7.3.6](https://www.ti.com/lit/ds/symlink/lm76003.pdf) gives the charging current and ramp relationship.

## Input and converter ramps

The [ten-rail table](averaged.csv) counts channels above threshold independently. One real request can stop the whole board. The rows below use 10 µF per rail and no steady demand. Each capacitor returns to its own socket center.

| Averaged circuit | Rails above threshold | Highest monitor equivalent |
|---|---:|---:|
| [Fitted values and SS34 curve](averaged/fitted.cir) | 6 | 77.0 mA |
| [C69 at 150 nF instead of 100 nF](averaged/slower_bus.cir) | 6 | 77.0 mA |
| [47 nF at U4 and U6](averaged/slow.cir) | 6 | 77.0 mA |
| [Both 47 nF parts and only 0.22 µF from bus to each negative reference](averaged/both.cir) | 5 | 71.7 mA |

The last case transfers the rest of each 10.22 µF local bypass to board ground. The small and low cases explore 0.22 µF alone and 0.022 µF with extended ramps. These changes could worsen switching noise. The reference case uses the simplified 0.38 V reservoir diode model from the [parent study](../README.md). The other averaged decks use the [SS34 curve estimate](../../j6_flyback/README.md).

The [TI switching results](ti.csv) check the first 2 ms near enable with 10 µF and no steady demand. The times sum all intervals above threshold, including separate pulses.

| Rail and deck | Shunt peak | Monitor equivalent | Time above threshold |
|---|---:|---:|---:|
| [-15 V, open](ti/u4_open.cir) | 64.7 mA | 62.6 mA | 439 µs |
| [-15 V, 47 nF](ti/u4_47n.cir) | 60.9 mA | 59.6 mA | 120 µs |
| [-12 V, open](ti/u6_open.cir) | 61.9 mA | 59.6 mA | 335 µs |
| [-12 V, 47 nF](ti/u6_47n.cir) | 58.3 mA | 56.6 mA | 118 µs |

At 2 µA into 47 nF the SS/TRK voltage needs about 23.5 ms to rise by 1 V. The switching windows cover the initial current spikes only. They do not establish final regulation. The models agree that the threshold can be crossed. They differ substantially on how long the crossing lasts.

## Seven output switches

[The trial circuit](averaged/time5.cir) inserts one MOSFET immediately before each shunt on +9 V, +12 V and all five negative rails. +9 V crosses the threshold with 5 mA of demand. Each gate has 220 kΩ to ground, 47 nF to the drain and 2.2 µF to the source. The ±12 V and -15 V switches each add 220 kΩ from gate to source to reduce gate voltage. The source connects to the regulator side. R200 through R209 and the overload thresholds retain their fitted values.

| Case with 10 µF per rail unless marked | Channels above threshold | Highest equivalent current |
|---|---:|---:|
| [No steady demand](averaged/tested0.cir) | 0 | 12.5 mA |
| [5 mA per rail](averaged/tested5.cir) | 0 | 17.5 mA |
| [5 mA, 12 µF, fast switch assumptions](averaged/testedfast.cir) | 0 | 24.9 mA |
| [20 mA per rail](averaged/tested20.cir) | 7 | 32.5 mA |
| [5 mA with initial gate charge](averaged/initial.cir) | 7 | 76.5 mA |
| [5 mA with only 2 nF gate-to-source capacitance](averaged/light.cir) | 5 | 42.5 mA |

At 5 mA, J6.3 reaches +3.135 V at 212.3 ms and J6.1 reaches -3.135 V at 407.7 ms. The difference is 195.4 ms. The initial-charge case starts the gate capacitors at the voltages specified in the deck. It tests sensitivity to stored charge without predicting a specific power-cycle interval.

The [higher-current stress case](averaged/n15_power.cir) draws 500 mA on -15 V alone with 10 µF on every rail. The shunt current times the switch drop peaks at 6.90 W. Its integral from 180 to 600 ms is 69 mJ, including steady conduction. This estimate excludes gate currents. The table counts crossings against the 25 mA setting even for this stress case. The stress calculation assumes no shutdown and gives no safe operating area or junction temperature guarantee.

### Estimated switch parts per board

| Part | Count | Unit price | Listed stock |
|---|---:|---:|---:|
| [AO3400A](https://jlcpcb.com/partdetail/AO3400A/C20917) | 5 | $0.0785 | 1,092,319 |
| [AO3401A](https://jlcpcb.com/partdetail/AO3401A/C15127) | 2 | $0.0793 | 1,369,154 |
| [0603WAF2203T5E](https://jlcpcb.com/partdetail/C22961) | 10 | $0.0016 | 737,202 |
| [CL10B473KB8NNNC](https://jlcpcb.com/partdetail/C1622) | 7 | $0.0057 | 1,281,328 |
| [CL10A225KO8NNNC](https://jlcpcb.com/partdetail/C23630) | 7 | $0.0062 | 2,155,392 |

The January 1, 2027 catalog snapshot gives $0.6504 for 31 fitted parts per board. Two boards use $1.3008 before losses. C23630 already appears on the board. The supplier would need to confirm allocation, losses, placement charges, four additional part types, feeder setup and qualification. No installed price or layout fit is established.

The [AO3400A](https://www.aosmd.com/res/datasheets/AO3400A.pdf) and [AO3401A](https://www.aosmd.com/res/datasheets/AO3401A.pdf) data sheets inform the approximate VDMOS models. The fast and late cases use the threshold extremes, 218 or 222 kΩ, 38 or 52 nF and 1.1 or 2.42 µF. The current gain, parasitics and effective capacitances are estimates. The calculations omit transistor heating, board coupling and fault energy from other supplies. The existing J6 flyback paths stay on the socket side of the switches.

## Smaller loads on the fitted board

For supplier qualification, two useful cases are 1 µF per rail with 5 mA demand and 470 nF per rail with 20 mA demand. Both stay below threshold in the sampled cases including 20% extra external capacitance. The largest monitor equivalents in the [ten-rail sensitivity cases](averaged.csv) are 16.65 and 22.11 mA respectively. The [TI cases](ti.csv) reach 13.44 and 23.02 mA respectively on the two higher negative rails.

The margin disappears in other cases. At 20 mA and 1.2 µF, [U4](ti/u4_corner.cir) reaches 1.131634 V. With a [smaller time step](ti/u4_corner_fine.cir) it reaches 1.131518 V. The calculated time above 1.1315 V changes from 2.78 to 0.59 µs. This is too close to resolve a hardware trip. At 25 mA and 564 nF, [the ten-rail model](averaged/small_25.cir) also has almost no margin on +12 V.

These are simulation cases, not load ratings. A student can connect more capacitance. The board can shut down in that situation. Keep the supplier's [unloaded startup, isolation, discharge and stop rules](../../../../output/pdf/Rev10-Bench-Test-Guide.pdf). Never connect a charged circuit or rewire a powered output.

## Reproduce the calculations

Use LTspice 26.2.1 with each .cir file in its own directory and the relative includes intact. For example, run `LTspice.exe -b fitted.cir` in averaged. The decks contain the nominal 5 V/A monitor response, 0.996016 V reference, 30 kHz pole and 1.1315 V comparator threshold. Subtract 0.996016 V from the monitor peak and divide by 5 V/A to obtain the equivalent input current. The nominal crossing is 27.0968 mA. The comparator, latch, actual monitor offset, thermal drift and converter shutdown are outside these calculations.

- The 29 [averaged decks](averaged/) copy the [Rev 10 startup model](../charging.py) with the [loss include](../../../lm76003/loss.inc), 19.338 V internal source, 35 mΩ source resistance, 100 mΩ and 1.5 µH cable, 27 °C, Gear and 1 µs maximum step. Each external capacitor has 20 mΩ series resistance. Loads draw the stated current times tanh of the rail magnitude divided by 0.5 V. The measurement starts at 180 ms and ends at 275, 600 or 900 ms as specified. Rail columns are monitor equivalents in mA. Times are seconds, dissipation is in watts and energy in joules.
- In averaged, one, two and four denote 1, 2.2 and 4.7 µF. The suffix gives demand in mA. The small_typ and small_fast cases use 470 and 564 nF at 20 mA. light_fast uses 1.2 µF at 5 mA. The _25 cases use 25 mA. The _fast and _25 load cases use half the internal capacitor values controlled by capfactor and a 3.2 ms LMR51420 ramp. The 20% increase applies to external capacitance only.
- The 16 [single-rail decks](ti/) require the private [TI LM76003_TRANS 1.10 library](https://www.ti.com/lit/zip/SNVMBF3A) installed per the [switching study](../../switching/README.md). Keep that library outside Git. The decks use MODE=0 and FASTSS=0 for startup. Node 0 is the negative converter reference. Node g is board ground. A 50 mΩ source ramps at 0.5 V/ms from 13 V for U4 or 10.8 V for U6. The initial output is +0.222 V relative to the return. The models use 27 °C, trapezoidal integration and a 50 ns maximum step, or 20 ns for fine. The two small diode emission coefficients in TI's model cause numerical cautions. All listed measurements finish.
- In ti, open and 47n denote SS/TRK configuration. The 1u cases have no load beyond 1 µF. The 20ma cases add 20 mA. The corner, small and light cases halve the internal capacitances and start with +0.070 V across the output. They use 1.2 µF at 20 mA, 564 nF at 20 mA and 1.2 µF at 5 mA respectively. Measurements span 100 µs to 2 ms. Columns pre and lo give average precharge from 200 to 300 µs and minimum signed output in volts. The amp, peak, over and ind columns give monitor volts, forward shunt amperes, seconds above threshold and peak inductor amperes.
