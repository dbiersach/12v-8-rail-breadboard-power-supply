# Rev 6 | Theory of Operation

## Eight outputs from a 19 V adapter

Rev 6 targets 500 mA on all eight outputs at once. Each rail has a synchronous switching regulator. A finned aluminum heat sink under the board carries heat away by natural convection and radiation. The operating target is below 60 °C at the hottest point on the PCB in 30 °C still air.

![Component side of Rev 6 with the passive cooler](../renders/rev6-3d-angle.png)

**Engineering prototype. Hold for qualification.** The [thermal study](../simulation/ltspice/passive.csv) estimates a local temperature of 48.3 °C with higher electrical losses and 56.5 °C with weak cooling at the same load. At 6 W of loss, weak cooling would allow 67.5 °C. Hardware tests must establish the limit.

Use an isolated, regulated 19 V, 3.42 A adapter with a 5.5 × 2.5 mm center-positive plug. **The board can restart after cooling. Disconnect all power before changing any connection.**

At nominal voltages the external loads draw 2 × 0.5 A × (15 + 12 + 5 + 3.3) V = 35.30 W. See the [schematic](../19v-8rail-rev6-schematic.pdf), [assembly drawing](../renders/assembly-locator.pdf) and [cooler drawing](../mechanical/passive-cooling.pdf) for the power paths and mounting details.

## The output socket and its return

With the component side up and J1 on the left, read J2 from the top down. Pin 9 is at the top. Ground is the fifth contact from either end.

| Pin | Rail | Target | Full model | Path to the socket |
|---|---|---|---|---|
| 9 | +15 V | 500 mA | +14.937 V | U3, FB10, U8, FB2 |
| 8 | +12 V | 500 mA | +11.898 V | U5, FB11, F11 |
| 7 | +5 V | 500 mA | +4.981 V | U1, FB12, U11 |
| 6 | +3.3 V | 500 mA | +3.268 V | U2, FB13, F13 |
| 5 | GND | 2 A imbalance | 0 V reference | Board ground, TP4 |
| 4 | -3.3 V | 500 mA | -3.268 V | U13, FB14, F14 |
| 3 | -5 V | 500 mA | -4.918 V | U7, FB15, F15 |
| 2 | -12 V | 500 mA | -11.898 V | U6, FB16, F16 |
| 1 | -15 V | 500 mA | -14.918 V | U4, FB17, F17 |

The [results table](../simulation/ltspice/results.csv) gives averages over 94 to 95 ms. Values refer to board ground. They exclude voltage drops in external wires.

### Why ground may carry 2 A

Conventional current leaves a positive pin, crosses its load and returns through J2.5. For a negative output, current leaves J2.5, crosses the load and enters the negative pin. Equal totals cancel at the ground contact. With only the four positive loads, 4 × 0.5 A = 2 A flows back through J2.5. A 35 mΩ return would drop 70 mV.

The supplier must verify the socket, mating contact, wire size, breadboard contacts and return temperature at the highest imbalance. Do not rely on balanced currents to protect a thin jumper. Never tie a rail to another supply or to USB VBUS.

## Input protection and startup

The adapter center contact feeds J1.1 and F1, a 4 A fast fuse. A current-limited adapter may never clear this fuse. J1.2 and J1.3 return to GND_IN. D2 clamps brief voltage excursions across the fused input. L7 and R56 connect that node to SYS_IN. Q2 and U12 control the path to the main filter. Q3 helps discharge the gate of Q2.

![Current into the discharged input in full.cir](figures/first.png)

### Two paths for the first few microseconds

Current in L7 cannot change instantly. A 19 V difference across 10 µH initially changes inductor current at about 1.9 A/µs. The parallel 10 Ω resistor R56 damps ringing and conducts while L7 current builds. The small dip below zero in R56 current means the voltage across L7 briefly reverses.

C61 provides a short, local path from U12 IN_SYS to GND_IN. R57 stays in series with the larger C70, even if the adapter disconnects and returns immediately. For a 19 V step, 19 V / 10 Ω gives a first estimate of 1.9 A into an empty C70. The nominal time constant is 10 Ω × 10 µF = 100 µs. The jack also supplies C61 and the other input paths.

