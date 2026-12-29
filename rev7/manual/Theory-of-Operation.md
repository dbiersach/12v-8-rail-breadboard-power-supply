# Rev 7 theory of operation

## Eight rails with a shared trip selector

Rev 7 takes 19 V DC from a regulated, isolated 3.42 A adapter with a 5.5 × 2.5 mm center-positive plug. The 185 × 115 mm board measures 7.28 × 4.53 inches. It uses natural airflow over both faces. The design excludes a heat sink and fan.

![Rev 7 component side, angled KiCad view](../renders/rev7-3d-angle.png)

**Prototype for engineering review.** The design target is 500 mA on each of eight outputs at the same time. In 30 °C air, the model estimates a peak board temperature of 48.4 °C under nominal conditions and 57.3 °C with higher losses. The hottest sensor location reaches 54.6 °C in the higher-loss case, below the nominal 60 °C trip point. The test engineer must verify continuous operation and the 60 °C limit before classroom use.

SW2 selects one current range for all eight rails. Each rail has its own shunt, current monitor and red fault light. If one trips, the circuit shuts down all eight converters. A single failure can otherwise leave an amplifier running on one supply.

The selector controls when shutdown starts. Stored energy can flow into a wiring error before the rail voltage falls. **Begin with 25 mA. Disconnect power and verify discharge before rewiring.**

[Rev 7 schematic](../19v-8rail-rev7-schematic.pdf) and [assembly drawing](../renders/assembly-locator.pdf)

## Reading the socket and fault lights

With the component side up and J1 on the left, read J2 from top to bottom. The green RAIL lights indicate voltage upstream of the shunts. The red TRIP lights identify channels that crossed the selected threshold. LED8 near TP5 and TP6 reports the separate +15 V electronic fuse fault.

| J2 | Rail | Full load | Red light | Power path, shunt and sensor |
|---|---|---|---|---|
| 9 | +15 V | +14.953 V | LED10 | U3, FB10, U8, R200, U20 |
| 8 | +12 V | +11.860 V | LED11 | U5, FB11, F11, R201, U21 |
| 7 | +5 V | +4.918 V | LED12 | U1, FB12, U11, R202, U22 |
| 6 | +3.3 V | +3.252 V | LED13 | U2, FB13, F13, R203, U23 |
| 5 | GND | 0 V | None | TP4, shared return |
| 4 | -3.3 V | -3.251 V | LED14 | U13, FB14, F14, R204, U24 |
| 3 | -5 V | -4.855 V | LED15 | U7, FB15, F15, R205, U25 |
| 2 | -12 V | -11.935 V | LED16 | U6, FB16, F16, R206, U26 |
| 1 | -15 V | -14.973 V | LED17 | U4, FB17, F17, R207, U27 |

[Full-load results](../simulation/ltspice/results.csv) give average pin voltages relative to TP4 from 274 to 275 ms with eight 500 mA loads. The calculation includes 20 mΩ of estimated wiring per rail beyond each shunt. Contact and jumper drops can lower the voltage at a breadboard.

For a dual-supply amplifier, connect J2.7 to its positive supply, J2.3 to its negative supply and J2.5 to circuit common with power disconnected. A meter with its black lead at J2.5 should read opposite signs. The voltage from J2.7 to J2.3 is about 10 V.

Equal positive and negative currents can cancel at J2.5. Four positive rails alone at 500 mA each return 2 A through that single contact. The opposite load reverses the current. The test engineer must qualify the contact and return lead in both cases.

## Jumper heating and overloads

