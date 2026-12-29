# Rev 6 | Theory of Operation

## Eight outputs from a 19 V adapter

Rev 6 targets 500 mA on each of eight outputs at the same time. The four positive voltages and the four negative voltages share one ground. The board accepts an isolated, regulated 19 V, 3.42 A adapter with a 5.5 × 2.5 mm center-positive plug.

![Component side of the Rev 6 prototype](../renders/rev6-3d-angle.png)

**Hold for engineering review.** The 19 V source has enough nominal power. The two unresolved limits are heat at sustained load and the current surge when power returns quickly. No continuous current rating or hardware measurements exist for this prototype.

At nominal voltage each polarity delivers 0.5 A × (15 + 12 + 5 + 3.3) V = 17.65 W. Together the loads draw 35.30 W. The [full-load model](../simulation/ltspice/full.cir) estimates 42.85 W at the jack. About 7.70 W heats the board.

Use the [schematic](../19v-8rail-rev6-schematic.pdf) for electrical connections and the [copper drawings](../renders/copper-layers.pdf) for physical paths. The KiCad view uses some approximate component bodies. The supplier must check the actual parts against the enclosure.

## The output socket and its return

With the component side up and J1 on the left, read J2 from the top down. Pin 9 is at the top. Ground is the fifth contact from either end.

| Pin | Rail | Target | Full model | Path to the socket |
|---|---|---|---|---|
| 9 | +15 V | 500 mA | +14.963 V | U3, U8, FB2 |
| 8 | +12 V | 500 mA | +11.980 V | U3, U8, U5 |
| 7 | +5 V | 500 mA | +5.031 V | U1, FB1, U11 |
| 6 | +3.3 V | 500 mA | +3.275 V | U1, U2 |
| 5 | GND | 2 A imbalance | 0 V reference | Board ground, TP4 |
| 4 | -3.3 V | 500 mA | -3.246 V | U7, FB4, F4, U13 |
| 3 | -5 V | 500 mA | -4.863 V | U7, FB4, F4 |
| 2 | -12 V | 500 mA | -11.965 V | U4, U6 |
| 1 | -15 V | 500 mA | -14.979 V | U4, FB3, F3 |

The [results table](../simulation/ltspice/results.csv) gives averages over 94 to 95 ms. Values refer to board ground. They exclude voltage drops in external wires.

### Why ground may carry 2 A

Conventional current leaves a positive pin, crosses its load and returns through J2.5. For a negative output, current leaves J2.5, crosses the load and enters the negative pin. Equal totals cancel at the ground contact. With just the four positive loads, 4 × 0.5 A = 2 A flows back through J2.5. A 35 mΩ return would drop 70 mV.

The supplier must verify the socket, mating contact, wire size, breadboard contacts and return temperature at the highest imbalance. Do not rely on balanced currents to protect a thin jumper. Never tie a rail to another supply or to USB VBUS.

## Input protection and startup

The adapter center contact feeds J1.1 and F1. J1.2 and J1.3 return to GND_IN. D2 clamps brief excursions across the fused input. R56 limits current into C61 and C70 until Q1 conducts. Q2 and U12 control the path to the main filter. Q3 helps discharge the gate of Q2.

![Discharged input current from full.cir](figures/first.png)

### Two different charging events

With the input discharged, R56 sees about 19 V across 10 Ω. The first estimate is 1.9 A. With 11 µF nominal, the RC time constant is 110 µs. The stored energy is 0.5 × 11 µF × (19 V)² = 1.99 mJ. The model gives a 1.86 A peak and 1.95 mJ in R56 over the first millisecond. The J1 and R56 traces nearly coincide.

R57 and R58 divide the input voltage. C73 and C80 slow the change in Q1 gate voltage. Their nominal time constant is (47 kΩ in parallel with 47 kΩ) × 200 nF = 4.7 ms. D16 limits gate stress. As Q1 turns on, it bypasses R56. The full operating current cannot flow continuously through a 10 Ω precharge resistor.

