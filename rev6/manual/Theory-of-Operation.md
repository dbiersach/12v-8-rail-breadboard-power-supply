# Rev 6 | Theory of Operation

## Eight outputs from a 19 V adapter

Rev 6 targets 500 mA on each of eight outputs at the same time. The four positive voltages and the four negative voltages share one ground. The board accepts an isolated, regulated 19 V, 3.42 A adapter with a 5.5 × 2.5 mm center-positive plug.

![Component side of the Rev 6 prototype](../renders/rev6-3d-angle.png)

**Hold for engineering review.** The 19 V source has enough nominal power. A damped input filter limits reconnection current in the model. The supplier must measure the actual current and verify temperatures in open air before release. No continuous current rating or hardware measurements exist for this prototype.

At nominal voltage each polarity delivers 0.5 A × (15 + 12 + 5 + 3.3) V = 17.65 W. Together the loads draw 35.30 W. The [full-load model](../simulation/ltspice/full.cir) estimates 43.11 W at the jack. About 7.96 W heats the board.

Use the [schematic](../19v-8rail-rev6-schematic.pdf) for electrical connections and the [copper drawings](../renders/copper-layers.pdf) for physical paths. The KiCad view uses some approximate component bodies. The supplier must check the actual parts against the plug and insulated supports.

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

The adapter center contact feeds J1.1 and F1. J1.2 and J1.3 return to GND_IN. D2 clamps brief voltage excursions across the fused input. L7 and R56 connect that node to SYS_IN. Q2 and U12 control the path to the main filter. Q3 helps discharge the gate of Q2.

![Current into the discharged input in full.cir](figures/first.png)

### Two paths for the first few microseconds

Current in L7 cannot change instantly. A 19 V difference across 10 µH initially changes inductor current at about 1.9 A/µs. The parallel 10 Ω resistor R56 damps ringing and conducts while L7 current builds. The small dip below zero in R56 current means the voltage across L7 briefly reverses.

C61 provides a short, local path from U12 IN_SYS to GND_IN. R57 stays in series with the larger C70, even if the adapter disconnects and returns immediately. For a 19 V step, 19 V / 10 Ω gives a first estimate of 1.9 A into an empty C70. The nominal time constant is 10 Ω × 10 µF = 100 µs. The jack also supplies C61 and the other input paths.

In [full.cir](../simulation/ltspice/full.cir), the jack current peaks at 2.54 A in the first millisecond. R56 absorbs 0.024 mJ and R57 absorbs 1.78 mJ. Once C70 charges, its branch carries no steady DC load. L7 carries nearly all the operating current. No gate timer has to reset before the next connection.

## U12 and the filtered bus

SW1 in OFF pulls SHDN low through R59. In ON, the internal pull-up charges C74. U12 can enable only when the voltage divider also permits it. **SW1 leaves J1, F1, D2, TP1 and the input filter live.** Disconnect all sources before changing any wiring.

![Modeled current during startup and load application](figures/charge.png)

R52, R53 and R54 total 420.2 kΩ. At the nominal 1.2 V comparator threshold, the rising undervoltage setting is 1.2 V × 420.2 / 30.2 = 16.70 V. The rising overvoltage setting is 1.2 V × 420.2 / 22 = 22.92 V. Pin leakage, reference tolerance and resistor error shift both limits.