[Adafruit 4482](https://www.adafruit.com/product/4482) jumpers have 200 mm of 24 AWG silicone-covered wire. Adafruit gives no continuous current rating for the complete lead. As a comparison, [Belden 9923](https://catalog.belden.com/techdata/EN/9923_techdata.pdf) has 28.7 Ω per 304.8 m. At that resistance a 200 mm conductor has about 0.019 Ω. At 500 mA the voltage drop is about 9 mV and the heat is about 5 mW per lead. This estimate excludes crimps and socket contacts.

Both leads carry the load current. A loose contact can concentrate heat in a small area. Use inspected, preterminated leads rated for at least 1 A per rail. Qualify the entire J2.5 return for 2 A before combining loads. Never assume a single unmarked jumper can carry the sum. Check the breadboard rating as well.

### What a 10 Ω load would do

Consider a load between J2.9 and J2.5. These figures assume an ideal 15 V source and exclude lead resistance.

| Load | Requested current | Resistor power |
|---|---|---|
| 10 Ω | 1.50 A | 22.5 W |
| 30 Ω | 0.50 A | 7.5 W |
| 33 Ω | 0.455 A | 6.82 W |

Even a 50 W resistor of 10 Ω demands 1.5 A. Its wattage rating describes how much heat it can tolerate under specified cooling conditions. On Rev 7 the +15 V [electronic fuse U8](https://www.ti.com/lit/ds/symlink/tps25921a.pdf) can limit current. The shunt circuit should latch LED10 and shut down all rails if current exceeds the threshold for long enough. The ramp model does not predict peak current or pulse energy for a sudden 10 Ω load.

**Keep hot loads off the breadboard.** Use guarded electronic loads for qualification. A resistor test requires adequate derating, clearance and cooling. Disconnect and verify discharge before changing connections. Never repeatedly reset into a fault.

## What the four settings mean

Use the smallest range that accommodates the circuit, including output current and capacitor charging. For example, a 100 Ω resistor from +5 V to J2.5 draws about 50 mA and dissipates 0.25 W. On the 25 mA range the +5 V channel should trip. A load near the 50 mA setting can trip early on some boards.

R200 through R207 drop 0.050 Ω × 0.500 A = 25 mV at full load and dissipate 12.5 mW each. Each [INA214CIDCKR](https://www.ti.com/lit/ds/symlink/ina210.pdf) amplifies the drop by 100 and adds V_ZERO. At 5.00 V bias, 500 mA produces about 0.996 V + 2.500 V = 3.496 V relative to TP2.

SW2 connects one tap on R230 through R234 to THRESH. R235 pulls an open selector toward V_ZERO. The divider allows about 7 to 8 percent above the label so the circuit can carry the nominal load. The trip current also depends on how fast the load rises.

| SW2 | THRESH | Static trip | Ramp (mA) | Sensitivity example |
|---|---|---|---|---|
| 25 mA | 1.131 V | 27.1 mA | 28.4 to 28.5 | 22.8 to 31.4 mA |
| 50 mA | 1.266 V | 54.1 mA | 56.7 to 56.9 | 48.3 to 60.1 mA |
| 100 mA | 1.531 V | 107.0 mA | 112.3 to 112.7 | 98.4 to 116.0 mA |
| 500 mA | 3.699 V | 540.6 mA | 567.1 to 568.6 | 513.7 to 568.4 mA |

In the [LTspice sweep](../simulation/ltspice/trip.csv), each ramp rises from 80% to 130% of the label in 50 µs. The [sensitivity calculation](../simulation/ltspice/sensitivity.csv) combines ±2% bias, ±1% resistors, ±80 µV input offset, ±5.7 mV of comparator and clamp error and ±0.5% gain. These assumptions illustrate static uncertainty. TI specifies gain error over only ±5 mV of shunt input. The test engineer must measure all 32 combinations.

At 25 mA the shunt signal is only 1.25 mV. An input error of 60 µV alone shifts the indicated current by 1.2 mA. Check the voltage directly at the shunt pads. Reverse current can escape detection. Do not connect another supply to J2.

## How the monitors read negative rails

The four positive monitors use GND_IN at TP2. The INA214C cannot measure -15 V relative to its ground pin. Each negative monitor therefore connects its own ground to the regulator side of its shunt. Current flows from the socket toward the negative regulator, so IN+ connects to the socket side and IN- to the regulator side.

For example, when the regulator side of R207 sits at -15.000 V and the socket side sits at -14.975 V, U27 sees +25 mV across its inputs. Its local supply spans about 20 V from its ground pin to AUX5. C227 bypasses those two pins. The four negative ground pins sit at four different voltages. **Never connect them together or to an earthed probe clip.**

### A shared voltage reference

R252 and R253 divide 5 V by 5.02. [U36](https://www.ti.com/lit/ds/symlink/opa333.pdf) buffers the resulting 0.996 V for all eight REF pins and the bottom of the selector ladder. R234 is 4.87 kΩ. Raising the reference leaves room for a negative rail to drift above TP2 while the converters are off.

In [off.cir](../simulation/ltspice/off.cir), the modeled disabled rails rise as high as +0.529 V during two seconds with SW1 off. The ideal buffer leaves at least 0.466 V above those local references from 1 ms onward. Disconnect all sources before checking the 0.5 V discharge limit. Verify real buffer startup, bias loss, fuse opening and power removal.

### Protecting the comparator inputs

R260 through R263 limit current into D50 through D53. Each [BAS70H](https://assets.nexperia.com/documents/data-sheet/BAS70H.pdf) has its cathode at the comparator and anode at GND_IN. The [clamp sweep](../simulation/ltspice/clamp.csv) forces a monitor output to -15 V through 22 kΩ. At the highest assumed diode drop, the comparator input reaches -0.493 V, close to its -0.5 V absolute limit. Measure clamp voltage and leakage over temperature before release. Never apply reverse power to the socket to reproduce this model.

The [bias study](../simulation/ltspice/resistance-bias.csv) reaches a 20.11 V monitor supply span. TI rates the part for 26 V, but specifies the supply rejection test only through 18 V. Verify trip error at the actual voltage and temperature.

## How the fault stays visible

D46, R250 and R251 feed [U35](https://www.ti.com/lit/ds/symlink/tps7b69-q1.pdf) from SYS_IN ahead of U12. This 5 V supply keeps the comparators, latches and red LEDs powered when U12 turns off. AUX5 uses GND_IN at TP2. The load return is TP4 on the other side of the input filter.

When a monitor output exceeds THRESH, [U28 or U29](https://www.ti.com/lit/ds/symlink/tlv1704.pdf) pulls the channel's preset input low. The corresponding half of [U30 through U33](https://www.ti.com/lit/ds/symlink/sn74hc74.pdf) stores the fault. Its Q output lights the red LED through 2 kΩ and drives TRIP through D40 through D43. Several channels can latch during a single event.

Q5 pulls U12 shutdown low. Q6 drives four pairs of optocouplers. U40 through U47 pull the converter enable pins toward their respective local grounds. This gives the converters a shutdown signal while the bus capacitors discharge. The outputs have no individual disconnect switches.

### Reset after an overload

Record the red lights before removing power. Turn SW1 off. Disconnect the adapter and any other energy source. Check discharge as described under bench tests before touching wiring. Correct the cause before reenergizing the circuit.

With the auxiliary supply alive, SW3 pulls the manual reset input of [U34](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) low. D45 and R236 inhibit U12. Releasing SW3 starts the supervisor delay. The rising RESET_N edge clocks zeros into the latches. A persistent fault can trip the circuit again. Holding SW3 down inhibits operation.

**The memory is volatile.** Moving SW1 to OFF alone leaves the fault stored. Loss and restoration of AUX5 can clear it. After a thermal shutdown, the supply can restart automatically when the tripped sensors cool to about 50 °C. Keep SW1 off during power changes. Never rely on a dark LED as proof of discharge.

[trip.cir](../simulation/ltspice/trip.cir) exercises eight channels on four ranges. Each case lights the intended LED alone, holds shutdown and trips again after the modeled reset. The model compresses the delay and assumes output decay. It cannot predict fault energy or prove that a student circuit survives a short.

## Input protection and startup

J1.1 feeds the 4 A fast fuse F1. J1.2 and J1.3 return to GND_IN. D2 limits short voltage excursions across the fused input. A current-limited adapter may never clear F1. Neither part sets a precise ceiling on jack current.

![Current in the first 40 microseconds from full.cir](figures/first.png)

L7 resists a sudden increase in current. With 19 V across 10 µH, the initial slope is about 1.9 A/µs. R56 in parallel with L7 conducts while that current builds and damps ringing. The slightly negative current in R56 indicates that the voltage across L7 briefly reverses.

C61 provides local decoupling. R57 remains in series with C70 even during a quick reconnection. With C70 empty, the first estimate for this branch is 19 V / 10 Ω = 1.9 A. The nominal time constant is 10 Ω × 10 µF = 100 µs. The jack also supplies the other branches, including the protection electronics.

The [full.cir](../simulation/ltspice/full.cir) model gives 2.62 A peak jack current during the first millisecond. Q2 and Q3 control reverse blocking ahead of [U12](https://www.ti.com/lit/ds/symlink/tps2663.pdf). The model uses a simplified forward path. Verify Q2 pin orientation, reverse feed, gate discharge and turnoff ringing on the assembled unit.

**SW1 leaves the input filter and AUX5 live.** Disconnect every source before changing leads or the range.

## Current when power returns

An input bypass switch can remain on while the capacitor discharges. A returning adapter then charges the capacitor through a low resistance. The Rev 7 input uses passive damping throughout the interruption.

![Input comparison for a 50 ms gap](figures/reconnect.png)

With a 19.95 V source, a precharged 680 µF reservoir, a 0.3 µH cable and an assumed 2.3 A returning load, the [comparison circuit](../simulation/ltspice/comparison/baseline.cir) reaches 18.97 A. [Rev 7 return.cir](../simulation/ltspice/return.cir) reaches 4.06 A. The two circuits also differ in auxiliary loading. These are modeled peaks.

| Study | Cases | Peak at J1 | Peak at SYS_IN |
|---|---|---|---|
| [Cold connection](../simulation/ltspice/cold.csv) | 64 | 3.39 A | 23.48 V |
| [Residual charge](../simulation/ltspice/residual.csv) | 64 | 1.93 A | 21.85 V |
| [Interruption](../simulation/ltspice/interruption.csv) | 14 | 4.06 A | 19.90 V |
| [Contact bounce](../simulation/ltspice/bounce.csv) | 24 | 3.47 A | 20.15 V |
| [Fast reconnection](../simulation/ltspice/fast.csv) | 12 | 3.64 A | 20.15 V |

The reservoir can supply a pulse above the adapter's 3.42 A continuous rating. The test engineer must check J1 contact wear, D2 clamp energy, L7 saturation, U12 recovery, adapter foldback and both 10 Ω pulse resistors. R56 reaches 45.81 W in bounce and R57 reaches 51.64 W on cold connection. Compare pulse width, energy and repetition with the [SR1206JR-7W10RL](https://jlcpcb.com/partdetail/C874067) curves. Never reproduce bounce by hand.

## The main bus and the eight converters

R52 through R54 set the input voltage window. When the voltage is in range, SW1 is on and the shutdown inputs release, U12 charges the bus. A nominal 2 µA into C69 (100 nF) gives a 20 V/s timing ramp. With a gain of 25, the output rises about 0.5 V/ms. A 19 V rise takes about 38 ms after enable.

![Input and electronic fuse current in full.cir](figures/charge.png)

L6, C52 through C54 and the two windings of L5 filter switching current. Measure TP1 relative to TP2 and TP3 relative to TP4. The return winding has finite resistance. Never bypass it with a grounded instrument lead.

U3, U5, U1 and U2 use the [LMR51420XFDDCR](https://www.ti.com/lit/ds/symlink/lmr51420.pdf) to step the bus down. Its high-side switch connects the inductor to the bus. The low-side switch carries the current during the rest of the cycle. U8 protects +15 V and U11 protects +5 V. F11 and F13 protect the other positive outputs. Their ratings do not set the SW2 threshold.

U13 and U7 invert the bus for -3.3 and -5 V. U6 and U4 use the [LM76003RNPR](https://www.ti.com/lit/ds/symlink/lm76003.pdf) for -12 and -15 V. The inductor returns to TP4. The controller sits at the negative reservoir. With an 18.25 V bus and a -15 V reservoir, U4 sees 33.25 V across its supply pins. The 60 V part gives both stages room for transients.

**Keep protective earth intact.** The test engineer must use rated differential probes for floating measurements. Grounding a negative thermal pad through an instrument or a metal support can short the rail.

## Feedback and local returns

Each regulator adjusts duty cycle to hold its feedback pin at a reference voltage above its own ground. For a positive rail, the upper resistor connects to the reservoir. For a negative rail it connects to TP4. The lower resistor always connects to the regulator's local ground. The [divider table](../verification/converter-checks.csv) identifies the parts and test pads.

| Stage | Upper arm in kΩ | Lower in kΩ | Reservoir |
|---|---|---|---|
| U3, TP7 | 113 + 10 | 5.1 | +15.071 V |
| U5, TP8 | 52.3 + 40.2 | 4.87 | +11.996 V |
| U1, TP9 | 73.2 | 10 | +4.992 V |
| U2, TP10 | 23.7 | 5.1 | +3.388 V |
| U13, TP11 | 23.7 | 5.1 | -3.388 V |
| U7, TP12 | 73.2 | 10 | -4.992 V |
| U6, TP13 | 100 + 10 | 10 | -12.072 V |
| U4, TP14 | 100 + 40.2 | 10 | -15.110 V |

For U1 the nominal value is 0.600 V × (1 + 73.2 kΩ / 10 kΩ) = 4.992 V. U7 regulates the same magnitude with opposite polarity. Compare TP9 and TP12 to TP4. Expect changes at J2 because the filters, protection devices, shunts and traces drop voltage under load.

### Package connections

All eight stages use forced pulse-width modulation at a nominal 500 kHz. The six small packages use pin 1 as their return. U6 and U4 use a typical 1.006 V reference. Pin 17 connects to VCC for forced operation. C175 and C187 supply the bootstrap circuits. C176 and C188 bypass VCC. Each exposed pad 31 has six vias into its own negative copper area.

The [power model](../simulation/ltspice/README.md) approximates startup and switch losses. Verify regulation, noise, package temperature and loop stability under actual loads before classroom use.

## Startup and simultaneous loading

![Eight rail voltages and the bus relative to TP4 in full.cir](figures/rise.png)

In [full.cir](../simulation/ltspice/full.cir), SW1 turns on at 1 ms. The model releases the supervisor at 181 ms. Loads rise to 500 mA each between 251 and 252 ms. The source drops to 18.05 V at 260 ms and returns to 19 V at 265 ms. TP3 falls to 17.48 V relative to TP4 during the dip.

Over the last millisecond the jack supplies 2.018 A and 37.80 W. The socket delivers 35.00 W, or 92.6% of the jack power. As a check, eight perfectly regulated outputs would supply 2 × (15 + 12 + 5 + 3.3) V × 0.5 A = 35.3 W. The difference includes losses between the regulators and J2.

### Ripple and current peaks

The averaged model assumes that no channel trips. A [fixed-duty switching study](../simulation/ltspice/switching.csv) separately estimates ripple at 500 kHz on an 18.25 V bus. The highest simulated inductor peak is 1.47 A in L3. The raw -15 V reservoir varies by about 9.37 mV peak to peak. The test engineer must check inductance at temperature, effective capacitance at bias, loop stability and the minimum voltage at each ripple valley.

The negative converter carries current during only part of each cycle to deliver charge to the load. Its inductor can therefore carry considerably more than the 500 mA delivered at the pin. The unused capacity of the adapter does not raise the rating of an individual output.

## Board temperature without a heat sink

At 30 °C ambient, [passive.cir](../simulation/ltspice/passive.cir) represents the board as 851 copper cells, each 5 × 5 mm. The middle estimate uses 55% effective copper and a combined heat transfer coefficient of 11 W/(m²·K) over the projected area. The estimate assumes free air above and below the board.

| Load | Jack W | Socket W | Loss W | Peak board °C |
|---|---|---|---|---|
| Unloaded | 1.01 | 0.00 | 1.01 | 36.7 |
| Base | 15.02 | 13.65 | 1.37 | 39.1 |
| Analog | 16.36 | 14.95 | 1.41 | 39.3 |
| Digital | 16.98 | 15.47 | 1.51 | 40.0 |
| Eight at 500 mA | 37.80 | 35.00 | 2.80 | 48.4 |
| Higher losses | 38.99 | 34.88 | 4.11 | 57.3 |

Values round independently. As a check, 2.802 W / (0.185 m × 0.115 m × 11 W/(m²·K)) gives a 12.0 °C average rise at full load. The hottest cell includes U12. Its exposed pad connects to GND_IN through nine filled and copper-capped vias. Five more vias connect nearby copper. [Back copper fill](../verification/u12-copper.csv) covers 245.3 mm² of the 270.9 mm² window around U12. The model gives no extra cooling credit for the vias.

In the [higher-loss study](../simulation/ltspice/passive.csv), reducing the heat transfer coefficient to 9 gives 61.8 °C. Reducing effective copper to 30% at the original coefficient gives 62.5 °C. These are board estimates. Component junctions can run hotter.

The [sensor locations](../simulation/ltspice/passive.csv) reach 54.6 °C at U14, 53.8 °C at U15 and 52.0 °C at U16 in the higher-loss case. U14 has 5.4 °C of nominal trip margin. U12 has 2.7 °C of margin to the board limit. The thermal switches measure their own temperature, so a hotter location can exceed 60 °C before a switch trips.

**Continuous operation remains unqualified.** The test engineer must demonstrate all eight loads without cycling and a peak below 60 °C including uncertainty. Keep the thermal protection active throughout the test.

## Thermal shutdown and automatic restart

Each [TMP302ADRLR](https://www.ti.com/lit/ds/symlink/tmp302.pdf) can pull ENABLE low and shut down U12. On U14, U15 and U16, pin 6 (TRIPSET1) connects to THERM_BIAS and pin 1 (TRIPSET0) to GND_IN. Pin 4 (HYSTSET) connects to THERM_BIAS. Tables 1 and 2 specify a nominal 60 °C trip with 10 °C hysteresis. Each tripped switch holds the supply off until it cools to about 50 °C.

![LTspice thermal shutdown with overlapping U14 and U15 trips](figures/thermal.png)

In [thermal.cir](../simulation/ltspice/thermal.cir), U14 trips at 253 ms. U15 trips while U14 is hot. U14 releases at 284 ms, but U15 holds ENABLE low until 294 ms. C74 then charges. ENABLE crosses the modeled 2 V threshold at 313.2 ms. The imposed temperature ramps illustrate the sequence. They do not predict how long a physical board takes to cool.

The [12 simulated cases](../simulation/ltspice/thermal.csv) exercise each sensor alone and two together. TI lists ±2 °C trip accuracy. With a 58 °C trip, the higher-loss estimate at U14 leaves about 3.4 °C of margin before other uncertainties. Verify the actual thresholds and hysteresis on a separate temperature-controlled setup.

**Power can return without pressing SW3.** Automatic restart requires SW1 on, valid input and no other shutdown request. A stored overcurrent fault still requires reset while AUX5 stays powered. Disconnect all sources and verify discharge before handling the wiring.

## The Rev B tester and its return cable

**Never plug the Rev B tester directly into Rev 7.** Two tester sense contacts would touch live rails. The test engineer uses an inspected cable or a dedicated eight-channel load fixture. The cable is optional for the owner.

| Supply socket | Tester contact | Function |
|---|---|---|
| J2.1, .2, .3 | P2.1, .2, .3 | -15, -12 and -5 V |
| J2.4 | Insulated breakout | -3.3 V, separate load to J2.5 |
| J2.5 | P2.4 and P2.7 | Separate sense leads to TST6 and TST3 |
| J2.5 | P3.1 through P3.4 | Load return to TST10 |
| J2.6, .7 | P2.5, .6 | +3.3 and +5 V |
| J2.8, .9 | P2.8, .9 | +12 and +15 V |

Both sense leads start at the cable side of J2.5. A missing P3 return can leave idle readings plausible. Check all thirteen contacts and the load return separately with the fixture disconnected. Check the eleven branch resistances before applying power.

| Model | Closed tester switches | Negative 3.3 V output |
|---|---|---|
| [Base](../simulation/ltspice/base.cir) | 1, 3, 4, 6, 7, 9, 10 | Unloaded |
| [Analog](../simulation/ltspice/analog.cir) | 1, 2, 3, 9, 10, 11 | Unloaded |
| [Digital](../simulation/ltspice/digital.cir) | 1, 3, 4, 5, 6, 7, 8, 9, 10 | Unloaded |

Use the [tester model](../simulation/ltspice/tester.inc) for branch values and connections. A reading from TST9 to TST10 should be negative. Compare it with the voltage from J2.1 to J2.5 to check cable loss. Keep the two sense nodes separate from TST10.

The test engineer must use a separate load bank for simultaneous 500 mA qualification. The three tester combinations do not exercise that condition. Change fixture connections only after discharge.

## Finding the test points

![Component-side probe locations with J1 at left](figures/probe-map.png)

Each numbered square is a 1.4 mm exposed pad. The [printable map](../renders/probe-map.pdf) and [coordinates](../verification/probe-pads.csv) use the component side. The contact center is the small circle on the map. Use the unloaded board and the bench precautions on the following pages. Fit insulated differential probes with all power removed.

| Rail | Reservoir | Socket net | Connector |
|---|---|---|---|
| +15 V | TP7 | TP15 | J2.9 |
| +12 V | TP8 | TP16 | J2.8 |
| +5 V | TP9 | TP17 | J2.7 |
| +3.3 V | TP10 | TP18 | J2.6 |
| -3.3 V | TP11 | TP19 | J2.4 |
| -5 V | TP12 | TP20 | J2.3 |
| -12 V | TP13 | TP21 | J2.2 |
| -15 V | TP14 | TP22 | J2.1 |

Measure these pads relative to TP4. Keep TP2 and TP29 on the input side of the filter. **Never join the two return systems through test equipment.** Do not connect loads to test pads.

## Tracing a missing output

Record any red indicators before removing power. Follow the isolation and discharge procedure in the bench section before attaching probes. Keep protective earth intact. Use high-impedance differential inputs and insulated contacts. A meter can miss shutdown events. Capture the sequence if the output disappears.

| Pad | Signal | Check |
|---|---|---|
| TP1 | Fused inlet | About +19 V relative to TP2 with adapter present |
| TP3 | Bus | Switched supply relative to TP4 |
| TP5, TP6 | U8 input and output | Compare to TP4 on the +15 V path |
| TP23 | AUX5 | About +5 V relative to TP29 |
| TP24 | V_ZERO | About +0.996 V at 5 V bias |
| TP25 | THRESH | Compare with the four SW2 values |
| TP26 | RESET_N | Low during reset, high after the delay |
| TP27 | KILL | Q6 pulls low on a stored trip |
| TP28 | ENABLE | Low inhibits U12 |
| TP29 | GND_IN | Same net as TP2 |

Use TP29 for TP23 through TP28. Observe the control signals without driving them. If TP1 is present but TP3 never rises, check AUX5, RESET_N and ENABLE before suspecting all eight converters.

For a missing +15 V rail, trace TP7, TP5, TP6, TP15 and J2.9 in that order relative to TP4. If TP5 is high and TP6 stays low, inspect U8 and its fault indicator. If TP15 is correct but the breadboard reads low, check the socket, jumper and return. A stored fault can remove every output, so check LED10 through LED17 before assigning a cause.

## Bench tests and release conditions

**Engineering hold.** The assembler supplies a fully populated board with factory inspection and a brief no-load voltage check. The owner performs the remaining bench tests, including temperature. The [test record](../verification/supplier-test-record.md) separates these responsibilities. No hardware results are available.

### Before handling or changing the fixture

Turn SW1 and all loads off, deenergize the bench source, unplug J1 and disconnect USB and all other supplies. Check TP1, C61, C70, AUX5 and the switched input relative to TP2. Check TP3, C64 and each output relative to TP4. Wait until every magnitude falls below 0.5 V and the load bank cools. Never short a capacitor to discharge it.

### First article

Inspect pad orientation, via fill and solder joints. Verify the jack, selector positions, reset contact, shunt sense paths and return continuity without power. Check every negative local ground for isolation from the supports. Use the [fabrication files](../jlcpcb/README.md) and [pad netlist](../19v-8rail-rev7-kicad-netlist.net).

With SW1 off and loads disconnected, start with an isolated DC source at zero volts and a 0.10 A current limit. Raise voltage gradually. Stop for sustained limiting, wrong polarity, unexpected output or heating. Confirm the bias supply and supervisor delay before enabling the bus under a reviewed current budget.

Use programmable loads with independent limits. Check all eight trip paths on every setting. Record maximum current, voltage decay, stored energy, shutdown of the other rails, reset and restart behavior. Never use a blind short. Stop for oscillation, smoke, unexpected restart, excessive voltage or any temperature limit.

### Acceptance

The test engineer must verify the actual adapter, all fitted parts, control labels and protective guard. Repeat load tests at 30 °C in still air with the final supplier-installed supports. Record the hottest board location and package temperatures. Stop at 60 °C board temperature or a lower applicable component limit. A thermal trip during normal loading fails the test.

[Simulation assumptions](../simulation/ltspice/README.md) and [design checks](../verification/release-checks.txt) identify what the files cover. Keep the board out of classroom use until the open items are resolved.