In [full.cir](../simulation/ltspice/full.cir), the jack current peaks at 2.56 A in the first millisecond. R56 absorbs 0.025 mJ and R57 absorbs 1.79 mJ. Once C70 charges, its branch carries no steady DC load. L7 carries nearly all the operating current. No gate timer has to reset before the next connection.

## U12 and the filtered bus

SW1 in OFF pulls SHDN low through R59. U14, U15 or U16 can also pull SHDN low. In ON, the internal pull-up charges C74. U12 can enable only when the voltage divider also permits it. **SW1 leaves J1, F1, D2, TP1 and the input filter live.** Disconnect all sources before changing any wiring.

![Modeled current during startup and load application](figures/charge.png)

R52, R53 and R54 total 420.2 kΩ. At the nominal 1.2 V comparator threshold, the rising undervoltage setting is 1.2 V × 420.2 / 30.2 = 16.70 V. The rising overvoltage setting is 1.2 V × 420.2 / 22 = 22.92 V. Pin leakage, reference tolerance and resistor error shift both limits.

R55 sets a nominal limit of 18 / 6.04 = 2.98 A. With MODE open the [TPS26630](https://www.ti.com/lit/ds/symlink/tps2663.pdf) latches after a sustained overload. The model limits forward current but omits latch timing and internal thermal protection. An engineer must identify and correct a fault before resetting it.

At 2 µA into C69 (100 nF), the internal ramp rises at 20 V/s. A gain of 25 gives 0.5 V/ms at the output. Charging the main bus to 19 V takes about 38 ms after enable. L6, C52 through C54 and L5 filter switching current. L5 carries both supply and return. Measure TP1 relative to TP2 and TP3 relative to TP4. The winding between TP2 and TP4 has finite resistance.

## Current when power returns

A gate-controlled bypass can remain on while the input capacitor discharges. When the source returns, the capacitor can draw a large pulse through the still-conducting switch. Rev 6 uses L7, R56 and R57 to keep the charging path damped throughout the interruption.

![Matched LTspice comparison at the jack](figures/reconnect.png)

The [comparison](../simulation/ltspice/comparison/reconnect.csv) uses a 19.95 V adapter, a 0.3 µH cable, a 2.3 A running load with undervoltage cutoff and a 50 ms interruption. With the same 50 ns maximum time step, the peak falls from 18.97 A to 3.07 A. That is an 84% reduction. The negative portion of the reference trace represents current back toward the source in the cable model.

| LTspice study | Cases | Peak at J1 | Peak at SYS_IN |
|---|---|---|---|
| [Interrupted supply](../simulation/ltspice/interruption.csv) | 14 | 3.07 A | 19.95 V |
| [Cold insertion](../simulation/ltspice/cold.csv) | 64 | 3.34 A | 24.11 V |
| [9 V residual charge](../simulation/ltspice/residual.csv) | 64 | 1.83 A | 22.24 V |
| [Repeated contact bounce](../simulation/ltspice/bounce.csv) | 24 | 3.47 A | 20.19 V |
| [Fast return at 2.98 A load](../simulation/ltspice/fast.csv) | 12 | 3.59 A | 20.19 V |

The last two tests stress the input while the load and supply change quickly. The adapter reservoir can briefly deliver more than the 3.42 A continuous rating. These peaks depend on cable impedance, the adapter and the contacts. They do not establish a hardware maximum or permission for live mating.

## Four positive buck converters

The four positive stages step the protected bus down directly. Each [LMR36520FADDAR](https://www.ti.com/lit/ds/symlink/lmr36520.pdf) switches at 400 kHz. Its high-side transistor connects the inductor to VIN. The low-side transistor carries inductor current during the rest of each cycle. This arrangement avoids dissipating a continuous 3 V drop at 500 mA in a 12 V linear regulator.

| Stage | Feedback above and below FB | Nominal reservoir |
|---|---|---|
| U3, L2 | 100 + 40.2 kΩ and 10 kΩ | +15.02 V |
| U5, L8 | 100 + 10 kΩ and 10 kΩ | +12.00 V |
| U1, L1 | 40.2 kΩ and 10 kΩ | +5.02 V |
| U2, L9 | 23.7 kΩ and 10 kΩ | +3.37 V |

The controller holds FB about 1 V above its ground. U2 therefore regulates to 1 V × (1 + 23.7 / 10) = 3.37 V before FB13 and F13. A nominal 153 mΩ fuse and a 25 mΩ bead drop about 89 mV at 500 mA. The model adds 12.5 mV of load regulation, leaving about 3.268 V. Check the higher light-load voltage against the intended load.

### Output protection and noise

[U8](https://www.ti.com/lit/ds/symlink/tps25921a.pdf) protects +15 V. TP5 and TP6 show its input and output. LED8 indicates an U8 fault. [U11](https://www.ti.com/lit/ds/symlink/tps25947.pdf) protects +5 V. D13 limits transients there. F11 and F13 are single-use 1 A fuses. A fuse rating does not set a precise current limit. The supplier must verify fault clearing, overload timing and reverse current.

Each ferrite bead and its local capacitors attenuate switching noise. Verify the stability of the input and output filters, ripple and interaction among the eight unsynchronized clocks before using the board for low-noise analog work.

## Four negative converters and local ground

U4, U6, U7 and U13 use the same regulator in an inverting buck-boost connection. The inductor returns to TP4. The controller measures voltage from its own negative reservoir. The upper end of the feedback divider sits at TP4 and the lower end at local PGND. The resistor ratios match the positive rails of the same magnitude.

| Stage | Local PGND and exposed pad | Inductor |
|---|---|---|
| U4 | -15V_REG | L3, 15 µH |
| U6 | -12V_REG | L11, 15 µH |
| U7 | -5V_REG | L4, 10 µH |
| U13 | -3V3_REG | L10, 10 µH |

During the high-side interval current increases from the bus through the inductor to board ground. During the low-side interval current flows from the negative reservoir through the low-side switch and the inductor to ground. Removing positive charge from the negative terminal keeps that reservoir below ground.

At 19.95 V and a -15.02 V reservoir, U4 sees about 34.97 V from VIN to PGND before ringing. The [data sheet](https://www.ti.com/lit/ds/symlink/lmr36520.pdf) gives a 65 V operating ceiling. C200 through C203 provide local reservoir capacitance. D24 through D27 limit opposite-polarity excursions. The supplier must confirm ceramic capacitance at bias and negative-rail loop stability.

### Why inductor current exceeds output current

Only the low-side interval transfers charge from the negative output. At 18.25 V input and 15.02 V output magnitude, the ideal duty fraction is 15.02 / (18.25 + 15.02) = 0.451. L3 carries about 0.50 A / (1 - 0.451) = 0.91 A on average. The [switching study](../simulation/ltspice/switching.csv) puts its peak near 1.61 A.

**Keep every negative pad electrically isolated from the heat sink.** Use differential probes and preserve protective earth. An earth-referenced probe ground can short a negative rail.

## Startup and simultaneous loading

![Bus and all eight signed output voltages](figures/rise.png)

The [startup samples](../simulation/ltspice/full-traces.csv) show why a circuit that needs both polarities must tolerate unequal rise times. U8 delays +15 V. A signal can feed through an unpowered input while another rail is up. Check sequencing, backfeed, discharge and loads present at startup separately.

### What LTspice exercises

In [full.cir](../simulation/ltspice/full.cir), eight current loads rise from 0 to 500 mA between 71 and 72 ms. The source drops from 19 to 18.05 V at 80 ms and recovers at 85 ms. TP3 reaches a minimum of 17.48 V relative to TP4 during the dip. During the last millisecond, the jack supplies 2.020 A and 37.83 W. The socket delivers 35.04 W. Dividing socket power by jack power gives 92.6% modeled efficiency.

The startup model averages the switching cycles. A separate [fixed-duty run](../simulation/ltspice/switching.cir) exercises all eight inductor paths at 400 kHz. It estimates current ripple but omits closed-loop correction. Neither study establishes noise, stability, transistor temperatures or a continuous hardware rating. The [model notes](../simulation/ltspice/README.md) describe the assumptions and measurement windows.

## Power loss and passive cooling

The [load runs](../simulation/ltspice/results.csv) give jack power and socket power. The difference heats the board. The right column uses the design limit of 3.5 °C/W from the board average to 30 °C air. It excludes local hot spots.

| Load | Jack W | Socket W | Loss W | Mean °C |
|---|---|---|---|---|
| Base | 14.79 | 13.62 | 1.18 | 34.1 |
| Analog | 16.12 | 14.87 | 1.25 | 34.4 |
| Digital | 16.82 | 15.49 | 1.34 | 34.7 |
| Positive only | 19.02 | 17.54 | 1.48 | 35.2 |
| Negative only | 19.33 | 17.50 | 1.83 | 36.4 |
| All eight | 37.83 | 35.04 | 2.78 | 39.7 |
| Higher losses | 39.17 | 34.93 | 4.24 | 44.8 |

Power values round independently. The first three loads leave -3.3 V unloaded externally. The higher-loss case includes low input voltage, reduced capacitance and greater series resistance. L7 at 2.02 A and 22 mΩ dissipates about 0.09 W in its winding. Q2 avoids the sustained forward drop of a series diode.

### Hot-spot sensitivity at 30 °C ambient

The [thermal network](../simulation/ltspice/passive.cir) splits heat between the top surface and the fins. It concentrates one sixth of the loss in one patch. The [results](../simulation/ltspice/passive.csv) below assume continuous power without protective shutdown.

| Board loss | Strong cooling | Middle case | Weak cooling |
|---|---|---|---|
| 2.783 W | 38.8 °C | 42.0 °C | 47.4 °C |
| 4.239 W | 43.5 °C | 48.3 °C | 56.5 °C |
| 6.000 W | 49.1 °C | 55.9 °C | 67.5 °C |

The 6 W row tests the loss budget. Weak cooling fails the 60 °C requirement there. The coefficients and heat distribution are assumptions. Measure the complete assembly in still air, including accessible parts and the actual hottest spot. Stop if a limit is reached.

## Heat sink and thermal shutdown

![Underside view of the heat sink and connector reliefs](../renders/rev6-3d-sink.png)

The 150 × 100 mm board specifies four copper layers, 2 oz outer and 1 oz inner. Filled, capped vias carry heat from the regulator pads into copper on the back. Eleven electrically insulating thermal pads couple those regions to a 3 mm aluminum base with twelve 20 mm fins.

The [mechanical drawing](../mechanical/passive-cooling.pdf) and [one-piece model](../mechanical/rev6-heat-sink.step) define the cooler. Read the [pad centers](../mechanical/pad-centers.csv) from the component side, with the origin at the lower left. U8 lies at (124, 84) mm and U11 at (122.7, 69.3) mm. Use all eleven sites. The integrator must supply and fit the cooler, insulating hardware, guard and feet. Keep at least 15 mm of air below the fins. Verify contact pressure, board bow and electrical isolation. Anodizing alone cannot provide the insulation.

### Automatic restart

D17 and R70 through R73 supply [TMP302A](https://www.ti.com/lit/ds/symlink/tmp302.pdf) switches U14 through U16 upstream of U12. Any one can pull ENABLE low at a nominal 55 °C. The 10 °C hysteresis permits automatic restart near 45 °C if SW1 remains on. The [shutdown model](../simulation/ltspice/thermal.cir) imposes the sensor temperature. The sensors can miss a hotter part of the board.

**Never use thermal cycling as normal regulation.** A trip fails the continuous-load test. Disconnect all sources before touching or rewiring the assembly.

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

The [tester model](../simulation/ltspice/tester.inc) preserves eleven switches and separate sense nodes. Base uses S6, S4, S7, S3, S9, S1 and S10. Analog uses S3, S9, S1, S10, S2 and S11. Digital uses the Base set plus S5 and S8. The supplier must verify the [resistor combinations](../../../rev5_tester_revB/verification/load-sets.csv), masks, guards and switch positions. Never close all eleven switches.

The full test requires eight independent load channels with verified polarity and isolation. For -3.3 V the load draws conventional current from J2.5 toward J2.4. A 6.6 Ω load at 3.3 V would draw 0.5 A and dissipate 1.65 W. A regulated electronic load can maintain the exact current as the voltage changes. The supplier provides the fixture, safe dissipation and return wiring.

## Supplier tests

The integrator owns assembly, inspection, commissioning and test. Full-load operation must wait until the supplier verifies the input filter and approves a staged thermal test plan. Use isolated, current-limited low-voltage equipment. No live mains work, blind shorts or powered rewiring.

### Before every connection change

Turn SW1 and the tester switches off, deenergize the source, unplug J1 and disconnect USB and all other supplies. With a DC meter, verify TP1, C61, C70 and the switched input relative to TP2. Verify TP3, C64 and every rail relative to TP4. Wait until every magnitude falls below 0.5 V and the load bank cools. Never discharge a capacitor by shorting it.

### Inspection and first power

1. Compare the [BOM](../jlcpcb/19v-8rail-rev6-jlcpcb-bom.csv), [assembly drawing](../renders/assembly-locator.pdf) and bare-board net test. Inspect J1 slots, polarity, all pad 1 marks, exposed pads and solder voids. Confirm isolation of the negative thermal pads from the supports.

2. Verify both switch states and all return paths with power disconnected. With SW1 off and no loads, connect an isolated bench source at zero volts and a 0.10 A limit. Raise it gradually toward 19 V. Stop for sustained limiting, unexpected output or heating. Discharge before changing the fixture.

3. Under an approved current budget, capture no-load startup, shutdown and faults. Compare TP5 and TP6 to distinguish U3 regulation from U8 limiting. Check each rail against TP4 and at the load. The supplier must measure inrush, ring frequency, undervoltage behavior and recovery with the actual adapter.

4. Test one load at a time, then shared pairs and the two 2 A return cases. Check minimum bus voltage and every rail at the ripple valley. Use protected electronic overloads. Record short-duration and sustained results separately. Repeat at specified line and ambient extremes only after lower stresses pass.

**Stop** for incorrect polarity, unstable output, unexpected latch, odor, rising temperature without stabilization, a thermal trip, any PCB point reaching 60 °C, any component reaching 80 °C or any connector or accessible surface reaching 50 °C. Apply lower manufacturer limits first. These provisional stops do not establish safe touch or junction temperatures. Use the [supplier record](../verification/supplier-test-record.md).

## Parts, models and release conditions

### Input components

The [XKB DC-005-5A-2.5](https://jlcpcb.com/partdetail/C381115) drawing calls for three 1.0 × 3.5 mm slots. It shows a 2.5 mm pin, a 5.5 mm mating barrel, a 2.6 mm plug bore and 9 mm insertion. Check a sample of the specified nominal 5.5 × 2.5 mm adapter for contact pressure and engagement at the installed jack. Require written confirmation of the DC and surge ratings.

[L7](https://jlcpcb.com/partdetail/C408516) is a Sunlord MWSA1205S-100MT. Check inductance under bias, winding temperature and saturation at the measured peak. [C61](https://jlcpcb.com/partdetail/C64705) is 220 nF nominal. Confirm at least 100 nF effective at the operating voltage and temperature, as required by the U12 data sheet. The cold sweep reaches 24.11 V on SYS_IN, above the nominal 22.92 V cutoff. Verify startup recovery after this brief excursion.

R56 and R57 are [Yageo SR1206JR-7W10RL](https://jlcpcb.com/partdetail/C874067), 10 Ω ±5%. The cold sweep peaks at 45.00 W in R56 and 54.29 W in R57. R57 absorbs up to 2.39 mJ. Bounce puts 45.90 W on R56. Compare each waveform against the SR data sheet, figure 7-2 for J tolerance, and its repetitive pulse limits. Review an open L7 or shorted C70 separately. Either fault can force sustained power into a pulse resistor.

[D2](https://jlcpcb.com/partdetail/C8833) limits voltage. F1 reacts to heating. Neither one imposes a fast current ceiling at J1. Verify the [Q2 pinout](https://datasheet.lcsc.com/datasheet/pdf/ad1bd68b3f8048f268e5414db3c76d0e.pdf), reverse feed, adapter foldback and turnoff ringing. U12 controls only the downstream path.

### What the fabrication package covers

The [design checks](../verification/release-checks.txt) cover the board, parts, placements and archive. Some schematic symbols use passive pins. Electrical rules cannot verify their function, thermal performance or safe operation. The supplier must inspect solder mask, paste apertures, via fill, copper thickness, feedback routing, switching loops and the narrowest current paths. Confirm effective ceramic capacitance at bias and inductor saturation at temperature.

The [quotation request](../quotation/Rev6-turnkey-RFQ.pdf) includes insulated supports, a guard, hardware, adapter, leads and test results. The [board model](../19v-8rail-rev6-board.step) includes the cooler and pads. The integrator must complete the supports, hardware and guard. No quote, stock reservation, production approval or physical qualification accompanies this review package.