R55 sets a nominal limit of 18 / 6.04 = 2.98 A. With MODE open the [TPS26630](https://www.ti.com/lit/ds/symlink/tps2663.pdf) latches after a sustained overload. The model limits forward current but omits latch timing and internal thermal protection. An engineer must identify and correct a fault before resetting it.

At 2 µA into C69 (100 nF), the internal ramp rises at 20 V/s. A gain of 25 gives 0.5 V/ms at the output. Charging the main bus to 19 V takes about 38 ms after enable. L6, C52 through C54 and L5 filter switching current. L5 carries both supply and return. Measure TP1 relative to TP2 and TP3 relative to TP4. The winding between TP2 and TP4 has finite resistance.

## Current when power returns

A gate-controlled bypass can remain on while the input capacitor discharges. When the source returns, the capacitor can draw a large pulse through the still-conducting switch. Rev 6 uses L7, R56 and R57 to keep the charging path damped throughout the interruption.

![Matched LTspice comparison at the jack](figures/reconnect.png)

The [comparison](../simulation/ltspice/comparison/reconnect.csv) uses a 19.95 V adapter, a 0.3 µH cable, a 2.3 A running load with undervoltage cutoff and a 50 ms interruption. With the same 50 ns maximum time step, the peak falls from 18.97 A to 2.79 A. That is an 85% reduction. The negative portion of the reference trace represents current back toward the source in the cable model.

| LTspice study | Cases | Peak at J1 | Peak at SYS_IN |
|---|---|---|---|
| [Interrupted supply](../simulation/ltspice/interruption.csv) | 14 | 2.79 A | 19.79 V |
| [Cold insertion](../simulation/ltspice/cold.csv) | 64 | 3.32 A | 23.95 V |
| [9 V residual charge](../simulation/ltspice/residual.csv) | 64 | 1.82 A | 22.15 V |
| [Repeated contact bounce](../simulation/ltspice/bounce.csv) | 24 | 3.45 A | 20.03 V |
| [Fast return at 2.98 A load](../simulation/ltspice/fast.csv) | 12 | 3.56 A | 20.03 V |

The last two tests stress the input while the load and supply change quickly. The adapter reservoir can briefly deliver more than the 3.42 A continuous rating. These peaks depend on cable impedance, the adapter and the contacts. They do not establish a hardware maximum or permission for live mating.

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

Eight current loads rise from zero to 500 mA each between 65 and 66 ms. The source falls from 19 V to 18.05 V at 80 ms and recovers at 85 ms. The bus reaches a minimum of 17.27 V during the dip. The full-load case estimates 2.307 A at the jack over the final millisecond. The initial rise peaks near 2.91 A after the first millisecond.

The largest modeled inductor currents during 65 to 95 ms are 1.48 A in L1, 1.36 A in L2, 2.85 A in L3 and 1.79 A in L4. The input and output currents of an inverter differ. L3 must supply the negative load and replenish stored energy while current flows through the switching stage.

The [study notes](../simulation/ltspice/README.md) describe the assumptions. These estimates omit important switching, thermal and layout effects. A flat simulated linear-regulator trace does not establish a noise floor or stability margin.

## Power and temperature in open air

The [full-load study](../simulation/ltspice/results.csv) gives about 7.96 W of board loss. The four linear regulators account for roughly 4.7 W. L7 adds about 0.35 W at 2.3 A with 67 mΩ winding resistance. The temperature of the winding can exceed the board average.

| Load | Jack W | Socket W | Loss W | Open air °C |
|---|---|---|---|---|
| Base | 15.41 | 13.68 | 1.73 | 36.3 |
| Analog | 16.47 | 14.98 | 1.49 | 34.7 |
| Digital | 17.48 | 15.58 | 1.90 | 37.4 |
| Positive only | 21.05 | 17.62 | 3.43 | 47.3 |
| Negative only | 22.02 | 17.53 | 4.49 | 54.2 |
| All eight | 43.11 | 35.15 | 7.96 | 76.8 |
| Higher losses | 44.13 | 35.13 | 9.01 | 83.5 |

The Base, Analog and Digital profiles leave -3.3 V without an external load. Each voltage in the single-polarity and eight-output tests carries 500 mA when selected. Power columns round independently.

### Why the full-load target needs a thermal test

The [reference thermal calculation](../../rev5/manual/Theory-of-Operation.md#p74) suggests an average rise of 6.5 °C/W for a board in still air. At 25 °C ambient, 25 °C + 7.96 W × 6.5 °C/W gives about 77 °C. The estimate assumes similar mounting and airflow. It cannot predict a junction, connector or winding temperature.

**Hold sustained full-load operation.** The higher-loss estimate already exceeds the provisional 80 °C component stop. The supplier must check hot spots and the temperature dependence of F1 and F4 before increasing load. Keep both faces clear on insulated supports. For a 60 °C board average at 25 °C ambient and 9.01 W loss, the cooling path needs about 3.9 °C/W or less. Evaluate guarded airflow and shutdown on airflow loss if natural convection is insufficient.

A 0.4 V series diode at 2.3 A would dissipate 0.92 W. The input path avoids that series D1 loss. Check Q2, U12 and L7 separately because each conducts the full input current.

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

The integrator owns assembly, inspection, commissioning and test. Full-load operation must wait for the supplier verifies the input filter and approves a staged thermal test plan. Use isolated, current-limited low-voltage equipment. No live mains work, blind shorts or powered rewiring.

### Before every connection change

Turn SW1 and the tester switches off, deenergize the source, unplug J1 and disconnect USB and all other supplies. With a DC meter, verify TP1, C61, C70 and the switched input relative to TP2. Verify TP3, C64 and every rail relative to TP4. Wait until every magnitude falls below 0.5 V and the load bank cools. Never discharge a capacitor by shorting it.

### Inspection and first power

1. Compare the [BOM](../jlcpcb/19v-8rail-rev6-jlcpcb-bom.csv), [assembly drawing](../renders/assembly-locator.pdf) and bare-board net test. Inspect J1 slots, polarity, all pad 1 marks, exposed pads and solder voids. Confirm isolation of the negative thermal pads from the supports.

2. Verify both switch states and all return paths with power disconnected. With SW1 off and no loads, connect an isolated bench source at zero volts and a 0.10 A limit. Raise it gradually toward 19 V. Stop for sustained limiting, unexpected output or heating. Discharge before changing the fixture.

3. Under an approved current budget, capture no-load startup, shutdown and faults. Compare TP5 and TP6 to distinguish U3 regulation from U8 limiting. Check each rail against TP4 and at the load. The supplier must measure inrush, ring frequency, undervoltage behavior and recovery with the actual adapter.

4. Test one load at a time, then shared pairs and the two 2 A return cases. Check each linear regulator's headroom at the ripple valley. Use protected electronic overloads. Record short-duration and sustained results separately. Repeat at specified line and ambient extremes only after lower stresses pass.

**Stop** for incorrect polarity, unstable output, unexpected latch, odor, rising temperature without stabilization, any supply component reaching 80 °C or any connector or accessible surface reaching 50 °C. Apply lower manufacturer limits first. These provisional stops do not establish safe touch or junction temperatures. Use the [supplier record](../verification/supplier-test-record.md).

## Parts, models and release conditions

### Input components

The [XKB DC-005-5A-2.5](https://jlcpcb.com/partdetail/C381115) drawing calls for three 1.0 × 3.5 mm slots. It shows a 2.5 mm pin, a 5.5 mm mating barrel, a 2.6 mm plug bore and 9 mm insertion. Check a sample of the specified nominal 5.5 × 2.5 mm adapter for contact pressure and engagement at the installed jack. Require written confirmation of the DC and surge ratings.

[L7](https://jlcpcb.com/partdetail/C132141) is a Sunlord MWSA0603S-100MT. Check inductance under bias, winding temperature and saturation at the measured peak. [C61](https://jlcpcb.com/partdetail/C64705) is 220 nF nominal. Confirm at least 100 nF effective at the operating voltage and temperature, as required by the U12 data sheet. The cold sweep reaches 23.95 V on SYS_IN, above the nominal 22.92 V cutoff. Verify startup recovery after this brief excursion.

R56 and R57 are [Yageo SR1206JR-7W10RL](https://jlcpcb.com/partdetail/C874067), 10 Ω ±5%. The cold sweep peaks at 44.91 W in R56 and 53.60 W in R57. R57 absorbs up to 2.38 mJ. Compare each waveform against the SR data sheet, figure 7-2 for J tolerance, and its repetitive pulse limits. Review an open L7 or shorted C70 separately. Either fault can force sustained power into a pulse resistor.

[D2](https://jlcpcb.com/partdetail/C8833) limits voltage. F1 reacts to heating. Neither one imposes a fast current ceiling at J1. Verify the [Q2 pinout](https://datasheet.lcsc.com/datasheet/pdf/ad1bd68b3f8048f268e5414db3c76d0e.pdf), reverse feed, adapter foldback and turnoff ringing. U12 controls only the downstream path.

### What the fabrication package covers

The [design checks](../verification/release-checks.txt) cover the board, parts, placements and archive. Some schematic symbols use passive pins. Electrical rules cannot verify their function, thermal performance or safe operation. The supplier must inspect solder mask, paste apertures, via fill, copper thickness, feedback routing, switching loops and the narrowest current paths. Confirm effective ceramic capacitance at bias and inductor saturation at temperature.

The [supplier scope](../README.md#supplier-scope) includes insulated supports, a guard, hardware, adapter, leads and test results. The [board model](../19v-8rail-rev6-board.step) excludes those items. No quote, stock reservation, production approval or physical qualification accompanies this review package.
