# Rev 10 input current at ten simultaneous 500 mA loads

The REV10 circuit uses the same parts and protection settings as REV8. The electrical results here come from REV8. The saved decks do not include six-layer board parasitics.

Use the [Mean Well GST90A19-P1M](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF) with its native center-positive plug and a grounded US cord. At 19 V DC the adapter rating is 4.74 A, 90 W. The board’s main current limit remains 3.36 A nominal. U12 and the individual rail protections set their own limits.

The [LTspice traces](../../rev8/verification/low-line.pdf) compare two input limits. With a 2.680 A input clamp, the converters need more current than the input path can deliver. Their input capacitors discharge. As the bus falls, the converters draw still more current to maintain output power. The +15 V, +12 V and +9 V stages lose regulation.

Rev 10 fits **R55 = 5.36 kΩ, 1%**, [UNI-ROYAL 0603WAF5361T5E, JLCPCB C25973](https://jlcpcb.com/partdetail/C25973). The footprint is 0603. Pad 1 runs directly to U12 pin 10 on U12_ILM. Pad 2 returns to GND_IN. R55 sets the overall input limit. SW2 and the ten shunts set the individual output thresholds independently. See the [schematic](../../../rev10/19v-10rail-rev10-schematic.pdf), [board](../../../rev10/kicad/19v-10rail-rev10.kicad_pcb), [BOM](../../../rev10/jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) and [placement](../../../rev10/jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv).

## Full load across the specified plug voltage range

Mean Well specifies a ±4% DC voltage tolerance at the plug. Each of the three runs below places 500 mA on every rail. The final J1 averages round to the two endpoints and nominal voltage. U12 has a nominal limit of 3.358 A in all three runs.

| Rev 8 deck | Loaded J1 | Jack current | Input power | Minimum TP3 | U12 steady margin |
|---|---:|---:|---:|---:|---:|
| plugmin.cir | 18.24 V | 2.614 A | 47.678 W | 17.89 V | 0.748 A |
| plugtyp.cir | 19.00 V | 2.505 A | 47.604 W | 18.67 V | 0.857 A |
| plugmax.cir | 19.76 V | 2.406 A | 47.539 W | 19.44 V | 0.957 A |

At 19 V the board uses about 53% of the adapter’s rated current. The adapter has 2.24 A of unused capacity at that point. The smaller margin through U12 governs additional main-path demand. The [model](../../../rev10/simulation/ltspice/README.md) adjusts the source before the lead to obtain the stated voltage after the lead under load. No adapter measurements are available.

The [converter calculations](../../../rev10/verification/inductor-review.md) cover the four 30 mΩ and six 45 mΩ windings, ripple and the limits of the averaged model.

## How much current the input path needs

At nominal voltage, ten 500 mA loads request 44.3 W. The modeled loads draw 43.864 W at the actual simulated socket voltages. In stress.cir the jack supplies 47.774 W at 17.405 V, about 2.745 A. The auxiliary path draws about 4 mA upstream of U12. U12 carries 2.741 A. The unrounded difference between 2.963126 A and 2.740697 A leaves about 222 mA.

| Rev 10 LTspice case | Before cable | U12 limit | U12 mean | Minimum TP3 | Result at 500 mA per rail |
|---|---:|---:|---:|---:|---|
| control.cir, comparison only | 18.05 V | 2.680 A | Clamped | 11.28 V | Three rails fail |
| full.cir | 19 V with dip | 3.358 A | 2.549 A | 17.33 V | Ten pass |
| lowline.cir | 18.05 V | 3.358 A | 2.741 A | 17.04 V | Ten pass |
| stress.cir | 18.05 V | 2.963 A | 2.741 A | 17.04 V | Ten pass |
| loss.cir | 18.05 V | 2.963 A | 2.846 A | 16.94 V | Ten pass |
| dip.cir | 19 V with dip | 2.963 A | 2.685 A | 16.94 V | Ten pass, brief limiting on recovery |
| upper.cir | 19.95 V | 3.769 A | 2.419 A | 19.30 V | Ten pass |

The [line table](../../../rev10/simulation/ltspice/line-checks.csv) uses 274 to 275 ms means and 250 to 275 ms minima relative to TP4. The [rail table](../../../rev10/simulation/ltspice/rail-checks.csv) compares both extremes against ±5% of each nominal magnitude over the load and line transitions. The largest error among the fitted full-load cases is 2.906% on -5 V during full.cir. These are averaged model predictions. A real switching waveform can exceed those bounds.

These cases explore independent stresses outside the plug test conditions. In positive.cir, the five positive rails each supply 500 mA while the negative outputs have no external load. The unloaded J6.1 reaches -3.3689 V relative to TP4, 2.09% beyond nominal. At 500 mA on each negative rail in negative.cir, J6.1 reaches -3.2313 V at its least negative. See the [U13 divider study](../../../rev10/simulation/ltspice/asymmetry/README.md) for the two current directions, return drops and tolerance cases. Check both polarities on pages 7, 11 and 12 of the test guide.

The low-line source is 18.05 V **before** the 0.20 Ω round-trip cable and the modeled source resistance. The three steady low-line runs and the control use half the selected ceramic capacitance. Loss and dip also use 53 mΩ for U12 and add 1.5 W of bus demand. The steady loss run leaves 117 mA of U12 margin. Minimum bus voltage exceeds the +15.071 V reservoir target by 1.87 V. An ideal buck would need about 89% duty. Check actual switch drops, timing and ripple valleys against the [LMR51420 data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf).

## Current setting and protection checks

[TI's TPS2663 data sheet](https://www.ti.com/lit/ds/symlink/tps2663.pdf), equation 5, gives the nominal limit in amperes as 18 divided by R55 in kΩ. The data sheet lists several test resistances and does not specify a separate production interval for 5.36 kΩ. The following calculations deliberately vary the device response by ±10% and the total resistance by ±2%. The latter allows for the initial 1% [resistor tolerance and temperature drift](https://www.lcsc.com/product-detail/C25973.html). These are engineering assumptions.

| Condition | Calculation | Limit |
|---|---|---:|
| Low | 18 × 0.90 / (5.36 × 1.02) | 2.963 A |
| Nominal | 18 / 5.36 | 3.358 A |
| High | 18 × 1.10 / (5.36 × 0.98) | 3.769 A |

The control retains the 6.04 kΩ reference and forces the original 2.680 A clamp. Holding the clamp at 2.680 A still causes collapse. The fitted solution depends on the higher physical limit. Verify it on hardware. Do not use the comparison case as a powered test instruction.

- U12 pin 11 is open. TI specifies active current limiting followed by latch-off for TPS26630 in this configuration. The modeled path omits the timer. During recovery, current stays at or above 99.9% of the assumed clamp for 0.407 ms in full.cir and 1.577 ms in dip.cir. TI gives a minimum limiting interval of 129 ms. The source model uses 4.74 A for reservoir recharge. That ceiling does not predict the overload threshold or restart behavior of the actual adapter.
- The 3.769 A high-limit assumption is below the 4.74 A adapter rating. In upper.cir, modeled peak startup current through U12 is 3.769 A and energy is about 182 mJ. The fast-trip threshold is about twice the programmed limit. Check startup pulses, reverse blocking, clamps and safe operating area. Faults between J1 and U12 can bypass the electronic limit. Mean Well specifies automatic retry during overload. Never depend on the adapter to protect the board or clear F1.
- [TDK rates L5](https://product.tdk.com/en/system/files/dam/doc/product/emc/emc/cmf_cmc/catalog/cmf_commercial_power_acm7060_en.pdf) at 4 A. [Littelfuse specifies](https://www.littelfuse.com/assetdocs/fuse-451-and-453-datasheet?assetguid=533cd5cc-956c-4243-867f-6ab5a62f6ba1) 25% continuous derating for F1 before temperature correction. That gives 3.0 A at the reference condition. The 2.850 A steady jack load in loss.cir leaves only 150 mA before thermal correction. Verify the fuse ambient, RMS current and pulse duty. A current-limited adapter may never clear F1.
- Loss.cir predicts 49.530 W into J1 and 43.864 W out, leaving 5.666 W, including about 0.429 W in U12. The [separate Python model](../../../rev10/simulation/thermal/README.md) projects a front peak of 65.2 °C at 30 °C ambient if that loss persists without shutdown. With TI's data sheet losses at U4 and U6, the [estimate](../simulation/thermal/converter_loss/README.md) rises to 68.7 °C. Those added losses would draw about 56 mA more. The U12 margin would fall from 222 to about 166 mA in stress.cir and from 117 to about 61 mA in loss.cir. The 150 mA of F1 margin would fall to about 94 mA. Electrical regulation alone cannot establish sustainable operation. Do not reproduce the extra-loss stress case on hardware. Follow the guide for guarded measurements at approved loads. The averaged models omit switching noise.
- The [ten-channel monitor runs](../../../rev10/simulation/ltspice/monitor-checks.csv) show zero TRIP at 500 mA each. The smallest nominal comparator margin is 203 mV. Under the [adverse assumptions](../../../rev10/simulation/ltspice/README.md) it falls to 45.6 mV, about 9 mA of extra indicated load. Verify shunt pickup, negative local references, resistor drift and peak noise on each board.

## Bench confirmation

Use the [unit record](../output/pdf/Rev10-Bench-Test-Guide.pdf) and its isolation, discharge and stop rules. The factory verifies R55 and completes pages 1, 2 and 25 before page 3, using a bench source only. The owner checks startup and recovery on pages 6 and 7, records simultaneous loads on page 13, verifies the 500 mA protection setting on page 18 and evaluates thermal stability on page 21. Use page 22 for the paired adapter and page 23 for the final decision. Run the lower steps first. The simulation applies load after startup. Starting with a preconnected load remains a separate qualification condition on page 27. The [startup runs](document-verification.md#finding-4-starting-with-loads-connected) stall with a constant 500 mA on all ten rails and U12 at 2.963 A. No continuous rating applies until both supplies pass the approved limits.