The [AO4421](https://www.aosmd.com/sites/default/files/res/datasheets/AO4421.pdf) channel replaces a continuously conducting series input diode. A 0.4 V diode at 2.3 A would dissipate about 0.92 W. At 40 mΩ Q1 dissipates about 0.21 W. Q2, F1 and U12 add separate losses. The board has no series D1 to heat-sink.

## U12 and the filtered bus

SW1 in OFF pulls SHDN low through R59. In ON, the internal pull-up charges C74. U12 can enable only when the voltage divider also permits it. **SW1 leaves J1, F1, D2, TP1 and the precharge circuit live.** Disconnect all sources before changing any wiring.

![Modeled current during startup and load application](figures/charge.png)

R52, R53 and R54 total 420.2 kΩ. At the nominal 1.2 V comparator threshold, the rising undervoltage setting is 1.2 V × 420.2 / 30.2 = 16.70 V. The rising overvoltage setting is 1.2 V × 420.2 / 22 = 22.92 V. Pin leakage, reference tolerance and resistor error shift both limits.

R55 sets a nominal limit of 18 / 6.04 = 2.98 A. With MODE open the [TPS26630](https://www.ti.com/lit/ds/symlink/tps2663.pdf) latches after a sustained overload. The model limits forward current but omits latch timing and internal thermal protection. An engineer must identify and correct a fault before resetting it.

At 2 µA into C69 (100 nF), the internal ramp rises at 20 V/s. A gain of 25 gives 0.5 V/ms at the output. Charging the main bus to 19 V takes about 38 ms after enable. L6, C52 through C54 and L5 filter switching current. L5 carries both supply and return. Measure TP1 relative to TP2 and TP3 relative to TP4. The winding between TP2 and TP4 has finite resistance.

## Why a brief interruption matters

A fully discharged input gives R56 time to work. If the adapter drops out under load, C70 can lose charge while Q1 remains on. Current can then bypass R56 when power returns. SW1 operates downstream. It cannot interrupt this path.

| LTspice input study | Cases | Peak at J1 | Peak at fused node |
|---|---|---|---|
| [Cold insertion](../simulation/ltspice/cold.csv) | 32 | 2.35 A | 22.19 V |
| [Interrupted supply](../simulation/ltspice/interruption.csv) | 14 | 19.06 A | 22.51 V |
| [Forced residual gate voltage](../simulation/ltspice/residual.csv) | 32 | 80.86 A | 29.44 V |

The interrupted supply model opens the adapter path at 20 ms with a 2.3 A load that falls away near undervoltage cutoff. A 50 ms gap and 0.3 µH lead produced the largest return current. The last row deliberately imposes 9 V on the gate capacitors with an empty reservoir on the board. That artificial state tests sensitivity. Whether the circuit can reach it remains unknown. The maxima in each column need not occur together.

### What each part can protect

The [XKB jack](https://jlcpcb.com/partdetail/XkbConnectivity-DC_005_5A_25/C381115) has a 5 A catalog rating. That gives no contact-bounce or hot-plug guarantee. D2 is an SMBJ22CA with 22 V standoff. Its specified 35.5 V clamp at 16.9 A applies to a defined surge waveform. D2 limits voltage and does not carry the capacitor charging current in series. The forced case drew up to 11.46 A in the approximate TVS model.

U12 limits the downstream load. It cannot limit a pulse into C61 and C70 ahead of it. F1 is a resettable thermal fuse with a 3 A hold current at its reference conditions. Neither a fast pulse nor a sustained overload from a current-limited adapter guarantees a trip.

**Release condition.** Require an upstream current limiter that resets on supply loss or a revised bypass circuit with verified restart control. The supplier must qualify interrupted power, plug bounce, precharge failure, reverse input and adapter foldback. Keep the plug captive and deenergized during mating. A captive plug alone cannot prevent brownouts.

## Positive rails and the two buck converters

U1 and U3 are [TPS54302](https://www.ti.com/lit/ds/symlink/tps54302.pdf) synchronous buck regulators. A buck converter connects the input to its inductor for part of each switching cycle. The inductor carries current through the rest of the cycle. The 19 V bus leaves enough nominal headroom to produce +15 V directly. The board needs no boost converter.

| Supply path | Nominal divider | Calculated setpoint |
|---|---|---|
| U1 through L1 | R1 75 kΩ, R2 10 kΩ | 0.596 × (1 + 75 / 10) = 5.066 V |
| U3 through L2 | R3 243 kΩ, R4 10 kΩ | 0.596 × (1 + 243 / 10) = 15.079 V |

The feedback resistors sense the output before some series losses. C17 couples changes in the +15 V supply to the feedback node. The supplier must measure control-loop margin, output ripple and transient recovery with the actual capacitance under bias. In particular, R3 and C17 require review against the regulator's recommended feedback network.

### Shared current paths

U1 feeds +5 V through FB1 and U11. U2 draws from the same converter before that output switch to produce +3.3 V. A fault on +3.3 V may leave U11 unaware of the excess current. U2 alone can dissipate (5.066 V minus 3.3 V) × 0.5 A = 0.88 W.

U3 feeds both high positive rails through U8. At 500 mA per output U8 must pass about 1 A plus bias, indicator and preload current. R19 is 100 kΩ. The [TPS25921A](https://www.ti.com/lit/ds/symlink/tps25921a.pdf) requires margin for current-limit spread and charging the downstream capacitors. LED8 reports U8 faults only.

The [TPS7A4701](https://www.ti.com/lit/ds/symlink/tps7a47.pdf) at U5 senses +12 V at pin 3. Grounding pins 5, 6, 9 and 11 adds 6.4, 3.2, 0.8 and 0.2 V to the 1.4 V base. The result is 12 V. At 0.5 A the roughly 3 V drop dissipates about 1.5 W. Confirm the exposed-pad joint and copper temperature.

## Negative rails and local ground

U4 and U7 use [TPS54560](https://www.ti.com/lit/ds/symlink/tps54560.pdf) regulators in an inverting connection. Their local ground pins ride below the board return. L3 and L4 discharge through D4 and D7 to sustain the negative reservoirs. The local voltage that U4 sees is the bus voltage plus the magnitude of the negative output.

For example, a 19.95 V bus and -15 V reservoir place about 34.95 V across the U4 supply pins before ringing. U4 and U7 have separate negative exposed pads. A common conductive heat sink without electrical isolation could short two rails. The supplier must use differential probes and maintain protective earth.

| Output | Regulation and path | Main constraint |
|---|---|---|
| -15 V | U4 through FB3 and F3 | Shares U4 with U6 |
| -12 V | U6 from -15V_PRE | Roughly 1.5 W pass loss |
| -5 V | U7 through FB4 and F4 | Both low negative loads use F4 |
| -3.3 V | U13 from -5V_OUT | Roughly 0.8 W pass loss |

### Setting the two negative linear regulators

The [TPS7A3301](https://www.ti.com/lit/ds/symlink/tps7a33.pdf) uses a nominal -1.175 V reference. At U6 the upper resistance is R63 + R64 = 92 kΩ. With R65 at 10 kΩ the setpoint is -1.175 × (1 + 92 / 10) = -11.985 V. U13 uses R60 and R61 to produce -1.175 × (1 + 17.8 / 10) = -3.2665 V. This is about 1% below the nominal magnitude before load and tolerance. Verify whether that error fits the load's limits.

F4 carries approximately 1 A at full paired load. The higher-resistance model gives -4.813 V at pin 3. The supplier must check F4 hold current at temperature, bead losses and the voltage at the actual load. F3 and F4 provide no independent current limit for each of the four negative pins.

## Startup and simultaneous loading

![LTspice bus and all eight signed rail voltages](figures/rise.png)

The [full.cir trace samples](../simulation/ltspice/full-traces.csv) show the rails starting at different times. The low positive rail appears before the high positive rail. The negative converters also start at different times. A connected circuit may draw current through its protection diodes during the interval. Verify this behavior before powering a circuit that needs both polarities together.

### What the model exercises

Eight current loads rise from zero to 500 mA each between 65 and 66 ms. The source falls from 19 V to 18.05 V at 80 ms and recovers at 85 ms. The bus reaches a minimum of 17.39 V during the dip. The full-load case estimates 2.293 A at the jack over the final millisecond. The initial rise peaks near 2.91 A after the first millisecond.

The largest modeled inductor currents during 65 to 95 ms are 1.48 A in L1, 1.37 A in L2, 2.84 A in L3 and 1.78 A in L4. The input and output currents of an inverter differ. L3 must supply the negative load and replenish stored energy while current flows through the switching stage.

The [study notes](../simulation/ltspice/README.md) describe the assumptions. These estimates omit important switching, thermal and layout effects. A flat simulated linear-regulator trace does not establish a noise floor or stability margin.

## Power and temperature estimates

The supplier needs to remove about 7.7 W at the simultaneous target, with more heat likely under adverse conditions. The four linear regulators alone account for roughly 4.7 W. Larger copper areas spread heat across the board. A closed plastic case restricts how quickly that heat can escape.

| Case | Jack W | Load W | Loss W | Open °C | Closed °C | Lid °C | Base °C |
|---|---|---|---|---|---|---|---|
| Base | 15.38 | 13.68 | 1.70 | 36 | 44 | 29 | 39 |
| Analog | 16.43 | 14.98 | 1.46 | 34 | 41 | 29 | 37 |
| Digital | 17.44 | 15.58 | 1.86 | 37 | 46 | 30 | 40 |
| Positive only | 20.99 | 17.62 | 3.37 | 47 | 62 | 33 | 52 |
| Negative only | 21.96 | 17.53 | 4.43 | 54 | 74 | 36 | 60 |
| All eight | 42.85 | 35.15 | 7.70 | 75 | 110 | 44 | 87 |
| Higher losses | 43.83 | 35.13 | 8.71 | 82 | 121 | 47 | 95 |

Load power is the power at J2. Open and closed temperatures are estimated board averages. Lid and base refer to the exterior of the [Hammond 1591XXSSBK](https://www.hammfg.com/files/parts/pdf/1591XXSSBK.pdf) at 25 °C ambient. The Base, Analog and Digital profiles leave -3.3 V without an external load.

### How to read the temperature table

The [reference thermal calculation](../../rev5/manual/Theory-of-Operation.md#p74) suggests temperature rises of 6.5, 11, 2.5 and 8 °C/W for the open board, enclosed board, lid and underside respectively. Applying those slopes to Rev 6 gives 25 °C + 7.70 W × 11 °C/W = 110 °C inside. This extrapolation is a warning. Regulators may shut down or parts may fail before equilibrium. The lid alone can miss a much hotter underside.

**Exclude the sealed case at full load.** For an illustrative 60 °C board average at 25 °C ambient and 8.71 W loss, the cooling system needs about 4 °C/W or less. Require a supplier-designed ventilated enclosure with guarded airflow and shutdown on cooling failure. Compare a metal enclosure with insulated thermal interfaces. Qualify junctions, connector temperatures and accessible surfaces separately.

## Rev B tester and the eighth output

**Never plug Rev B directly into Rev 6.** The two sense positions that correspond to ground on the tester meet -3.3 V and +5 V on this supply. Only J2.5 provides a return. The supplier must check all thirteen tester contacts with both boards disconnected from power.

| Rev 6 | Rev B destination | Purpose |
|---|---|---|
| J2.1, .2, .3 | P2.1, .2, .3 | -15, -12 and -5 V |
| J2.4 | Insulated breakout | -3.3 V, absent on Rev B |
| J2.5 | P2.4 and P2.7 | Separate sense leads to TST6 and TST3 |
| J2.5 | P3.1 through P3.4 | Common return to TST10 |
| J2.6, .7 | P2.5, .6 | +3.3 and +5 V |
| J2.8, .9 | P2.8, .9 | +12 and +15 V |

The two sense leads start at the cable side of J2.5. Their readings include the shared socket contact drop. A broken P3 return can leave the unloaded meter readings plausible. The supplier must prove the current path separately.

### Load profiles

The [tester model](../simulation/ltspice/tester.inc) preserves eleven switches and separate sense nodes. Base uses S6, S4, S7, S3, S9, S1 and S10. Analog uses S3, S9, S1, S10, S2 and S11. Digital uses the Base set plus S5 and S8. The supplier must verify the [resistor combinations](../../rev5_tester_revB/verification/load-sets.csv), masks, guards and switch positions. Never close all eleven switches.

The full test requires eight independent load channels with verified polarity and isolation. For -3.3 V the load draws conventional current from J2.5 toward J2.4. A 6.6 Ω load at 3.3 V would draw 0.5 A and dissipate 1.65 W. A regulated electronic load can maintain the exact current as the voltage changes. The supplier provides the fixture, safe dissipation and return wiring.

## Supplier tests

The integrator owns assembly, inspection, commissioning and test. Full-load operation must wait for an approved surge remedy, cooling design and staged test plan. Use isolated, current-limited low-voltage equipment. No live mains work, blind shorts or powered rewiring.

### Before every connection change

Turn SW1 and the tester switches off, deenergize the source, unplug J1 and disconnect USB and all other supplies. With a DC meter, verify TP1, C70 and the switched input relative to TP2. Verify TP3, C64 and every rail relative to TP4. Wait until every magnitude falls below 0.5 V and the load bank cools. Never discharge a capacitor by shorting it.

### Inspection and first power

1. Compare the [BOM](../jlcpcb/19v-8rail-rev6-jlcpcb-bom.csv), [assembly drawing](../renders/assembly-locator.pdf) and bare-board net test. Inspect J1 slots, polarity, all pad 1 marks, exposed pads and solder voids. Confirm isolation of the negative tabs and the enclosure.

2. Verify both switch states and all return paths with power disconnected. With SW1 off and no loads, connect an isolated bench source at zero volts and a 0.10 A limit. Raise it gradually toward 19 V. Stop for sustained limiting, unexpected output or heating. Discharge before changing the fixture.

3. Under an approved current budget, capture no-load startup, shutdown and faults. Compare TP5 and TP6 to distinguish U3 regulation from U8 limiting. Check each rail against TP4 and at the load. The supplier must measure inrush, ring frequency, undervoltage behavior and recovery with the actual adapter.

4. Test one load at a time, then shared pairs and the two 2 A return cases. Check each linear regulator's headroom at the ripple valley. Use protected electronic overloads. Record short-duration and sustained results separately. Repeat at specified line and ambient extremes only after lower stresses pass.

**Stop** for incorrect polarity, unstable output, unexpected latch, odor, rising temperature without stabilization, any supply component reaching 80 °C or any connector or accessible enclosure surface reaching 50 °C. Apply lower manufacturer limits first. These provisional stops do not establish safe touch or junction temperatures. Use the [supplier record](../verification/supplier-test-record.md).

## Parts, models and release conditions

### Input components

The [XKB DC-005-5A-2.5](https://jlcpcb.com/partdetail/C381115) drawing calls for three 1.0 × 3.5 mm slots. It shows a 2.5 mm pin, a 5.5 mm mating barrel, a 2.6 mm plug bore and 9 mm insertion. Check a sample of the specified nominal 5.5 × 2.5 mm adapter for contact pressure and engagement through the finished panel. Require written confirmation of the DC and surge ratings.

R56 is [Yageo SR1206JR-7W10RL](https://jlcpcb.com/partdetail/C874067), 10 Ω ±5%. The discharged sweep gives maxima of 48.44 W and 2.61 mJ. Compare the complete pulse with the SR series data sheet, figure 7-2 for J tolerance, and the repetitive limits. The equivalent rectangular duration of a 2.61 mJ pulse at 48.44 W is about 54 µs. That ratio alone cannot qualify the pulse shape, rapid retries or an open Q1.

Check the [D2 waveform rating](https://jlcpcb.com/partdetail/C8833), Q1 safe operating area and [Q2 pinout](https://datasheet.lcsc.com/datasheet/pdf/ad1bd68b3f8048f268e5414db3c76d0e.pdf). Q2 pads 1 through 3 are source, 4 is gate and 5 through 8 are drain. Verify gate timing, body-diode current, reverse feed and fault energy. Confirm F1 and F4 hold-current derating at measured temperatures.

### What the fabrication package covers

The [design checks](../verification/release-checks.txt) cover the board, parts, placements and archive. Some schematic symbols use passive pins. Electrical rules cannot verify their function, thermal performance or safe operation. The supplier must inspect solder mask, paste apertures, via fill, copper thickness, feedback routing, switching loops and the narrowest current paths. Confirm effective ceramic capacitance at bias and inductor saturation at temperature.

The [supplier scope](../README.md#supplier-scope) includes a finished enclosure, hardware, adapter, leads and test results. The [board model](../19v-8rail-rev6-board.step) excludes those items. No quote, stock reservation, production approval or physical qualification accompanies this review package.
