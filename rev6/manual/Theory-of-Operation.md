# Breadboard power supply with eight rails

Theory of operation • Rev 6 supply and Rev B load tester

Dave Biersach

Prototype for engineering review. The supplier must complete the [bench tests](#p45) before release. No continuous rating or enclosure fit has been established.

## Contents

### 1   Supply and sockets

- [Powering analog and digital circuits](#p3)
- [Choosing a bench power supply](#p4)
- [Pin limits and the power budget](#p5)
- [Current, power and energy](#p6)
- [The 12 V DC adapter](#p7)
- [Reading the drawings](#p8)

### 2   Input protection and conversion

- [Power supply block diagram](#p9)
- [J1, F1 and the unswitched input](#p10)
- [U12 controls charging and input current](#p11)
- [Input noise and filtering](#p12)
- [U1 • the +5 V buck converter](#p13)
- [U1 feedback and the 3.3 V branch](#p14)
- [U11 • protection for the +5 V output](#p15)
- [U3 • the +15 V boost converter](#p16)
- [U8 • the +15 V output switch](#p17)
- [U4 and U7 • inverting converters](#p18)
- [Comparison of the two inverters](#p19)
- [U5 and U6 • the ±12 V linear regulators](#p20)
- [Output filters, protection and indicators](#p21)
- [Copper paths and mounting holes](#p22)
- [Why the inverters start at different times](#p23)

### 3   LTspice studies

- [What LTspice models](#p24)
- [How much current reaches the jack?](#p25)
- [Cable inductance and the damping resistor](#p26)
- [The switched bus and the seven outputs](#p27)
- [Timing and voltage margins](#p28)
- [Switching on the tester branches](#p29)
- [Power delivered to the tester](#p30)
- [Voltages at the seven live posts](#p31)
- [A sudden change in the Digital load](#p32)
- [Switching ripple and a supply dip](#p33)

### 4   Heat and model limits

- [How much heat does the input switch save?](#p34)
- [Heat inside the Hammond case](#p35)
- [Cooling and enclosure decisions](#p36)
- [Checking the controller models](#p37)
- [The −5 V rail in the TI model](#p38)
- [What can still go wrong](#p39)

### 5   Rev B load tester

- [The Rev B resistive load tester](#p40)
- [Load current and voltage sensing](#p41)
- [Switches, test points and loads](#p42)
- [Series and parallel load resistors](#p43)
- [Tester supports, guard and switch masks](#p44)

### 6   Supplier test procedure

- [Test sequence and stop conditions](#p45)
- [1   Check the tester with power off](#p46)
- [2   Locate the supply test points](#p47)
- [3   Check the input and first start](#p48)
- [4   Connections and checks without a load](#p49)
- [5   One switch at a time](#p50)
- [6   Permitted load combinations](#p51)
- [7   Record regulation and efficiency](#p52)
- [8   Oscilloscope connections](#p53)
- [9   Measure ripple and headroom](#p54)
- [10   Capture startup and load steps](#p55)
- [11   Thermal tests and acceptance criteria](#p56)

### 7   Amplifier examples

- [Choosing supply voltages for an amplifier](#p57)
- [LM358P • sensor voltage buffer](#p58)
- [TL072CP • amplifying a bipolar signal](#p59)
- [LM741 • inverting a DC voltage](#p60)

### Appendix   Design records and drawings

- [Design records and component data](#p61)
- [Rev 6 assembly locator](#p62)
- [Rev 6 supply schematic](#p63)
- [Rev B tester schematic](#p64)

## Chapter 1 • Supply and sockets

<a id="p3"></a>

### Powering analog and digital circuits

Imagine a sound level meter with a microphone, an amplifier and a 3.3 V microcontroller. The microphone signal swings above and below ground. The microcontroller’s analog input accepts voltages only between ground and a positive limit.

The amplifier can use positive and negative supplies to reproduce both halves of the waveform. The circuit then has to shift the signal into the range the microcontroller can read. A 5 V display needs a supply of its own. Each line that distributes one of these voltages is a rail.

![The 12 V adapter plugs into the left side of the Rev 6 board. The output sockets are on the right.](../renders/rev6-3d-front-left.png)

_The 12 V adapter plugs into the left side of the Rev 6 board. The output sockets are on the right._

#### Seven output voltages and a common ground

The Rev 6 design takes direct current (DC) from one isolated 12 V adapter and supplies seven fixed voltages. The eighth rail is their common ground, the 0 V reference. One board can power an amplifier at ±15 V, a filter at ±12 V and a microcontroller at +3.3 V as long as the loads stay within the [limits on page 5](#p5).

Before connecting the experiment, the test engineer can plug the Rev B tester into the same sockets. Its switches let the engineer change the load on one output and watch what happens to the others.

> Both boards are prototypes. The design files specify the parts and connections. Calculations and simulations help the engineer plan the tests. Only measurements on the assembled boards can establish continuous current ratings.

<a id="p4"></a>

### Choosing a bench power supply

A supply marked ±12 V gives you two outputs, +12 V and −12 V relative to ground. If a circuit also needs ±15 V, check whether the supply offers both pairs at once. On some models a switch selects one pair or the other.

#### Output voltages available from four designs

| Design | Available outputs | Practical limitations |
| --- | --- | --- |
| Sunhayato SRX-42PS | +5 V with a switch selecting ±12 V or ±15 V | A circuit that needs ±12 V and ±15 V at the same time requires a second supply. |
| Digilent Analog Discovery Studio | Fixed ±12 V, +5 V and +3.3 V, plus two programmable supplies reaching ±5 V | The fixed outputs include ±12 V but omit ±15 V. |
| Analog Devices MAXREFDES1316 | Universal Serial Bus (USB) input, +5 V and three adjustable outputs | The negative output reaches −11 V, short of the −12 V some circuits need. |
| Rev 6 prototype | ±15 V, ±12 V, ±5 V and +3.3 V from one 12 V input | All seven voltages are available at once, but the outputs share a ground and cannot be adjusted. |

#### When fixed voltages are useful

A lab that works mainly with microcontrollers may need only +3.3 V and +5 V. The three negative outputs would add cost and take up space. For a modular synthesizer, the deciding factor may be how much current all the modules draw together at ±12 V.

Fixed outputs save time in a teaching lab where each class builds the same circuit. If you work on a variety of prototypes, you may prefer two adjustable outputs, each with its own meter and current limit. [Appendix B](#p61) links to the specifications for the three commercial examples.

> Seven voltages give you 21 different pairs, even before you count ground. A misplaced jumper can put 15 V on a logic input. During startup, a signal from a circuit that already has power can feed current into a chip still waiting for its own supply.

<a id="p5"></a>

### Pin limits and the power budget

With the components facing you and the jack on the left, pin 1 is at the bottom of J2. GND marks ground. The DC range gives the lowest and highest acceptable voltages for initial tests in open air.

| J2 pin | Output | DC range (V) | Test limit (A) | Nominal W | Ripple (mVpp) |
| --- | --- | --- | --- | --- | --- |
| 1 | −15 V | −15.75 to −14.25 | 0.50 | 7.50 | 100 |
| 2 | −12 V | −12.60 to −11.40 | 0.10 | 1.20 | 50 |
| 3 | −5 V | −5.25 to −4.75 | 0.50 | 2.50 | 50 |
| 4 | GND | Reference | See below | N/A | N/A |
| 5 | +3.3 V | +3.135 to +3.465 | 0.25 | 0.825 | 33 |
| 6 | +5 V | +4.75 to +5.25 | 0.50 | 2.50 | 50 |
| 7 | GND | Reference | See below | N/A | N/A |
| 8 | +12 V | +11.40 to +12.60 | 0.10 | 1.20 | 50 |
| 9 | +15 V | +14.25 to +15.75 | 0.50 | 7.50 | 100 |

> At their individual test limits, the seven loads would draw 23.225 W at nominal voltage. The board’s total must stay below 20 W. None of these limits establishes a continuous rating for the board or its contacts.

#### Current and power limits for simultaneous loads

A wire, contact or breadboard strip can carry too much current even when each output stays within its limit. The return current can divide unevenly among the six ground contacts at J2.4, J2.7 and J3.1 through J3.4. The design gives no separate current rating for each ground contact.

Three pairs of outputs share circuitry. Add the current magnitudes within each pair (+5 V and +3.3 V, +15 V and +12 V, −15 V and −12 V). Each sum must stay below 1 A, even if the individual limits change.

The nominal power column uses each labeled voltage and its individual current limit. For a real load, multiply the magnitudes of the measured voltage and current on each output. Add the results and allow for measurement uncertainty. The total must stay below 20 W.

Input power at J1 must stay below 30 W, or less than 2.50 A at 12.00 V, even though the isolated, regulated 12 V, 3 A adapter can supply 36 W.

Ripple is the repeated variation in voltage. The test engineer measures it in millivolts from peak to peak (mVpp) with a 20 MHz bandwidth and investigates readings above the table values. Your circuit may need tighter limits.

<a id="p6"></a>

### Current, power and energy

A resistor converts electrical energy into heat. The power it dissipates tells you how fast that happens. Multiply the voltage across the resistor by the current through it to find the power in watts.

#### Power dissipation in tester resistor R5

On the Rev B tester, closing S4 connects R5, a resistor of 22 ohms (Ω), between +5 V and ground. A volt is one joule per coulomb of charge. An ampere is one coulomb per second. When you multiply the two, the coulombs cancel, leaving joules per second, or watts.

| Quantity | Calculation | Meaning |
| --- | --- | --- |
| Current | I = V/R = 5/22 = 0.227 A | About 227 mA passes through R5. |
| Power | P = VI = 5 × 0.227 ≈ 1.14 W | This becomes heat in the resistor. |
| Energy in 60 s | E = Pt ≈ 1.136 × 60 = 68.2 J | R5 converts about 68 joules into heat in one minute. |
| Power with 5% more voltage | P = V²/R = 5.25²/22 = 1.25 W | At constant resistance, power rises by 10.25%. |

#### Power dissipation on the negative rail

S7 connects tester resistor R9 (22 Ω) between ground and −5 V. Current flows from 0 V toward −5 V. If we count current from the rail toward ground as positive, the current here is negative. Multiply it by the negative voltage and you get positive power. With S4 and S7 closed, the return currents can cancel at plug P3 while the two resistors still dissipate about 2.27 W.

#### Calculating efficiency

Suppose the tester draws 15 W and the input meter reads 12.0 V at 1.50 A. The board takes in 18 W, so its efficiency is 15/18, or about 83%. The supply and its connections dissipate the remaining 3 W as heat. The tester itself converts the full 15 W into heat. A meter at the wall would also register losses in the adapter.

> The prefix k means a thousand. The smaller units use m for a thousandth, µ for a millionth, n for a billionth and p for a trillionth. For example, 100 nF equals 0.1 µF and 10 kΩ equals 10,000 Ω.

<a id="p7"></a>

### The 12 V DC adapter

The enclosed adapter converts household alternating current (AC) to 12 V DC. It also isolates the bench circuit from the mains, so the two sides have no direct electrical connection. The supply board receives that voltage through the barrel plug.

#### How a transformer transfers energy

The simplest transformer has two coils of wire called windings. A changing current in the first winding, the primary, creates a changing magnetic field. That field induces a voltage in the second winding, the secondary, even though no wire joins the two. In an ideal transformer, a secondary with half as many turns as the primary produces half the voltage and can deliver twice the current at the same power.

Steady DC cannot maintain that changing field. A conventional supply uses the alternating current from the mains to drive the transformer. A diode conducts much more readily in one direction than the other. Four diodes in a bridge steer both halves of each cycle so they charge a capacitor with the same polarity. At 60 Hz the capacitor receives 120 charging pulses per second and supplies the load between pulses.

#### Switching adapters

A switching adapter first converts AC to DC, then switches the current through a winding at high frequency. In a flyback converter, for example, the magnetic field stores energy while the switch conducts and transfers it to the isolated secondary when the switch opens. A diode and capacitor provide DC to the load, and a feedback circuit senses the output voltage and adjusts how much energy each cycle transfers.

The internal circuit depends on the adapter. The supplier must provide a certified, isolated, regulated 12 V DC source rated for 3 A with a suitable 5.5 × 2.1 mm plug. The center contact must be positive. Keep the adapter closed.

#### Isolation and filtering on the Rev 6 board

The adapter provides the isolation. On Rev 6, L1 through L4 each store energy in one winding, and L6 filters the input. L5 has two windings that share a magnetic field, but current can flow straight through each one. L5 filters noise without isolating the board from the adapter.

> Never substitute a 12 V AC transformer, a laptop adapter or an unregulated source. Plugs of the same size can carry different voltages and polarities. The input circuit stays live when SW1 is off.

<a id="p8"></a>

### Reading the drawings

On a schematic, a net is a set of points that connect electrically. If two wires carry the same net name on the supply schematic, copper on the board joins them even when the drawing shows them far apart.

#### Finding a component on the board

Find R1 on each of the two schematics at the end of the guide. On the supply, R1 helps set a voltage. On the tester, R1 draws current from +15 V. Each board has its own assembly drawing and bill of materials (BOM). Use the label to find the part on the drawing and its value and exact part number in the BOM.

| Mark | Meaning | What to look for |
| --- | --- | --- |
| R, C, L | Resistor, capacitor, inductor | A value and the two nets it joins |
| D, LED, Q | Diode, light emitting diode (LED), transistor | Direction, polarity and pin names |
| F, FB | Fuse, ferrite bead | Both go in series with a circuit. On an integrated circuit (IC) pin, FB means feedback. |
| U, J, P | IC, jack or socket, mating plug | J2.6 means pin 6 of connector J2. |
| SW, S, TP, TST | Switches and measurement points | TP4 connects to supply ground, while TST4 connects to +5 V on the tester. |

#### Energy storage and feedback

A capacitor stores energy in an electric field. When a load briefly draws more current than the supply provides, charge leaves the capacitor and its voltage falls. For constant current, the voltage change equals current × time / capacitance. A deficit of 0.1 A for 10 µs lowers the voltage on 10 µF by about 0.1 V.

An inductor stores energy in a magnetic field. Applying 5 V across an ideal 10 µH winding for 1 µs changes its current by 0.5 A. Interrupting the current abruptly can produce a large voltage across the winding.

A transistor lets a small signal control a larger current. An IC combines transistors into switches, detectors and amplifiers. A regulator uses negative feedback when it compares a sample of its output with a stable reference and adjusts the output to reduce the difference.

> Follow +5V_PRE on the supply schematic. It joins L1, C7, C8, R1, C6, C11, the input of U2 and one end of FB1. If FB1 opens, U2 can still receive power even though the +5 V socket loses its supply.

## Chapter 2 • Input protection and conversion

<a id="p9"></a>

### Power supply block diagram

Start at an output on the right and follow the arrows backward to find its converter. Outputs that lead back to the same converter share its current capacity. Each load also needs a path through ground to complete the circuit.

![Four switching converters supply seven outputs. Three outputs also pass through linear regulators. PRE marks a raw output, FLT a filtered connection and SW a switched supply.](figures/tree.png)

_Four switching converters supply seven outputs. Three outputs also pass through linear regulators. PRE marks a raw output, FLT a filtered connection and SW a switched supply._

#### Why the ±12 V regulators need more than 12 V

The cable, resettable fuse and U12 each drop some voltage. That leaves less than 12 V for a linear regulator that can only reduce the voltage further. A boost converter solves this problem by raising the voltage to about +15 V first. U5 can then hold its output at +12 V. On the negative side, U6 uses the same principle to produce −12 V.

#### Which outputs share protection

When output switch U8 opens, it cuts power to both +15 V and +12 V. U11 protects the external +5 V output, but U2 draws power before U11 and can continue to supply +3.3 V. Likewise, U6 draws power before F3, so an open F3 can leave −12 V available.

> A rail name ending in SW identifies a switched supply. A converter pin labeled SW carries rapid voltage pulses. Never connect an experiment to that pin.

<a id="p10"></a>

### J1, F1 and the unswitched input

An isolated 12 V DC adapter connects to the 5.5 × 2.1 mm barrel jack. J1 pin 1 takes the positive center contact to F1. Pins 2 and 3 connect to GND_IN. The sleeve carries current back to the adapter. SW1 controls a low current signal.

#### What stays live with SW1 off

TP1 connects to +12V_FUSED between F1 and U12. TP2 connects to GND_IN. The 3 A hold rating of the resettable fuse F1 applies under specified conditions. Its resistance rises as it heats during sustained overload. A microsecond pulse can pass before the part warms appreciably.

| Part | Connection and purpose |
| --- | --- |
| D2, SMBJ13CA | A bidirectional transient voltage suppressor (TVS) across TP1 and TP2 absorbs short spikes. Its 13 V standoff rating leaves little margin for an incorrect adapter. |
| C61, 1 µF | A short path to GND_IN at U12 pin 5 supplies high frequency current. |
| R56 and C70 | A 1.5 Ω ±5% surge resistor in series with 10 µF damps cable ringing. Once the capacitor charges, the resistor draws almost no DC current. |
| SW1 | Pins 1 and 2 connect the input to R52 in the ON position. Pin 3 has no external connection. R53 and R54 pull the enable input down when SW1 opens. |

#### Why the jack can see more than 3 A

The adapter can store charge in its output capacitor. A sudden connection lets that capacitor discharge into C61 and C70 before the adapter control loop responds. U12 lies downstream of these components. The [input traces](#p25) show how much current bypasses U12.

> Use only a regulated isolated 12 V DC, 3 A source, center positive. Deenergize the source before connecting or removing the plug. Never use the jack as a switch. Follow the [discharge procedure](#p45) before moving any connection.

<a id="p11"></a>

### U12 controls charging and input current

U12 connects pin 5 to pin 6 through two internal power transistors. These can interrupt current in either direction. Pin 6 supplies +12V_SW. D15 has its cathode on this net and its anode at GND_IN to limit negative excursions when current in L6 changes abruptly.

#### Protection settings on the TPS259470ARPWR

R52, R53 and R54 form a 447 kΩ chain from SW1 to GND_IN. Pin 1 senses the voltage across the lower 57 kΩ. Pin 2 senses the voltage across the bottom 39 kΩ. The [TI data sheet](https://www.ti.com/lit/ds/symlink/tps25947.pdf) gives a typical rising threshold of 1.20 V on each input.

| Setting | Nominal calculation | What it controls |
| --- | --- | --- |
| Pin 1, EN/UVLO | 1.20 V × 447 / 57 = 9.41 V | Enables the input as voltage rises. |
| Pin 2, OVLO | 1.20 V × 447 / 39 = 13.75 V | Disconnects the output on excessive voltage. |
| Pin 9, ILM | 3334 / 1300 ≈ 2.56 A | R55 sets the normal current limit. The limit falls at low output voltage. |
| Pin 7, DVDT | 2000 / 2200 ≈ 0.91 V/ms | C69 sets the rise rate. A 12 V rise takes about 13.2 ms. |

Pin 8 returns to GND_IN. Pins 3, 4 and 10 are open. There is no external blanking capacitor on ITIMER. The part can retry automatically. Its comparator hysteresis, resistor tolerances and pin leakage affect the trip points. Neither threshold specifies a permissible operating voltage.

#### Reverse current and recovery

The input switch replaces the series Schottky diode. See the [loss comparison](#p34). A charged output reduces the allowable reverse voltage. A cable transient can exceed that limit even when a reversed DC source appears tolerable.

> Overvoltage recovery on the TPS259470A can bypass the controlled ramp. Do not test by reversing a live plug, applying a higher voltage adapter or forcing a short. Disconnect all sources and verify discharge before reconnecting.

<a id="p12"></a>

### Input noise and filtering

Switching converters draw current in pulses. Without an input filter, those pulses can travel along the adapter cable and interfere with nearby equipment.

![The two windings of L5 share a magnetic core. One winding connects TP2 to TP4 inside the filter.](figures/filter.png)

_The two windings of L5 share a magnetic core. One winding connects TP2 to TP4 inside the filter._

#### Noise between the two conductors

Load current travels out on one wire and back on the other. Noise between those wires is called differential noise. C53 (10 µF) gives those pulses a short path between +12V_SW and GND_IN, while L6 (2.2 µH) opposes rapid changes through the cable. C54 (10 µF) provides another short return path at +12V_LC. These three parts form a pi filter, named for its shape on the schematic.

#### Noise traveling along both conductors

At high frequencies, current can travel in the same direction on both wires and return through stray capacitance to nearby objects. The magnetic fields from these currents reinforce each other in L5, while the fields from normal load current largely cancel. The TDK ACM7060 choke uses that difference to suppress noise shared by both wires, called common mode noise. Impedance describes how strongly a part opposes current at a particular frequency. The 700 Ω rating for L5 applies at high frequency. Its DC resistance is much lower.

One winding of L5 connects pins 1 and 4 to feed +12V_BUS at TP3. The other connects pins 2 and 3 between GND_IN and board ground at TP4. C1 (100 µF, 35 V) stores charge across the filtered bus. Ceramic capacitors at each converter keep the shortest pulses close to the chip. C64 cannot replace C1 because L6 and L5 separate them.

> If a grounded instrument or computer cable connects the jack sleeve directly to J3, noise can bypass one winding of L5.

<a id="p13"></a>

### U1 • the +5 V buck converter

Dropping 12 V to 5 V at 0.5 A in a linear regulator would turn 7 V × 0.5 A = 3.5 W into heat. U1, a TPS54302, reduces that loss by switching the input to an inductor. Its two internal switches take turns conducting. This arrangement is called a synchronous buck converter.

![At 400 kHz each cycle takes 2.5 µs. In this ideal example, current through L1 changes gradually and never reaches zero, even as the switch voltage changes abruptly.](figures/buck.png)

_At 400 kHz each cycle takes 2.5 µs. In this ideal example, current through L1 changes gradually and never reaches zero, even as the switch voltage changes abruptly._

#### Current through L1 during a switching cycle

When the upper switch closes, it connects the input (VIN, pin 3) to the switching node (SW, pin 2), bringing SW close to the bus voltage. Current rises through L1 (10 µH) into +5V_PRE. Any excess current charges C7 and C8 (22 µF each). C2 and C3 (10 µF each) and C5 (100 nF) supply the pulse locally between VIN and GND pin 1.

When the upper switch opens, the lower switch brings SW close to ground. Current continues from ground through the lower switch and L1 to the load and back to ground. The voltage across L1 reverses, so its current falls and the output capacitors supply any shortfall. The lower transistor carries current that would otherwise flow through a diode.

#### Duty cycle and gate drive

The duty cycle is the fraction of each cycle that the upper switch conducts. In steady operation L1 ends each cycle at the same current it started with, so its average voltage is nearly zero. Ignoring losses, the duty cycle is Vout/Vin. For a 5.066 V target and an 11.6 V bus, that gives about 44%. At light loads U1 can skip pulses.

The upper transistor needs a gate voltage above SW to turn on. C4 (100 nF) connects the gate driver supply (BOOT, pin 6) to SW. It charges while SW is low. When SW rises, C4 lifts the supply for the upper gate driver with it. R41 (178 kΩ) and R42 (27 kΩ) divide the bus voltage at the enable input (EN, pin 5) so U1 waits for the bus to rise before switching.

<a id="p14"></a>

### U1 feedback and the 3.3 V branch

If the load draws more current, the voltage after L1 starts to fall. U1 senses that change and increases the energy it delivers to the output.

#### Setting the output to 5.066 V

Supply resistor R1 (75 kΩ) connects +5V_PRE to FB pin 4, and R2 (10 kΩ) connects FB to ground. Together they divide the output voltage by 8.5. U1 adjusts its switching to keep FB near 0.596 V, which sets the output to 0.596 × (1 + 75/10) = 5.066 V.

C6 (100 pF) across R1 lets FB respond quickly to a change in voltage without altering the DC ratio. U1 senses the voltage before FB1 and U11. If either part drops more voltage under load, U1 cannot detect that loss at J2.

#### How U2 supplies +3.3 V

U2, an LDL1117S33R linear regulator, takes power from +5V_PRE at pin 3. An internal amplifier compares the output with a reference and controls a transistor in series with the load. If the voltage falls, the transistor conducts more until the output recovers or U2 reaches its limits. Pin 1 connects to ground. Pin 2 and the tab feed +3V3_OUT at J2.5.

| Part | Value | Reason for its location |
| --- | --- | --- |
| C11 | 4.7 µF, 16 V | C11 supplies current near the input. The engineer must verify at least 1 µF of effective capacitance at operating voltage and temperature. |
| C12 and C13 | 10 µF and 100 nF | These capacitors stabilize the output and provide a short path for rapid changes in current. |
| C63 | 22 µF | C63 supplies charge near the socket because the inductance of the tracks slows changes in current from U2. |

> U2 draws power before U11. An external source at J2.5 can drive current into U2 because this branch has no switch to block it. At 250 mA the transistor in series with the load dissipates about (5.066 − 3.3) × 0.25 = 0.44 W in addition to the power U2 needs to operate.

<a id="p15"></a>

### U11 • protection for the +5 V output

A USB cable can supply power to a circuit even when the circuit’s power switch is off. In a simple buck converter, that current can flow back through the inductor and a diode inside the switching transistor to the rest of the supply.

#### Filtering and reverse current protection

FB1, a ferrite bead between +5V_PRE and +5V_FLT, absorbs some of the noise at high frequencies. C9 (22 µF) and C10 (100 nF) connect the filtered side to ground. R51 (2.2 kΩ) discharges the capacitors and provides a path for leakage current. The filtered voltage reaches U11 at pin 5.

U11 is a TPS259470A electronic fuse, or eFuse. Its two MOSFETs face opposite directions so their internal diodes cannot carry current all the way back to the input. The controller turns the switches off to block reverse current. Pin 6 supplies J2.6, where C62 (22 µF) and C68 (100 nF) supply brief current pulses. Pin 8 connects to ground.

| Control | What it does |
| --- | --- |
| R47, R48, R49 | The 33 kΩ, 5.1 kΩ and 10 kΩ resistors form a divider. Pin 1 senses the voltage across 15.1 kΩ and pin 2 across 10 kΩ. With a reference near 1.20 V, U11 enables at about 3.82 V and detects overvoltage near 5.77 V as the input rises. |
| R50 at pin 9 | With 2.2 kΩ the typical current limit is 3334/2200 = 1.52 A, well above the external test limit of 0.50 A. |
| C67 at pin 7 | With 4.7 nF the output rises about 0.426 V/ms, taking roughly 11.9 ms to reach 5.066 V. |
| Pins 3, 4, 10 | The board leaves AUXOFF and the fault output unused. Leaving ITIMER open gives the shortest response. U11 can restart automatically. |

#### Why USB power must stay disconnected

U11 can still pass leakage current or a brief reverse pulse. Current can also flow forward into a USB supply at a lower voltage. D13, an SMBJ5.0A across J2.6 and ground, absorbs short spikes within its rating. Use only one power source and physically isolate the USB power conductor (VBUS).

<a id="p16"></a>

### U3 • the +15 V boost converter

U3, a TPS55340, produces a voltage higher than the bus voltage. It stores energy in L2 during one part of the cycle. During the other part, L2 releases that energy through D3 and its voltage adds to the bus voltage.

![Both drawings show the same inductor. While L2 stores energy, the capacitors supply the load. When D3 conducts, L2 helps recharge them.](figures/boost.png)

_Both drawings show the same inductor. While L2 stores energy, the capacitors supply the load. When D3 conducts, L2 helps recharge them._

#### Current through L2 and D3

L2 (10 µH) connects to the bus. When the transistor in U3 pulls SW pins 1, 15 and 16 low, current rises through L2. D3, an SS34 Schottky diode, prevents the output capacitors from discharging through the transistor. When the transistor turns off, current through L2 must keep flowing. The voltage at SW rises above the output voltage until D3 conducts into +15V_PRE at TP5.

With continuous current through L2, the ideal duty cycle is 1 − Vin/Vout, or about 23% for 11.6 V in and 15.117 V out. The load draws 6 W at 15 V and 0.4 A. Even a perfect converter would need about 0.52 A from an 11.6 V bus to deliver that power.

#### Timing, startup and bypass capacitors

C14 and C15 (10 µF each) supply current pulses at VIN pin 2. EN pin 3 follows the bus, while supply resistor R5 (75 kΩ) sets the frequency at FREQ pin 9. Grounding SYNC pin 5 selects internal timing. C18 (100 nF) at the soft start input (SS, pin 4) slows the rise of the target voltage. Analog ground (AGND, pin 6), power grounds 11 to 13, exposed pad 17 and reserved pins 10 and 14 all connect to board ground.

C19 (220 µF polymer), C20 and C21 (22 µF each) and C56 (100 nF) connect between TP5 and ground. C19 supplies the load while D3 is off, and the smaller capacitors reduce rapid voltage changes.

> Even when U3 stops switching, current can flow from the bus through L2 and D3. If TP5 reads close to the bus voltage instead of about 15 V, that path may account for the reading.

<a id="p17"></a>

### U8 • the +15 V output switch

Since current can reach TP5 even when U3 is idle, U8 keeps the load disconnected until the voltage rises far enough to supply it.

#### Feedback and compensation at U3

Supply resistors R3 (113 kΩ) and R4 (10 kΩ) divide the voltage at TP5 for pin 8 of U3. With a 1.229 V reference, the target is 1.229 × 12.3 = 15.117 V. Both resistors have a tolerance of 0.1% to keep that voltage precise enough for the +12 V regulator as well.

R6 (5.1 kΩ) and C16 (100 nF) connect in series from COMP pin 7 to ground. At high frequencies C17 (100 pF) bypasses the pair. These parts set how quickly the amplifier corrects an error. This adjustment, called compensation, keeps the amplifier from responding too strongly to individual switching pulses.

#### How U8 (TPS25921A) controls the path from TP5 to TP6

| Connection | Operation |
| --- | --- |
| Pins 4, 5 and 1 | Pin 4 takes power from TP5, pin 5 supplies TP6 and pin 1 returns to GND. One internal transistor controls current to both +15 V and +12 V. |
| R15 and R16 | The 82 kΩ and 10 kΩ divider brings the enable input (ENUV, pin 3) to its typical threshold of 1.39 V when the input rises to about 12.79 V. |
| R17 and R18 | The 113 kΩ and 10 kΩ divider brings the overvoltage input (OVP, pin 8) to the same threshold at about 17.10 V. This allows a much wider range than ±5%. |
| R19 and C55 | The 113 kΩ resistor at ILIM pin 7 sets a limit near 1.19 A. The 4.7 nF capacitor at SS pin 2 sets a rise time near 14.85 ms. U8 can restart after thermal shutdown. |
| R33 and LED8 | When U8 detects low voltage, high voltage or overheating, the fault output (FLT, pin 6) draws current from TP5 through 10 kΩ and the red LED. Without power at TP5 the LED can stay dark during a fault. |

#### Connections at TP6

U5 draws power from TP6 before FB2. The bead feeds J2.9, where C22 (22 µF) and C23 (100 nF) connect to ground. If TP5 is normal but TP6 is low, the fault may lie in U8 or either load. If only J2.9 is low, the likely cause lies between TP6 and the socket.

<a id="p18"></a>

### U4 and U7 • inverting converters

A voltmeter subtracts the voltage at its black lead from the voltage at its red lead. With the black lead at TP4 and the red lead 15 V below it, the meter reads −15 V. U4 uses that lower voltage as its own ground.

![U4 and U7 each supply a load between board ground and a negative output. Each regulator connects its GND pin to its own raw negative output.](figures/invert.png)

_U4 and U7 each supply a load between board ground and a negative output. Each regulator connects its GND pin to its own raw negative output._

#### How a buck converter produces a negative voltage

Both inverters use a TPS54560. On U4 the VIN pin sits at +11.6 V and its ground pin at −15 V, so the chip has 11.6 V − (−15 V) = 26.6 V across it. U4 holds the far end of L3 at 15 V above its own ground. That end connects to board ground at 0 V, so the chip’s ground pin settles at −15 V.

When the switch closes, current flows from the bus through the upper transistor and SW pin 8, then through L3 to board ground. L3 stores energy while D4 blocks current and the output capacitors supply the load.

When the switch opens, current through L3 continues toward board ground. The voltage at SW falls below the raw negative rail until D4 conducts from that rail to SW. Current returns through L3, board ground and the load or capacitors, removing charge from the negative rail. U7 works the same way with L4 and D7.

#### Duty cycle and winding current

If the winding current never falls to zero, the ideal duty cycle is the output voltage magnitude divided by the sum of the bus and output magnitudes. On an 11.6 V bus, the −15 V converter gives 15/(11.6 + 15) ≈ 56%. The −5 V converter gives about 30%. The winding can carry much more current than the load because the diode delivers current during only part of each cycle.

> Never connect the ground clip of an oscilloscope that uses protective earth to pin 7 or exposed pad 9 of U4 or U7. Both points carry the negative voltage. The clip can short that rail to ground.

<a id="p19"></a>

### Comparison of the two inverters

U4 and U7 use the same pins for each function. Compare pin 3 first. Both chips delay startup. Each timing capacitor connects to that chip’s negative reference, which moves as the output develops.

| Function | U4 supplies −15V_PRE | U7 supplies −5V_PRE |
| --- | --- | --- |
| Bus to local ground | C27, C28 each 10 µF plus C65 100 nF | C41, C42 each 10 µF plus C66 100 nF |
| Bus to board GND | C29 10 µF | C43 10 µF |
| BOOT 1 to SW 8 | C30 100 nF | C44 100 nF |
| Power path | L3 10 µH and D4 SS36, 60 V | L4 10 µH and D7 SS34, 40 V |
| RT/CLK pin 4 | R7 200 kΩ to local return | R11 200 kΩ to local return |
| FB pin 5 | R8 178 kΩ from GND, R9 10 kΩ to −15V_PRE | R12 52.3 kΩ from GND, R13 10 kΩ to −5V_PRE |
| COMP pin 6 | R10 33 kΩ in series with C31 22 nF, paralleled by C32 100 pF | R14 10 kΩ in series with C45 22 nF, paralleled by C46 100 pF |
| Storage capacitors | C33 220 µF polymer, C34 and C35 each 22 µF | C47 220 µF polymer, C48 and C49 each 22 µF |
| Enable pin 3 | The internal current source charges C72 (22 nF) to enable U4. | R43 (178 kΩ) feeds R44 (27 kΩ) and C71 (100 nF) in parallel to −5V_PRE. |

#### Feedback relative to each negative output

Each regulator holds FB at 0.8 V above its own ground. The dividers set the magnitudes to 0.8 × (1 + 178/10) = 15.040 V and 0.8 × (1 + 52.3/10) = 4.984 V. Both outputs read negative relative to TP4, so the positive terminals of C33 and C47 connect to board ground.

#### Voltage ratings and startup

To find the voltage between input pin 2 and local ground, add the magnitudes of the bus and output voltages. This explains the 50 V input capacitors and the higher reverse rating of D4. The BOOT capacitors power the gate drivers, the timing resistors set the frequency and each compensation network returns to its own negative rail. As the output of U7 becomes more negative, its enable divider sees a larger voltage. U7 can therefore restart differently from U4.

<a id="p20"></a>

### U5 and U6 • the ±12 V linear regulators

Each linear regulator varies the current through a transistor in series with its load. The transistor conducts continuously, so the circuit needs no switching clock. As the input voltage approaches the output voltage, the regulator loses its ability to suppress disturbances.

| Function | U5 • L78M12CDT | U6 • MC79M12CDTRKG |
| --- | --- | --- |
| Input | Pin 1 from TP6, before FB2 | Pin 2 from −15V_PRE, before FB3 and F3 |
| Return and tab | Pin 2 and tab at GND | Pin 1 at GND. Tab is live at raw −15 V. |
| Input bypass | C24 330 nF | C38 1 µF |
| Output | Pin 3 to J2.8 | Pin 3 to J2.2 |
| Output bypass | C25 10 µF and C26 100 nF | C39 10 µF and C40 100 nF |
| Permanent load | R45 2.2 kΩ | R46 2.2 kΩ |

#### Minimum load at each output

R45 and R46 draw current even with the sockets empty so each regulator has a predictable minimum load. At 12 V each resistor draws 12/2200 = 5.45 mA and dissipates about 65 mW. Even if the voltage falls to 11.4 V and the resistance runs 1% high, each still draws about 5.13 mA.

#### Dropout and headroom

A regulator with 15 V in and 12 V out has 3 V of headroom. That difference between the input and output magnitudes lets the transistor adjust how much voltage it drops. When even a fully conducting transistor cannot hold the target, the regulator has reached dropout. The minimum headroom depends on the part, load and temperature. The initial check uses an input magnitude of 14.5 V.

Suppose TP6 averages +14.65 V and has 0.40 V of symmetrical ripple from peak to peak. Subtract half the ripple from the average. The minimum is +14.65 V − 0.20 V = +14.45 V, below the limit. For the negative input at C38, the highest signed voltage comes closest to zero. A peak of −14.45 V also fails the check.

> Each transistor dissipates about 0.30 W at 100 mA with 3 V of headroom, before accounting for the permanent load and operating current. A bare metal heat sink joining the tabs would short the raw negative rail to ground.

<a id="p21"></a>

### Output filters, protection and indicators

Each green indicator draws current from the rail it monitors. A rail can supply enough current to light the LED even when its voltage falls outside the allowed range. The test engineer measures voltage and ripple separately.

#### The negative outputs

FB3 feeds −15V_FLT, where C36 (22 µF) and C37 (100 nF) connect to ground. F3 carries the current to J2.1. On −5V_FLT, FB4 feeds C50 (22 µF) and C51 (100 nF), with F4 leading to J2.3. FB1 through FB4 each have a 3 A rating and an impedance of 220 Ω at 100 MHz. Their DC resistance is small, and their impedance changes with load.

F3 and F4 respond to sustained heating. Each PTC has a hold current of 1.5 A and a trip current of 3 A, so neither enforces the 0.50 A test limit. Both introduce some voltage drop. A fault in the raw converter or the U6 branch can bypass F3.

#### Protection against reversed polarity

D5, D6 and D8 connect their cathodes to ground and their anodes to −15V_PRE, −12V_OUT and −5V_PRE respectively. They conduct if those points rise far enough above ground. D9 through D12 have grounded anodes and cathodes at +12 V, +15 V, +5 V and +3.3 V respectively. They conduct if a positive output falls far enough below ground. All seven SS34 diodes can limit a reversal only within their current and energy ratings.

| Green LED | Series resistor | Path of conventional current |
| --- | --- | --- |
| LED1, LED2 | R26, R27 each 10 kΩ | GND through resistor and LED to −15 V and −12 V respectively |
| LED3 | R28 2 kΩ | GND toward −5 V |
| LED4 | R29 1 kΩ | +3.3 V through resistor and LED to GND |
| LED5 | R30 2 kΩ | +5 V toward GND |
| LED6, LED7 | R31, R32 each 10 kΩ | +12 V and +15 V respectively toward GND |

> If LED5 drops 2 V on the +5 V rail, the remaining 3 V across R30 produces about 1.5 mA. Brightness alone cannot establish polarity, accuracy or ripple. The red LED8 reports faults from U8 only.

<a id="p22"></a>

### Copper paths and mounting holes

The input circuit occupies the strip between J1 and the converter stages. U12 feeds L6 near the upper left mounting hole. The [assembly locator](#p62) identifies every component from the same viewing direction.

![Front copper viewed from the component side. The four holes clear the case posts. The thin gaps separate copper areas at different voltages.](../renders/board-top.png)

_Front copper viewed from the component side. The four holes clear the case posts. The thin gaps separate copper areas at different voltages._

#### Heat and return paths

The four copper layers spread heat through the 1.6 mm board. Sixteen small plated holes under U3, U4 and U7 conduct heat away from their exposed pads. They require filling and copper caps to retain solder. U4 and U7 carry negative voltages on those pads.

L5 joins the input and output returns. A wire directly from the sleeve to J3 would bypass the return winding. Keep test fixtures and mounting hardware clear of the copper and keep the mounting holes unplated.

> The [layer plots](../renders/copper-layers.pdf) show F.Cu, In1.Cu, In2.Cu and B.Cu in that order, viewed from above. Use the separate mirrored rear view for inspection from underneath.

<a id="p23"></a>

### Why the inverters start at different times

A converter delivering several watts from a rising input needs more current at low voltage. If it starts early, it can pull the input down faster than U12 can charge the bus. The inverters also store energy in their output capacitors.

#### U4 waits for C72

The [TPS54560](https://www.ti.com/lit/ds/symlink/tps54560.pdf) supplies about 1.2 µA below the enable threshold. Charging 22 nF through 1.2 V requires 26.4 nC. Dividing by 1.2 µA gives about 22 ms once the current source operates. C72 connects from pin 3 to −15V_PRE. As the output falls, the voltage across the capacitor follows the local enable voltage.

#### U7 uses a resistor divider

C71 connects from U7 pin 3 to −5V_PRE, across R44. R43 and R44 present a parallel resistance of about 23.4 kΩ to the capacitor. With 100 nF that gives a time constant of about 2.34 ms. The input ramps, the chip supplies bias current and the local return moves, so this time constant alone cannot predict the start time.

#### Why a delayed start matters

In an exploratory Rev 6 model with U4 enabled as soon as its local supply exceeded 4.3 V, the bus fell below 1 V and failed to recover during 60 ms. The released [Base deck](../simulation/ltspice/base.cir) includes C72 and the enable currents. Its bus reaches 11 V at 12.17 ms. L4 first exceeds 0.1 A at 12.61 ms, followed by L3 at 27.12 ms.

The bias current can vary considerably. The [timing study](#p28) includes the data sheet limits of 0.58 and 1.8 µA. A partially charged capacitor can shorten the delay on a restart.

> These capacitors separate typical starts. They cannot guarantee a rail sequence. Keep experiments disconnected until the supplier verifies cold starts, quick restarts and shutdown with the intended load.

## Chapter 3 • LTspice studies

<a id="p24"></a>

### What LTspice models

The [three profile decks](../simulation/ltspice/README.md) connect Rev 6 to the Rev B tester. All switches on the tester start open. The adapter model starts with a charged capacitor and the board starts discharged. Each LTspice run uses the actual polarity of the negative rails.

| Element | Assumption for the nominal runs |
| --- | --- |
| Adapter | 12 V into a 35 mΩ charging path limited to 3 A. A 680 µF reservoir starts at 12 V and has 40 mΩ series resistance. |
| Cable and fuse | 1.5 µH and 100 mΩ in series, then 25 mΩ for F1. The model omits contact bounce. |
| Input | U12 uses a voltage ceiling, a current limit and a 28.3 mΩ conducting path. The simplified limit below 1.9 V is 0.65 A. |
| Ground | Node 0 is output ground. The negative adapter lead is gin, connected to node 0 through the L5 return winding. |
| Tester | Each contact adds 20 mΩ and each closed switch adds 30 mΩ. The four P3 contacts share return current. |
| Solver | LTspice 26.2.1, Gear integration, 27 °C, 25 ns maximum step, no waveform compression. Initial capacitor conditions replace the DC operating point. |

#### Reading a trace

The 60 ms runs close one switch per millisecond starting at 45 ms. The tables use time averages over the last millisecond. For example, each post voltage subtracts TST3 from its live post. Each branch current uses its switched post relative to TST10. The [tester diagram](#p41) explains the difference.

The controller equations approximate pulse width control. They use estimated limits and compensation. The manufacturer comparison on [page 37](#p37) starts with charged rails and covers a shorter interval.

> Calculations in this chapter describe particular simulations. They cannot qualify a jack, establish a safe junction temperature or verify operation with a different adapter.

<a id="p25"></a>

### How much current reaches the jack?

At connection, the model draws 10.54 A through the cable at 2.45 µs. This current charges the bypass and damping network ahead of U12. The fuse cannot control that pulse. TP1 briefly reaches 13.84 V, above the typical 13.75 V cutoff. The model omits the chip’s turn-on delay and fast recovery logic. Connect with SW1 off.

![Rev 6 base.cir with SW1 closed. Time starts at the electrical connection of the charged adapter. The switched output barely moves in the first 60 µs.](figures/connector-pulse.png)

_Rev 6 base.cir with SW1 closed. Time starts at the electrical connection of the charged adapter. The switched output barely moves in the first 60 µs._

#### Comparing the two input circuits

The Rev 5 Base run reaches 22.98 A at 6.23 µs. Its cable current exceeds 3 A for about 121 µs in the first event. Rev 6 reduces the peak by about 54% and the interval above 3 A to about 16 µs with the same nominal source and cable. It still exceeds 10 A for about 1.3 µs.

Moving C52 and C64 downstream reduces the charge taken directly from the cable. The small upstream capacitance can raise the voltage peak. TP1 also moves electrically from the cathode of D1 on Rev 5 to the output of F1 on Rev 6.

> The jack’s 3 A rating gives no repetitive pulse rating. Use a deenergized adapter for connection. The supplier must check both the [upstream pulse](#p26) and the [later ramp](#p27) with the intended hardware.

<a id="p26"></a>

### Cable inductance and the damping resistor

When J1 connects, the cable stores energy in its magnetic field. As current falls, the cable can drive TP1 above the adapter voltage. R56 dissipates energy as C70 charges, even with SW1 open. [Analog Devices](https://www.analog.com/media/en/technical-documentation/application-notes/an88f.pdf) explains why ceramic input capacitors can worsen ringing.

The [12 V sweep](../simulation/ltspice/connector.cir) covers 0.5 to 3 µH, 50 to 200 mΩ and half to full capacitance. Each of the [18 runs](../simulation/ltspice/connector.csv) lasts 250 µs with a 2 ns maximum step.

| Quantity with SW1 open | Lowest | Highest |
| --- | --- | --- |
| Cable current peak | 6.52 A | 16.53 A |
| TP1 peak relative to TP2 | 12.51 V | 15.42 V |
| Peak current through R56 | 5.75 A | 9.51 A |
| Energy in R56 | 0.32 mJ | 0.73 mJ |

At nominal values, LTspice gives 10.54 A at J1 and 0.695 mJ in R56. For comparison, an ideal 12 V step through one resistor dissipates 0.5 × 10 µF × (12 V)² = 0.72 mJ.

#### Pulse rating of the Yageo SR1206JR-7T1R5L

[JLCPCB C7084861](https://jlcpcb.com/partdetail/C7084861) is a 1.5 Ω ±5% surge resistor. Its 750 mW rating applies to continuous power. The [729 cases](../simulation/ltspice/r56-pulse.csv) vary voltage, cable, R56 and both capacitors independently.

![At 12.6 V and 50 mΩ, peak power occurs at 0.5 µH and 1.425 Ω. Energy peaks at 3 µH and 1.575 Ω.](figures/r56-power.png)

_At 12.6 V and 50 mΩ, peak power occurs at 0.5 µH and 1.425 Ω. Energy peaks at 3 µH and 1.575 Ω._

Dividing 0.9288 mJ by 150.75 W gives a 6.16 µs rectangle with the same peak and energy. All [equivalent widths](../simulation/ltspice/README.md) fall below 20 µs. [Yageo figure 7-4](https://yageogroup.com/content/Resource%20Library/Datasheet/PYU-SR_20105_ROHS_L.pdf#page=8) shows roughly 330 W at 20 µs for the 1206 J curve.

> The supplier must verify temperature, repetition and contact bounce. The wider sweep reaches 18.69 A at J1 and 15.98 V at TP1 in separate cases. The [SMBJ13CA](https://jlcpcb.com/partdetail/YenjiElec-SMBJ13CA/C132568) clamp rating of 21.5 V at 28 A uses a different waveform. Check D2, J1 and U12 separately before release.

<a id="p27"></a>

### The switched bus and the seven outputs

U12 raises its output gradually. The regulated +5 V and −5 V branches begin to draw current while the boost output charges. The largest demand after the initial plug pulse comes when U4 charges the negative 15 V reservoir.

![Rev 6 base.cir before the first load step. The curves show the converter outputs before the socket filters. The +12 V and −12 V linear stages draw power from the corresponding 15 V branches.](figures/rail-startup.png)

_Rev 6 base.cir before the first load step. The curves show the converter outputs before the socket filters. The +12 V and −12 V linear stages draw power from the corresponding 15 V branches._

#### Current limiting during startup

The modeled U12 current reaches 2.565 A at 28.71 ms and spends about 0.72 ms near its limit. The bus falls to 10.34 V during U4 startup and recovers. L3 and L4 reach separate peaks of 7.38 A and 7.45 A. Their switching currents circulate in different loops. Adding those peaks would overstate the cable current.

The model dissipates about 42 mJ in U12 before loading, with a momentary peak near 6.8 W. The steady resistance alone cannot predict startup heating. The supplier must compare the measured waveform and starting temperature with TI’s transient thermal limits.

> The current source model omits fast trip, fault timing and thermal shutdown. A real part could limit or retry differently. Stop if the adapter cycles, the output collapses or a protection device repeatedly restarts.

<a id="p28"></a>

### Timing and voltage margins

The nominal case uses a 22 nF enable capacitor at U4. Two additional simulations vary the bias, timing components, source and cable together. This tests specific combinations without assigning a probability to either one.

![The raw −15 V output in early.cir, base.cir and late.cir. After 45 ms the nominal case carries changing loads. The late case keeps all tester switches open until 65 ms.](figures/delay-corners.png)

_The raw −15 V output in early.cir, base.cir and late.cir. After 45 ms the nominal case carries changing loads. The late case keeps all tester switches open until 65 ms._

| Input or result | Early | Nominal | Late |
| --- | --- | --- | --- |
| Adapter model | 12.6 V | 12 V | 11.4 V |
| U4 bias current | 1.80 µA | 1.20 µA | 0.58 µA |
| C72 | 19.8 nF | 22 nF | 24.2 nF |
| L3 first exceeds 0.1 A | 17.28 ms | 27.12 ms | 56.36 ms |
| Bus minimum during U4 start | 11.43 V | 10.34 V | 8.13 V |

The late case recovers under the assumed control laws. An 8.13 V bus dip warrants checking the enable pins and all seven outputs for resets. U12 senses the upstream voltage at TP1. Its divider cannot detect every dip at TP3.

> The [sensitivity cases](../simulation/ltspice/startup.csv) are simulations only. Do not turn these source values into an operating range or set a fixed delay for an experiment from these traces.

<a id="p29"></a>

### Switching on the tester branches

The tester connects resistors one at a time. Its positive loads return current to TST10. With a negative rail, conventional current flows from TST10 through the load to the negative output. Opposite currents can nearly cancel at the return connector.

| Profile | Switch order | First closing | Last closing |
| --- | --- | --- | --- |
| Base | 6, 4, 7, 3, 9, 1, 10 | 45 ms | 51 ms |
| Analog | 3, 9, 1, 10, 2, 11 | 45 ms | 50 ms |
| Digital | 6, 4, 7, 3, 9, 1, 10, 5, 8 | 45 ms | 53 ms |

#### A hand check on the Digital load

S4 connects 22 Ω to +5 V. S5 adds 47 Ω in parallel with 57 Ω, or about 25.76 Ω. Ignoring contacts, these two branches draw 5 V / 22 Ω + 5 V / 25.76 Ω ≈ 0.421 A. S7 and S8 use the same resistances on −5 V. With a positive meter lead on TST18 and the negative lead on TST10, the reading is negative.

At 3.3 V, S6 adds about 150 mA flowing toward TST10. Four equal 20 mΩ contacts in parallel give 5 mΩ. A 150 mA net return would raise TST10 by 0.75 mV. The Digital run gives about 0.80 mV relative to TST3. The Analog run gives only 0.009 mV because the positive and negative branches nearly balance.

#### What the model leaves out

Each simulated switch closes once. Mechanical bounce, clip resistance, a failed contact or a missing P3 connection would change the response. A low voltage between TST10 and TST3 cannot prove continuity when almost no net current flows.

> These millisecond intervals describe the simulation. The supplier follows the [physical load procedure](#p51), checks all thirteen contacts with power removed and fits just one verified mask at a time.

<a id="p30"></a>

### Power delivered to the tester

The simulated Digital load draws 17.73 W at J1 and receives 15.62 W at the socket. The remaining 2.11 W includes the losses modeled on the supply. The tester and adapter release their own heat outside the enclosure.

![The last millisecond of base.cir, analog.cir and digital.cir. Each bar ends at the modeled jack power. Independent rounding can shift a total by 0.01 W.](figures/power-balance.png)

_The last millisecond of base.cir, analog.cir and digital.cir. Each bar ends at the modeled jack power. Independent rounding can shift a total by 0.01 W._

| Last millisecond | Base | Analog | Digital |
| --- | --- | --- | --- |
| J1 voltage | 11.821 V | 11.808 V | 11.797 V |
| Cable current | 1.323 A | 1.423 A | 1.503 A |
| Resistor power | 13.70 W | 15.01 W | 15.60 W |
| J2 power / J1 power | 87.7% | 89.4% | 88.1% |
| U12 conduction | 50 mW | 57 mW | 64 mW |

#### Checking the arithmetic

For Digital, 11.797 V × 1.503 A gives about 17.73 W. The [profile table](../simulation/ltspice/profiles.csv) integrates the product of instantaneous voltage and current. Each socket contribution uses the voltage at J2 times the current leaving that pin. On a negative output, both signs reverse.

> The eFuse estimates omit control current. The converter models also simplify switching loss. [The TI comparison](#p37) gives a larger difference between input and output power.

<a id="p31"></a>

### Voltages at the seven live posts

These averages use TST3 as the reference. Each value covers 59 to 60 ms. A reading can look correct even with a missing contact at P3 because the meter draws so little current.

| Post | Nominal | Base | Analog | Digital |
| --- | --- | --- | --- | --- |
| TST1 | +15 V | +15.063 V | +15.043 V | +15.063 V |
| TST2 | +12 V | +11.990 V | +11.990 V | +11.990 V |
| TST4 | +5 V | +5.045 V | +5.066 V | +5.028 V |
| TST5 | +3.3 V | +3.289 V | +3.300 V | +3.289 V |
| TST7 | −5 V | −4.952 V | −4.984 V | −4.926 V |
| TST8 | −12 V | −11.990 V | −11.990 V | −11.990 V |
| TST9 | −15 V | −14.997 V | −14.978 V | −14.997 V |

#### Which point does the regulator hold constant?

U1 regulates +5V_PRE. The current in FB1, U11 and the contact to TST4 causes a voltage drop beyond its feedback point. With the Analog mask, the main +5 V branches are off. With Digital, both draw current. The voltage at TST4 falls about 38 mV between those cases.

U7 regulates its raw −5 V output relative to board ground. The ferrite bead, resettable fuse and contact move the loaded reading toward zero. A change from −4.984 V to −4.926 V reduces the magnitude by about 58 mV.

#### Headroom under load

During the final millisecond the lowest TP6 value across the profiles is +15.065 V. The least negative U6 input is about −15.035 V. Both clear the provisional [headroom checks](#p54) in this model. The test engineer needs the ripple valleys under actual load.

> The [rail table](../simulation/ltspice/rails.csv) includes minimum and maximum samples. A constant value in the simple linear regulator model says nothing about actual output noise.

<a id="p32"></a>

### A sudden change in the Digital load

Each added resistor draws current before the converter can adjust its switching pulses. Local capacitors supply the difference. The voltage then approaches a new level that includes the extra drop across the contacts and filters.

![Rev 6 digital.cir. S4 closes at 46 ms and S7 at 47 ms. The added +5 V and −5 V branches close at 52 and 53 ms. The two vertical scales differ.](figures/load-steps.png)

_Rev 6 digital.cir. S4 closes at 46 ms and S7 at 47 ms. The added +5 V and −5 V branches close at 52 and 53 ms. The two vertical scales differ._

#### Read the signs first

Across the switch sequence the minimum at TST4 is about +5.007 V. TST7 comes closest to zero at −4.902 V. The greatest positive excursion of a negative supply can deprive an amplifier of voltage headroom.

The short TI run gives a different answer at TST7. Its closest approach to zero is about −4.820 V. The initial conditions and time between switch closures differ. [Page 38](#p38) shows the faster sequence.

> A scope capture needs both the preexisting DC level and the size of the excursion. Follow the [load step procedure](#p55) to distinguish a brief dip from an excessive steady drop.

<a id="p33"></a>

### Switching ripple and a supply dip

An inductor opposes a sudden change in current. A converter alternately raises and lowers that current. The capacitor and ferrite bead remove much of the switching component before it reaches a socket.

![Rev 6 digital.cir. L1 carries the buck current, L2 the boost input current, and L3 and L4 the two inverter currents. The current axes use the deck reference directions.](figures/inductors.png)

_Rev 6 digital.cir. L1 carries the buck current, L2 the boost input current, and L3 and L4 the two inverter currents. The current axes use the deck reference directions._

#### Applying a line disturbance

The [switch.cir run](../simulation/ltspice/switch.cir) holds SW1 open for 2 ms. After the Digital loads close, the modeled source changes from 12 V to 10.8 V over 100 µs at 54 ms. It starts to recover at 55 ms. The adapter cannot sink current, so its output reservoir helps support the bus initially.

![TP3 reaches about 10.42 V during the line disturbance. This source waveform is a simulation stimulus. It does not expand the allowed input range.](figures/line-step.png)

_TP3 reaches about 10.42 V during the line disturbance. This source waveform is a simulation stimulus. It does not expand the allowed input range._

The model retains fixed oscillator phases and omits most parasitic coupling. The supplier must measure ripple and verify stability with the intended adapter and wiring.

## Chapter 4 • Heat and model limits

<a id="p34"></a>

### How much heat does the input switch save?

A Schottky diode dropping 0.4 V at 2 A dissipates 0.8 W. The two transistors in the Rev 6 input switch dissipate roughly the square of the current times their combined resistance.

#### An estimate for U12

TI specifies 28.2 mΩ typical at 12 V, 3 A and a junction temperature of 25 °C. The model uses 28.3 mΩ. At 2 A it gives 4 A² × 0.0283 Ω = 0.113 W. With 45 mΩ the conduction estimate rises to 0.18 W. Typical control current of 428 µA adds roughly 5 mW at 12 V.

| Model comparison | Base | Analog | Digital |
| --- | --- | --- | --- |
| Rev 5 board loss | 2.53 W | 2.44 W | 2.81 W |
| Rev 6 board loss | 1.93 W | 1.78 W | 2.11 W |
| Reduction from unrounded values | 0.61 W | 0.66 W | 0.70 W |

The [Rev 5 runs](../../rev5/simulation/ltspice/profiles.csv) average 49 to 50 ms. The [Rev 6 runs](../simulation/ltspice/profiles.csv) average 59 to 60 ms. Each comparison uses the same load profile. The full input circuit changes, so the difference includes changes in the converter currents and fuse losses.

#### Where to look for heat

With less loss at the jack, check the inverters, rectifiers and linear regulators. At 150 mA, U2 dissipates about (5.066 V − 3.3 V) × 0.15 A = 0.265 W plus its operating loss. On the Analog profile, U4 also supplies U6 and both negative 15 V loads.

> A lower total loss cannot identify the hottest junction. Use insulated sensors and compare both boards under the same loads, airflow and ambient temperature.

<a id="p35"></a>

### Heat inside the Hammond case

The Hammond 1591XXSSBK has a plastic lid and base. Heat can travel through the board to the air below it and then to the underside of the case. A lid measurement alone may miss a warmer surface.

#### A first estimate at 25 °C

The [Rev 5 thermal calculation](../../rev5/manual/Theory-of-Operation.md#p74) suggests average board rises near 6.5 °C/W in open air and 11 °C/W inside the closed case. A lid rise near 2.5 °C/W and an underside rise near 8 °C/W approximate that calculation. Applying those ratios to Rev 6 gives an initial estimate for the supplier’s instrumentation.

| Estimate in still air | Base | Analog | Digital |
| --- | --- | --- | --- |
| Assumed loss | 1.93 W | 1.78 W | 2.11 W |
| Open board average | 38 °C | 37 °C | 39 °C |
| Enclosed board average | 46 °C | 45 °C | 48 °C |
| Lid exterior | 30 °C | 29 °C | 30 °C |
| Warm part of underside | 40 °C | 39 °C | 42 °C |

For Digital, 25 °C + 11 °C/W × 2.113 W ≈ 48 °C. This scaling assumes the same mounting, air gaps and external airflow. The loss distribution changes when D1 disappears. Estimating peak board or junction temperature needs a new spatial calculation or measurements.

#### Sensitivity to missing loss

One extra watt raises the Digital estimate to 59 °C for the enclosed board average and about 50 °C underneath. If the 3.61 W difference in the short TI run persisted as heat, the underside estimate would reach 54 °C. The [TI study](#p37) explains why this is a sensitivity check.

> Require [open and closed tests](#p56). Stop for accelerating heat, 80 °C at a supply component or 50 °C at a connector or accessible surface. Apply any lower limits first.

<a id="p36"></a>

### Cooling and enclosure decisions

The enclosure supplier needs the assembled board, the selected plugs and the mating tester dimensions. The [Hammond drawing](https://www.hammfg.com/files/parts/pdf/1591XXSSBK.pdf) defines the unmodified case. Component models in the [STEP assembly](../12v-3a-to-8rail-rev6-board.step) illustrate placement. Some use generic bodies.

#### Check the fit before machining

The supplier must verify post height, the four mounting holes, underside clearance, lid clearance and the fit of the assembled connectors. Include access to J1 and the full SW1 stroke, room for J2 and J3 to mate completely and strain relief for the external cable. Test the actual plug depth and contact engagement. The right angle sockets need support when the tester is attached.

A panel opening can prevent a plug from seating even if the pins appear aligned. A short contact on the P3 return can leave the seven idle voltages looking correct. Verify all thirteen connections with power removed. The case cannot substitute for the tester supports or guard.

#### When to add ventilation

Start with the closed case on insulating feet, with the lid fastened and the tester heat outside. If the underside or a component approaches its stop threshold, the enclosure supplier should evaluate low inlet and high outlet openings. The supplier must guard openings against fingers and loose wires, then retest with the same load and orientation.

A finned heat sink changes how heat reaches the air. It also needs a path for heat to leave the case. U5 and U6 have different tab potentials. The supplier must check isolation, fasteners, component stress and spacing before installing any heat spreader.

> The case, machining, feet, screws, insulating spacers, guard and mechanical tests require a separate quote. No enclosure cutout drawing has been approved. The PCB fabrication archive contains no case machining instructions.

<a id="p37"></a>

### Checking the controller models

The [manufacturer study](../simulation/ltspice/manufacturer/README.md) uses TI transient models for U1, U3, U4, U7 and U8. U2, U5, U6 and U11 use approximations. U12 is already conducting through 28.3 mΩ. This comparison cannot establish how U12 starts or handles a fault.

#### Why the runs begin with charged capacitors

A first attempt with the ramp model failed to converge near the beginning of the transient. For the load study the input switch stays on and the main rails begin near their operating voltages. These conditions let the comparison focus on controller response. The simulation covers 1.2 ms, with load steps 25 µs apart starting at 200 µs.

| Averages from 1.0 to 1.2 ms | Base | Analog | Digital |
| --- | --- | --- | --- |
| Power at J1 | 17.04 W | 18.12 W | 19.17 W |
| Delivered at J2 | 13.65 W | 14.92 W | 15.56 W |
| Difference | 3.40 W | 3.20 W | 3.61 W |
| Lowest TP6 | +15.057 V | +15.042 V | +15.056 V |
| Least negative U6 input | −14.907 V | −14.913 V | −14.908 V |

#### Stored energy can change the answer

During Digital, the average raw negative supply shifts from −14.919 V in the first 100 µs of the measurement window to −14.935 V in the second. Increasing the magnitude stores energy. At 15 V, a 264 µF capacitor bank changing by 0.016 V in 100 µs would absorb about 0.63 W. Other capacitors and inductors can also gain or release energy.

> Do not interpret the difference in this table as measured heat. A longer settled interval and a power balance that tracks stored energy would be needed. The supplier must verify both the [waveforms](#p38) and the actual temperature rise.

<a id="p38"></a>

### The −5 V rail in the TI model

At 350 µs the Digital sequence has applied the Base branches. S5 closes at 375 µs and S8 at 400 µs. S8 adds the second −5 V load. With only 25 µs between changes, the output may still be settling from a different branch.

![Rev 6 ti-digital.cir with precharged rails. The live voltages use TST3 as their reference. S8 closes at 0.400 ms.](figures/ti-step.png)

_Rev 6 ti-digital.cir with precharged rails. The live voltages use TST3 as their reference. S8 closes at 0.400 ms._

#### Inspect the interval before taking an average

TST7 rises as far as −4.820 V during the steps. Between 1.0 and 1.2 ms it averages −4.918 V. TST4 averages +5.056 V. The long run gives −4.926 V and +5.028 V. Both final pairs lie inside the provisional DC bands, but they differ in their transient response.

The [TI rail records](../simulation/ltspice/manufacturer/rails.csv) give the span of the last 200 µs. For TST9 the span is about 32 mV. It includes drift and switching ripple. The very small spans in the simple controller model cannot establish a noise floor.

> Repeat the [single branch steps](#p55) at the bench. Trigger on the switched post and record both polarities of change. Do not use these simulations as a replacement for ripple measurements.

<a id="p39"></a>

### What can still go wrong

SW1 can disable the converters while leaving the jack and protection parts energized. An illuminated rail indicator tells you that current flows through its resistor. It cannot establish regulation or a complete return path.

| Symptom | Where the supplier should look |
| --- | --- |
| No TP1 voltage | Check the source, center contact, cable, F1 and D2. Remove power before resistance checks. |
| TP1 steady and TP3 pulsing | Check SW1, the divider at U12, voltage at C64, adapter limiting and retries. Observe both sides of L5 with differential equipment. |
| U4 starts late or the bus falls | Record U4 pin 3 relative to −15V_PRE. Check C72, L3 current and the bus minimum before adding a load. |
| +15 V and +12 V missing | Compare TP5 with TP6 and check the U8 fault indicator. A dark LED cannot exclude an upstream fault. |
| +3.3 V present without +5 V | Check FB1, U11 and the +5 V load. U2 draws current upstream of U11. |
| Correct idle readings, poor regulation | Verify P3, TST10, socket contacts, switch resistance and the selected mask. |

#### Faults the input circuit cannot isolate

A small rail can overload before U12 reaches its limit. U11 covers the external +5 V path. The +3.3 V output and both linear 12 V branches have no equivalent independent reverse blocking switch. USB, an instrument or a charged external capacitor can drive an unpowered rail through a signal connection.

The input design also leaves the connectors unkeyed. The supplier must check alignment, return current sharing, heating and shutdown behavior. A future change to keyed connectors would require a matching tester or a verified adapter.

> Stop after any failed check. Follow the [shutdown procedure](#p45). Never bridge a protection device, force a short circuit or apply live power from two sources to the same rail.

## Chapter 5 • Rev B load tester

<a id="p40"></a>

### The Rev B resistive load tester

A loose connector can pass a voltage check. The meter draws so little current that even a poor contact may drop very little voltage. Switching in a resistor draws enough current to make that drop easier to measure.

![The two plugs on the left connect the tester to the supply. The white blocks on the right are power resistors. This view leaves out the protective guard and switch masks so the components are visible.](../../rev5_tester_revB/renders/tester-B-probe-points.png)

_The two plugs on the left connect the tester to the supply. The white blocks on the right are power resistors. This view leaves out the protective guard and switch masks so the components are visible._

#### Switches and test points

Each of the eleven switches connects one or more resistors to a supply output. Seven of the 21 test posts connect to incoming voltages, eleven to switched loads and three to separate ground paths. A copper area on the back carries load current to P3, the upper plug on the left. The tester measures 148 × 172 mm, has two copper layers and needs no separate supply, processor or firmware.

> The tester has 53 parts and no automatic interlock. The supplier must install the supports, the ventilated guard and a verified switch mask that restricts the choice of loads. Both boards need independent support with the supply outside its case.

<a id="p41"></a>

### Load current and voltage sensing

Two black posts let the meter sense ground. The third carries the load return. With the tester unplugged, the meter should read open between any two black posts.

![With S4 closed, load current returns through P3. The voltmeter between TST4 and TST3 draws very little current, so it introduces little voltage drop in the sense lead.](figures/returns.png)

_With S4 closed, load current returns through P3. The voltmeter between TST4 and TST3 draws very little current, so it introduces little voltage drop in the sense lead._

#### Ground connections on P2 and P3

For most readings, the test engineer connects the black lead from the meter’s common terminal (COM) to TST3. That post connects to P2.7 through sense B, while TST6 connects to P2.4 through sense A. The two paths let the meter sample the two ground contacts on J2 independently. Neither path controls regulator feedback.

The load resistors share a return at TST10. Four contacts, P3.1 through P3.4, connect it to J3. With the red lead on TST10 and the black lead on TST3, the meter reads the voltage drop along that return. The sign can reverse if the negative loads draw more current. When the currents nearly cancel, even a weak connection can give a reading close to zero.

#### Consequences of a disconnected P3

Suppose S1 and S6 were both closed and P3 lost contact. Current could flow from +15 V through 50 Ω and then 22 Ω into +3.3 V. Assuming fixed voltages, the current would be (15 − 3.3)/72 ≈ 0.163 A. If the regulator cannot absorb that current, the +3.3 V rail could rise. Never try this on the hardware.

> All seven voltages can look correct at idle even with P3 unplugged. Before each run the engineer must verify the return with power disconnected. One good contact can hide a break in any of the other three.

<a id="p42"></a>

### Switches, test points and loads

Pin 2 of each SS-12D10-G050 switch connects to its supply rail. In the ON position, pin 2 connects to pin 3, which feeds the white test post and the resistors. In the OFF position, pin 2 connects to the unused pin 1 and the load draws no current.

| Switch | Rail (V) | Live TST | Switched TST | Tester resistors | Ω | mA |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | +15 | 1 | 11 | R1 // R2 | 50 | 300.0 |
| S2 | +15 | 1 | 12 | R3 + R16 | 110 | 136.4 |
| S3 | +12 | 2 | 13 | R4 | 150 | 80.0 |
| S4 | +5 | 4 | 14 | R5 | 22 | 227.3 |
| S5 | +5 | 4 | 15 | R6 // (R7 + R18) | 25.76 | 194.1 |
| S6 | +3.3 | 5 | 16 | R8 | 22 | 150.0 |
| S7 | −5 | 7 | 17 | R9 | 22 | 227.3 |
| S8 | −5 | 7 | 18 | R10 // (R11 + R19) | 25.76 | 194.1 |
| S9 | −12 | 8 | 19 | R12 | 150 | 80.0 |
| S10 | −15 | 9 | 20 | R13 // R14 | 50 | 300.0 |
| S11 | −15 | 9 | 21 | R15 + R17 | 110 | 136.4 |

#### Current through S5

S5 receives +5 V from P2.6 at TST4. Closing S5 connects TST15 to that voltage. Current divides between R6 and the series combination of R7 and R18. Both paths meet at TST10 and return through P3. When S5 opens, TST4 stays live while the resistors pull TST15 near zero if the return is intact. To estimate the load current, divide the voltage between TST15 and TST10 by the resistance of the branch.

White Keystone 5012 loops identify the live and switched posts. Black 5011 loops identify the two sense connections and the load return. The live posts follow the socket from top to bottom, and the switches run from S1 at the top to S11 at the bottom. Add ten to the switch number to find its switched post.

> In the resistor column, + means series and // means parallel. The currents use nominal voltages and resistances and show magnitudes only. All resistor numbers in the table refer to the tester. TP4 is ground on the supply and TST4 carries +5 V on the tester.

<a id="p43"></a>

### Series and parallel load resistors

The 10 W marking on a resistor tells you how much power it can dissipate under specified conditions. The voltage across it and the current through it determine how much heat it produces in this circuit. Combining resistors lets the tester set the load current and share the heat among several parts.

#### Parallel resistors on the 15 V outputs

When S1 closes, R1 and R2 each have 15 V across them. Each 100 Ω, 10 W resistor draws 150 mA and dissipates 2.25 W. Together they act like 50 Ω and dissipate 4.50 W. S10 connects R13 and R14 the same way on −15 V. If one resistor opens, the other still has the full voltage across it, but the total current falls by half.

#### Series resistors on the 15 V outputs

S2 connects R3 (100 Ω, 10 W) in series with R16 (10 Ω, 1 W). The same 136 mA flows through both, and their voltage drops add to 15 V. R3 dissipates about 1.86 W and R16 about 0.186 W. S11 uses R15 and R17 on the negative side, with the same extra 10 Ω in series. When S1 and S2 both close, the +15 V output supplies about 300 mA + 136 mA = 436 mA. S10 and S11 together draw the same current magnitude on −15 V.

#### Unequal branches on the 5 V outputs

S5 connects R6 (47 Ω) in parallel with the series pair R7 (47 Ω) and R18 (10 Ω). The resistance is 47 × 57/(47 + 57) ≈ 25.76 Ω. At 5 V, R6 draws 106.4 mA and the pair draws 87.7 mA. The losses are 0.532 W in R6, 0.362 W in R7 and 0.077 W in R18. S8 uses R10, R11 and R19 in the same arrangement. The 47 Ω resistors carry a 5 W rating and the 10 Ω chip resistors a 1 W rating.

#### Loads with one resistor

R4 and R12 (150 Ω, 5 W) each draw 80 mA and dissipate 0.96 W on the ±12 V outputs. At ±5 V, R5 and R9 (22 Ω, 5 W) each draw 227 mA and dissipate 1.14 W. R8 has the same resistance, but at 3.3 V it draws 150 mA and dissipates 0.495 W.

> You can check the Base load by adding the power in each branch. The resistors release 2 × 4.50 + 2 × 0.96 + 2 × 25/22 + 0.495 = 13.69 W as heat on the tester.

<a id="p44"></a>

### Tester supports, guard and switch masks

The power resistors can get hot enough to burn skin. The supports leave room for air to circulate under them, and a perforated guard reduces the chance of accidental contact.

#### Parts the supplier must source and install

| Location | Purpose and completion requirements |
| --- | --- |
| P2 and P3 | With both boards facing up, the male 2.54 mm headers point left at a right angle, with P3 above P2. The sockets on the supply open to the right. Pin 1 sits at the bottom of each row. |
| H1 through H4 | Four insulating feet hold the tester level with the supply so the connectors carry no weight. H2 and H4 also support the guard. |
| H10 through H13 | Two insulating bars rated for the operating temperature measure 7 × 170 × 4.5 mm. They support both ends of R1 through R15 at 4 to 5 mm above the board. The four chip resistors in 2512 packages sit flat. |
| H8, H2, H9, H4 | Four 25 mm standoffs hold the 85 × 170 × 2 mm perforated insulating guard. Fingers and leads can still reach the resistors through the sides. |
| H5, H6, H7 | Three 7.5 mm supports hold one transparent mask at a time. H7 sets its orientation. The supplier provides Base, Analog and Digital masks that match the verified ON direction. |
| All fittings | The supplier provides compatible M3 fasteners, insulating washers, locking nuts, spacers, feet and any shims, then checks clearances, temperature ratings, airflow and access with the actual clips. |

#### How the mask limits switch travel

Eleven switches allow 2,048 combinations. A mask physically blocks the switches outside the chosen profile. The drawings cover both possible ON directions, so the supplier must check every contact electrically and confirm that the fitted mask blocks each prohibited switch. The mask provides no electronic protection.

> PCB orders exclude the separate mechanical parts. The supplier must source, assemble and verify both boards and install the supports and protective hardware. The quote must also cover the adapter and cables. An enclosure requires separate machining, fitting and testing with the case closed.

## Chapter 6 • Supplier test procedure

<a id="p45"></a>

### Test sequence and stop conditions

The following steps are for the supplier’s test engineer or a qualified instructor at an equipped bench. As a student, you can use the circuit diagrams to predict the readings in the tables, then compare your predictions with the engineer’s results.

#### Equipment for the test engineer

For startup, use an isolated 12 V bench supply capable of 3 A with adjustable current limiting and monitors for voltage and current. The engineer needs a DC current probe for the input pulse.

The bench also needs insulating supports, the guarded tester with verified masks, a handheld DMM, secure insulated probes and insulated temperature sensors. Use an oscilloscope with a 20 MHz bandwidth limit and short ground springs. Measurements between two points that can both differ from earth potential require suitably rated differential equipment.

| Stage | What to check | Reason for the order |
| --- | --- | --- |
| Power disconnected | Check each branch and contact. | A wiring error could damage a board as soon as power reaches it. |
| Supply alone | Check protection at low energy and verify startup. | This isolates faults on the supply from problems with the tester return. |
| Tester connected | Check polarity and references at idle. | These readings give a baseline for each load test. |
| Individual and combined loads | Identify which load changes a voltage. | The engineer can distinguish contact losses and shared regulation from an overload. |
| Waveforms and heat | Check for brief disturbances and slow drift. | A DC meter alone can miss both. |

#### Shutdown and discharge before any change in wiring

Use this procedure for every test. Before moving any clip, mask, wire or plug, turn off every tester switch and supply switch SW1. Deenergize the isolated source, unplug J1 and remove all other sources, including USB. With the meter on DC volts, check TP1 and C64 positive against TP2, TP3 against TP4 and every rail against output ground. Wait until the magnitude of every voltage falls below 0.5 V and the load bank cools. Never short a capacitor to discharge it.

> Stop for reversed polarity, a missing return, unexpected current limiting, rapid heating, smoke, odor, sustained oscillation or any failed limit. Disconnect power safely and investigate before continuing. Never bridge outputs or deliberately short them. Mark any test you omit as NOT RUN.

<a id="p46"></a>

### 1   Check the tester with power off

Keep the tester completely disconnected. A branch with a missing resistor can show the expected voltage when powered, but its resistance will reveal the fault.

#### Meter resistance and switch orientation

Set the meter to resistance and touch the leads together. Record the lead resistance so you can subtract it from low readings. Measure between each live post and its switched post. Expect nearly zero ohms with the switch ON and an open circuit with it OFF. Record the ON direction of every switch. Stop if any switch disagrees or a mask allows a prohibited contact to close.

With all switches off, measure from TST10 to each P3 pin. Each reading should be close to the lead resistance and below 1 Ω after correction. Check TST3, TST6 and TST10 in pairs. All three pairs must read open, as must each live post measured against TST10. Check P2 against the [J2 pin table](#p5), including both isolated sense contacts.

#### Resistance of each branch

Keep the black lead at TST10 and close only the switch in the row you are checking. Measure resistance at the live post, record the value at room temperature and reopen the switch. Allow for meter uncertainty near either limit.

| ON | Live / switched TST | Nominal Ω | Allowed Ω | Actual Ω |
| --- | --- | --- | --- | --- |
| S1 | 1 / 11 | 50 | 47.5 to 52.5 |  |
| S2 | 1 / 12 | 110 | 104.9 to 115.1 |  |
| S3 | 2 / 13 | 150 | 142.5 to 157.5 |  |
| S4 | 4 / 14 | 22 | 20.9 to 23.1 |  |
| S5 | 4 / 15 | 25.76 | 24.5 to 27.0 |  |
| S6 | 5 / 16 | 22 | 20.9 to 23.1 |  |
| S7 | 7 / 17 | 22 | 20.9 to 23.1 |  |
| S8 | 7 / 18 | 25.76 | 24.5 to 27.0 |  |
| S9 | 8 / 19 | 150 | 142.5 to 157.5 |  |
| S10 | 9 / 20 | 50 | 47.5 to 52.5 |  |
| S11 | 9 / 21 | 110 | 104.9 to 115.1 |  |

> A reading near 100 Ω on S1 or S10 suggests one parallel branch has opened. On S5 or S8, 47 Ω means only the single resistor remains connected and 57 Ω means only the series pair remains. For later current estimates, measure from the switched post to TST10 to exclude the switch resistance. Return the meter to DC volts.

<a id="p47"></a>

### 2   Locate the supply test points

Before energizing the board, the supplier’s engineer identifies each test point on the [assembly drawing](#p62) and checks its connection against the [schematic](#p63). Face the component side with the jack to the left.

| Mark | Net and location | Probe reference |
| --- | --- | --- |
| T1, TP1 | +12V_FUSED at the output of F1. Live with SW1 off. | TP2 |
| T2, TP2 | GND_IN, connected to the jack sleeve. | Differential input return |
| T3, TP3 | +12V_BUS after L6 and L5. | TP4 |
| T4, TP4 | GND, the common output return. | Verified output ground |
| T5, TP5 | +15V_PRE at the boost output before U8. | TP4 |
| T6, TP6 | +15V_SW after U8 and before FB2, also the U5 input. | TP4 |

#### Additional points for startup

C64 positive is U12 OUT. C64 negative is GND_IN. C38 pin 2 is the raw negative 15 V input of U6. Its other end connects to output ground. The supplier should use an insulated fixture if a probe could slip. Verify zero voltage before moving it.

The input and output returns share DC continuity through L5. A grounded probe across these points can bypass a winding. Use differential probes on the input side and wherever the earth path is uncertain. Keep protective earth connected.

> Keep the source off and disconnected while inspecting the board. Check the polarity of C1, C19, C33, C47, C64 and D15. Do not assume the positive end of a negative output capacitor connects to a negative rail.

<a id="p48"></a>

### 3   Check the input and first start

The supplier’s test engineer must complete the [prerequisites](#p45) first. Leave the tester and all external loads disconnected. Inspect the assembly and verify that no solder bridge or unexpected low resistance connects the input to its return or bypasses U12.

#### Check SW1 with the converters disabled

With a deenergized isolated bench source, connect the center positive lead to J1 pin 1 through the matching plug. Connect its return to the sleeve. Secure differential probes at TP1 and C64 relative to TP2 and at TP3 relative to TP4. Monitor input current. Keep SW1 off.

Start with the source at zero and a 0.10 A limit. Raise the voltage slowly to 12.00 V. Allow for capacitor charging. TP1 should follow the input. C64 and TP3 should remain near zero on a discharged board. Stop for sustained limiting, an unexpected output, heating or a wrong polarity.

#### Enable the supply without a load

With the wiring fixed, set the limit to 2.40 A at 12.00 V and monitor the input. Capture the first start as SW1 closes. A current limited source may change the ramp. Stop on unexpected limiting or repeated restarts. Do not raise the current setting to force a start.

Record the rise at C64, the minimum bus voltage during inverter startup and all seven outputs relative to TP4. Compare each voltage with [the signed limits](#p5). Confirm stable operation before attaching the tester. Verify shutdown, discharge and repeatability. Record all missed tests.

#### Protection beyond a normal start

Before release, the supplier must review reverse current paths and verify the response of U12, U11 and U8 with controlled low energy fixtures. Use an approved engineering procedure that respects the absolute limits of the charged and uncharged circuit. Normal startup cannot prove reverse protection.

> Shut down and verify discharge before moving leads. No powered rewiring, live mains work, reversed adapter insertion, uncontrolled overloads or blind shorts.

<a id="p49"></a>

### 4   Connections and checks without a load

Even if all seven voltages look correct, P3 may have missed J3. Disconnect power and verify discharge before using the meter in resistance mode.

#### Checking all thirteen contacts

Keep both boards level with the components facing up and all loads off. Align P3 with J3 above the longer row where P2 meets J2. Engage both rows together. Pin 1 belongs at the bottom of each row. Inspect every pin from the side. Stop if the boards tilt, the rows shift or any pin fails to seat fully.

Before every powered run, keep power disconnected and measure from TST10 to TP4, then to TST3 and TST6. After subtracting lead resistance, each reading must be near zero, below 1 Ω and steady during a gentle seating check. These readings can reveal an open return. One intact contact can still hide a break in another, and even a fraction of an ohm can cause a voltage drop under load.

#### Recording the idle voltages

Return the leads to COM and V, select DC volts and secure the black lead at TST3. Apply 12.00 V with the initial 0.30 A limit. Use an insulated handheld red probe on one accessible loop at a time. Shut down before moving fixed clips. TST11 through TST21 should read near zero. Record the live voltages below.

| TST | J2 | Nominal V | Allowed V | J2 alone (V) | With tester (V) |
| --- | --- | --- | --- | --- | --- |
| 1 | 9 | +15 | +14.25 to +15.75 |  |  |
| 2 | 8 | +12 | +11.40 to +12.60 |  |  |
| 4 | 6 | +5 | +4.75 to +5.25 |  |  |
| 5 | 5 | +3.3 | +3.135 to +3.465 |  |  |
| 7 | 3 | −5 | −5.25 to −4.75 |  |  |
| 8 | 2 | −12 | −12.60 to −11.40 |  |  |
| 9 | 1 | −15 | −15.75 to −14.25 |  |  |

#### Comparing the readings

A difference that appears only with the tester connected suggests misalignment, an unexpected load or a poor sense contact. Check TST6 against TST3. Keep the black lead at TST3 so the meter displays a minus sign for negative outputs.

> Never connect a meter in current mode across an output. It provides a path with very little resistance. The resistor bank lets you determine current from a voltage reading while the meter stays in voltage mode.

<a id="p50"></a>

### 5   One switch at a time

Once the idle checks pass, set the source limit to 1.0 A for individual loads. Disconnect power and verify discharge before fitting or changing the verified mask. Keep all other switches open while testing each load.

#### Measuring the change from idle

Close the listed switch and monitor input current for 30 seconds. With COM at TST3, record the voltages at the switched post, its live post and the neighboring live post. Check the signed limits and compare the live reading with its idle value. Reopen the switch and verify that the switched post returns near zero.

| ON | Switched / live TST | Neighbor TST | Max shift | Switched V | Live V | Other V |
| --- | --- | --- | --- | --- | --- | --- |
| S6 | 16 / 5 | 4 | 0.066 V |  |  |  |
| S4 | 14 / 4 | 5 | 0.10 V |  |  |  |
| S5 | 15 / 4 | 5 | 0.10 V |  |  |  |
| S7 | 17 / 7 | 9 | 0.10 V |  |  |  |
| S8 | 18 / 7 | 9 | 0.10 V |  |  |  |
| S3 | 13 / 2 | 1 | 0.24 V |  |  |  |
| S9 | 19 / 8 | 9 | 0.24 V |  |  |  |
| S1 | 11 / 1 | 2 | 0.30 V |  |  |  |
| S2 | 12 / 1 | 2 | 0.30 V |  |  |  |
| S10 | 20 / 9 | 8 | 0.30 V |  |  |  |
| S11 | 21 / 9 | 8 | 0.30 V |  |  |  |

#### Voltage drop across a switch

The live voltage may shift from idle by at most 2% of nominal. The loaded rail and its neighbor must each stay within ±5% of their own nominal voltages. Keep the sign when recording a reading. With S7 closed, for instance, TST17 should read near −5 V. If the live and switched posts differ by more than about 50 mV, check the switch contacts. That threshold is an estimate.

Suppose S4 is closed and TST4 reads +5.01 V, TST14 reads +4.99 V and TST10 reads +0.01 V, all relative to TST3. Tester resistor R5 has 4.99 − 0.01 = 4.98 V across it. At 22.0 Ω it draws 226 mA and dissipates 1.13 W. The switch drops 5.01 − 4.99 = 0.020 V, or 20 mV. Its estimated contact resistance is 0.020/0.226 ≈ 0.088 Ω.

<a id="p51"></a>

### 6   Permitted load combinations

Use only switches from one profile at a time. Start with every switch off and fit the verified mask with power disconnected and the board discharged. Turn every switch off between profiles.

| Profile | Add switches in order | Nominal W | Cold W | Drift W |
| --- | --- | --- | --- | --- |
| Base | 6, 4, 7, 3, 9, 1, 10 | 13.69 | 15.89 | 16.25 |
| Analog | 3, 9, 1, 10, 2, 11 | 15.01 | 17.40 | 17.80 |
| Digital | 6, 4, 7, 3, 9, 1, 10, 5, 8 | 15.63 | 18.13 | 18.55 |

#### Calculating the load power

For nominal power, add V²/R for the closed branches. For Cold, raise the voltage magnitudes by 5% and reduce the ceramic resistor values by 5% and the chip resistor values by 1%. For Drift, multiply each of those reduced resistances by 0.9775. Actual hot resistances can differ. A separate calculation checks the series and parallel arithmetic by solving the whole network for all 2,048 switch combinations under each set of assumptions.

Never close all eleven switches. The nominal total of 19.72 W rises to 22.86 W in the cold calculation. The three masks allow 560 distinct combinations including all switches off. These calculations assume ideal contacts and an intact return.

#### Applying a load profile

After startup at 2.40 A, use 12.00 V with a limit no higher than 2.50 A. That setting corresponds to 30 W, so keep measured input strictly below 30 W with room for meter error. Add one load at a time and wait for current to settle without limiting. After five minutes at the full profile, record every output, including unused ones, and TST10 relative to TST3. Investigate any return voltage above about 20 mV in magnitude.

Measure each switched post relative to TST10. If both readings use TST3 as the reference, wait for them to settle and subtract the signed TST10 reading from the signed post reading. Divide by the actual branch resistance to estimate current. Add the currents on each rail and multiply their total magnitude by the voltage magnitude. Keep total output below 20 W and check each shared pair against the [current limits](#p5). Near a limit, verify currents independently while the resistors are hot.

> Monitor input and output together. A resistor draws less current when voltage falls, so low power can accompany a failed output. Turn every switch off and check recovery before shutdown.

<a id="p52"></a>

### 7   Record regulation and efficiency

Use a separate sheet for each board and source. Note the uncertainty of any reading close to a limit. The first four columns use a 12.00 V input. The last two use the Base load at the other input voltages. Record rail voltages relative to TST3.

Board __________   Source and cable ____________________   Date __________

Ambient ______ °C   Operator ____________________   DMM ____________________

| Reading | Idle | Base | Analog | Digital | 11.64 V | 12.36 V |
| --- | --- | --- | --- | --- | --- | --- |
| TST1  +15 |  |  |  |  |  |  |
| TST2  +12 |  |  |  |  |  |  |
| TST4  +5 |  |  |  |  |  |  |
| TST5  +3.3 |  |  |  |  |  |  |
| TST7  −5 |  |  |  |  |  |  |
| TST8  −12 |  |  |  |  |  |  |
| TST9  −15 |  |  |  |  |  |  |
| TST10  mV |  |  |  |  |  |  |
| J1 volts |  |  |  |  |  |  |
| Input A |  |  |  |  |  |  |
| Input W |  |  |  |  |  |  |
| Output W |  |  |  |  |  |  |

#### Line regulation

Apply Base in the approved order. Compare the outputs at 11.64, 12.00 and 12.36 V measured at the plug. Stay within this range. At 12.36 V the 30 W limit corresponds to about 2.427 A, so lower the current limit to leave a margin. Check every output and restore 12.00 V. For each output, subtract the lowest reading from the highest. Investigate a difference above about 1% of nominal voltage. Every reading must stay within its signed range.

#### Comparing voltage and power readings

For DC error, compare the reading with nominal voltage. To find load regulation, hold the input voltage constant and compare the loaded and idle readings. For line regulation, hold the load constant and vary the input voltage. In each case, divide the absolute difference by the nominal voltage magnitude and multiply by 100 to get a percentage.

Efficiency in percent equals 100 × external output power / J1 input power. Measure both at the same time or verify that the load is steady. Record where you measured so you account for lead losses consistently. A result above 100% indicates an error in readings, signs, timing or arithmetic.

<a id="p53"></a>

### 8   Oscilloscope connections

An oscilloscope plots voltage against time. On most bench instruments the ground clips connect to one another and to protective earth. A misplaced clip can short a rail, so identify every path to earth before connecting equipment.

#### Choosing the probe reference

For J1 and TP1 use an isolated differential probe with its negative lead on TP2. Measure TP3, TP5 and TP6 against TP4. At the tester, measure the seven output posts relative to TST3 and the load resistors relative to TST10. TST6 is the second independent sense contact.

Use the [Rev 6 locator](#p62) with the components facing up. Verify the copper and reference before attaching each probe. Never assume the nearest end of a capacitor connects to ground. C27 and C28 return to −15V_PRE, while C41 and C42 return to −5V_PRE.

#### Ground clips and differential probes

Keep protective earth intact. Use an isolated source with no unintended earth connections. Attach ordinary ground clips only to verified output GND. Never attach them to TP2, a negative output, SW, the tab of U6 or the exposed pads of U4 or U7. To measure a negative rail, place the probe tip on that rail. If the ground path is uncertain or both voltages can change relative to earth, use a suitably rated differential probe. It measures the difference between its inputs.

> Secure the probes with power removed. A holder and short ground spring keep the loop small. If a probe could bridge pads, the supplier must provide safe access before testing. Never attach it with the board live.

<a id="p54"></a>

### 9   Measure ripple and headroom

Verify the DC voltage and its sign before selecting AC coupling. AC coupling hides the steady voltage so you can enlarge the small fluctuations around it.

#### Oscilloscope settings for ripple

Set the probe and oscilloscope to 10×. Select a 1 MΩ input and 20 MHz bandwidth. Turn averaging off. Never connect a powered rail directly to a 50 Ω input.

Start at about 10 mV/div and 2 µs/div. Each division (div) is one square on the screen. Sample at 100 million samples per second (100 MS/s) or faster. With the tip and spring on the same GND pad, check that noise stays below about 6 mV peak to peak. Correct excess noise before assessing the supply.

For each output, use the ground pad in the Spring column. Compare the fast trace with a 1 ms/div trace using peak detection and record the larger value. Repeat at idle and under each verified profile, following the shutdown and mask rules. Check spikes separately at full bandwidth. Never subtract one peak to peak noise reading from another.

| Rail | Tip | Spring | mVpp | Idle | Base | Analog | Digital |
| --- | --- | --- | --- | --- | --- | --- | --- |
| +15 | C22.1 | C22.2 | 100 |  |  |  |  |
| +12 | C25.1 | C25.2 | 50 |  |  |  |  |
| +5 | C62.1 | C62.2 | 50 |  |  |  |  |
| +3.3 | C63.1 | C63.2 | 33 |  |  |  |  |
| −5 | F4.2 | C50.1 | 50 |  |  |  |  |
| −12 | C39.2 | C39.1 | 50 |  |  |  |  |
| −15 | F3.2 | C63.2 | 100 |  |  |  |  |

#### Checking for dropout with DC coupling

Restore DC coupling and keep the 20 MHz limit. Start near 2 V/div and adjust the offset to avoid clipping. For each profile, especially Analog, record the minimum at TP6 and maximum at C38.2 relative to output ground. Throughout steady operation TP6 must stay above +14.5 V and C38.2 must stay more negative than −14.5 V.

TP6 minimum V   Base ______   Analog ______   Digital ______

C38.2 maximum V   Base ______   Analog ______   Digital ______

> At C38 the least negative value comes closest to dropout. If either input fails its limit under load, compare it with the corresponding U5 or U6 output at that instant. Idle readings alone cannot establish this margin.

<a id="p55"></a>

### 10   Capture startup and load steps

A meter may miss an overshoot or several attempts to start in the first 50 ms. An oscilloscope can record what happens before the bus voltage rises and how long each output takes to settle.

#### Capturing each output during startup

With power disconnected and the board discharged, secure the probe for channel 1 (CH1) at TP3 and the probe for channel 2 (CH2) at the selected live post. Reference both to verified output ground. Use DC coupling, 5 V/div and 100 ms/div. Trigger as TP3 rises through 5 V and retain about a fifth of the screen before the trigger. Check each of the seven outputs separately, first unloaded. Only after qualification of each load branch and a separate review of start current, repeat with Base selected under the [combined load limits](#p51). Monitor input power throughout.

For each output with Base selected, switch SW1 off for one second and then back on. Record five starts this way without changing the wiring. Each voltage must enter its signed range within 500 ms and stay there. Observe it for at least two more seconds. Investigate any overshoot beyond the outer limit, repeated starts or resets. If startup fails under load, check for input current limiting.

#### Capturing a change in load

With power disconnected and the board discharged, connect CH1 to the live post with AC coupling at about 100 mV/div. Use DC coupling on CH2 at the switched post with about 5 V/div, or 2 V/div for S6. Start at 1 ms/div. Trigger CH2 at half the signed voltage on a rising edge for positive outputs and a falling edge for negative outputs. Reverse the trigger slope when the switch opens. Repeat with DC coupling on CH1 to check the final level.

| Already on | Toggle | CH1 / CH2 TST | Peak below | Settling ms |
| --- | --- | --- | --- | --- |
| None | S6 | 5 / 16 | 165 mV |  |
| S4 | S5 | 4 / 15 | 250 mV |  |
| S7 | S8 | 7 / 18 | 250 mV |  |
| None | S3 | 2 / 13 | 600 mV |  |
| None | S9 | 8 / 19 | 600 mV |  |
| S1 | S2 | 1 / 12 | 750 mV |  |
| S10 | S11 | 9 / 21 | 750 mV |  |

Start each row with all switches off. Close only the switch listed under Already on, if any, then operate the switch in the Toggle column. The targets are an excursion below 5% and a return to within 2% of the new level in 5 ms without sustained ringing. A bouncing contact can produce several edges, so the switch only approximates a single current step.

<a id="p56"></a>

### 11   Thermal tests and acceptance criteria

Once the bench tests pass, the supplier repeats idle and load checks with the intended isolated, regulated 12 V, 3 A adapter. The test engineer verifies polarity, ground continuity and DC input monitoring. Test in open air first. Once the board passes, repeat all three profiles with the lid fastened.

#### Temperature records for each supervised run

Begin with cool boards in still air. Record all temperatures in °C and keep heat from the tester away from the supply. Log the ambient temperature and every output voltage and current. Use insulated sensors on the jack, contacts, U12, R56, D2, D15 and other rectifiers, inductors, PTCs, capacitors, beads, ICs, support bars, switches and guard. Include the [case underside](#p35), lid and walls. Repeat the ripple measurements while warm.

Set ________   Case __________   Adapter and cable ______________   Board ________

| Minutes | Air | U12 | U2 | U5 | U6 | U8 | U11 | J1 | Lid | Underside | Hottest |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 |  |  |  |  |  |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |  |  |  |  |  |
| 10 |  |  |  |  |  |  |  |  |  |  |  |
| 15 |  |  |  |  |  |  |  |  |  |  |  |
| 30 |  |  |  |  |  |  |  |  |  |  |  |
| 45 |  |  |  |  |  |  |  |  |  |  |  |
| 60 |  |  |  |  |  |  |  |  |  |  |  |
| +10 |  |  |  |  |  |  |  |  |  |  |  |
| +20 |  |  |  |  |  |  |  |  |  |  |  |

Subtract ambient temperature from the hottest reading. Monitor for at least an hour and until that difference changes by less than 1 °C in 15 minutes. Extend the log as needed and let the boards cool between profiles.

Stop if heating accelerates, a supply component reaches 80 °C or a connector or accessible enclosure surface reaches 50 °C. Any lower applicable limit takes precedence. Apply separate limits for the resistors, adapter and guard. These thresholds cannot establish safe touch or junction temperatures.

#### Recording the outcome

Record the revision, environment, source, load, instruments and findings. Mark only completed tests within limits as PASS. Use HOLD for uncertainty, missing checks or unresolved problems. Shut down and investigate any failed check.

At nominal values the tester draws up to about 436 mA on each 15 V output, 421 mA on each 5 V output, 80 mA on each 12 V output and 150 mA at 3.3 V. The supplier needs separate tests to verify the full current limits, operation in a closed case, timed supply interruptions, emissions and survival under fault conditions.

Result __________   Tests outstanding ________________________________

## Chapter 7 • Amplifier examples

<a id="p57"></a>

### Choosing supply voltages for an amplifier

On an operational amplifier, the + and − beside the signal inputs tell you which way the output moves. Raise the voltage at + and the output tends to rise. Raise it at − and the output tends to fall. The amplifier draws power through separate pins.

#### When the input voltages are nearly equal

An operational amplifier, or op amp, has enough gain for a tiny voltage difference between its inputs to produce a large change at the output. Suppose the voltage at the noninverting input (+) rises. The output rises too. Feeding some of that rise back to the inverting input (−) narrows the difference. With stable feedback and the amplifier operating within its limits, the two input voltages stay nearly equal. Both inputs draw very little current.

Check the range of voltages both inputs can accept, called the common mode range, and how far the output can swing with the intended load. An amplifier running from 0 V and +5 V cannot produce −2 V. Its output stops at the lower limit and the inputs may no longer match. Some older amplifiers need several volts of clearance from a supply rail.

#### Preparing the three classroom circuits

The lab supplier provides each example as a separate assembled circuit. Each needs the specified IC in a dual inline package with eight pins (DIP-8), a solderless breadboard, insulated male jumpers, 1% resistors rated for 0.25 W, bypass capacitors and the indicated source or control. The instructor checks one circuit at a time on a verified supply with the tester removed. All wiring changes require the [shutdown procedure on page 45](#p45).

The IC straddles the breadboard’s center gap. Viewed from above with the notch up, pins 1 to 4 run down the left and 5 to 8 run up the right. The instructor verifies the package drawing and checks for breaks in the breadboard strips with power disconnected. A split supply needs three separate strips for positive voltage, 0 V and negative voltage.

The supplier routes short power and return wires together and places 100 nF, 50 V ceramic capacitors at the IC pins shown in each table. The diagrams show the signal paths. Before applying a signal, the instructor checks voltage and polarity at the power pins and verifies the connections to any unused amplifier.

> Never apply a negative signal to an ordinary 3.3 V microcontroller input. Even +5 V can exceed its rating. The microcontroller needs a circuit that scales and shifts the signal into the permitted range and protects the input. The instructor must verify all three functions before connecting the microcontroller. Keep USB VBUS isolated.

<a id="p58"></a>

### LM358P • sensor voltage buffer

Connecting a load to a position sensor can change the voltage you want to measure. Here a 10 kΩ potentiometer represents the sensor. The LM358P copies its voltage while drawing very little current from it. This circuit, called a voltage follower, supplies the current the load needs.

![The wiper drives pin 3. Connecting output pin 1 directly to pin 2 makes the output follow the input with a gain of one.](figures/buffer.png)

_The wiper drives pin 3. Connecting output pin 1 directly to pin 2 makes the output follow the input with a gain of one._

| Connection | LM358P dual amplifier in a DIP-8 package |
| --- | --- |
| Power | J2.6 supplies +5 V to pin 8. J2.7 connects to the 0 V strip and pin 4. A 100 nF capacitor connects pins 8 and 4. |
| Sensor supply | The 10 kΩ linear potentiometer connects between J2.5 (+3.3 V) and 0 V. Its movable contact, the wiper, feeds pin 3. Keep the wiper voltage between about 0.5 and 2.0 V. |
| Feedback and load | Pin 1 connects to pin 2 and drives a 10 kΩ load to 0 V. The meter reads pin 1 relative to 0 V. |
| Second amplifier | Pin 5 shares the wiper connection. Pin 7 connects directly to pin 6 and drives no other load. |

#### Voltage with and without the buffer

Halfway along the potentiometer, the wiper divides the resistance into two 5 kΩ sections. With no load it sits near 1.65 V. Connecting a 10 kΩ load directly from the wiper to ground puts it in parallel with the lower 5 kΩ section. Their combined resistance is about 3.33 kΩ, so the wiper voltage falls to 3.3 × 3.33/8.33 ≈ 1.32 V.

With the buffer in place, pin 3 draws so little current that the wiper stays close to 1.65 V. Pin 1 follows that voltage and supplies about 0.165 mA to the 10 kΩ load, drawing its power from the +5 V supply.

> The LM358 has limited input and output range near the positive supply. Keeping the wiper in the specified range leaves some margin. A small difference between the wiper and output voltages is normal. For a large error, the instructor checks pin numbers, feedback, ground continuity and clipping.

<a id="p59"></a>

### TL072CP • amplifying a bipolar signal

An alternating signal centered on zero needs room to swing in both directions. With ±12 V supplies, the first amplifier in the TL072CP can reproduce both halves of the waveform at three times the input amplitude.

![The divider returns one third of the output to pin 2. Feedback adjusts the output until this voltage nearly equals the voltage at pin 3.](figures/noninv.png)

_The divider returns one third of the output to pin 2. Feedback adjusts the output until this voltage nearly equals the voltage at pin 3._

| Connection | TL072CP dual amplifier in a DIP-8 package |
| --- | --- |
| Power | J2.8 supplies +12 V to pin 8 and J2.2 supplies −12 V to pin 4. J3 connects to a separate 0 V strip. Each supply pin has its own 100 nF ceramic capacitor to that strip. |
| Signal | A generator with low output impedance feeds pin 3 a 1 kHz sine wave at 1.00 V peak to peak with zero offset. The instructor verifies that the generator can share the circuit ground. Its return connects to 0 V. A 100 kΩ resistor connects pin 3 to 0 V so the input has a defined voltage even without the generator. |
| Feedback | A 20 kΩ resistor connects output pin 1 to pin 2. A 10 kΩ resistor connects pin 2 to 0 V. The instructor measures pin 1 relative to 0 V with the oscilloscope set to high input impedance. |
| Second amplifier | Pin 5 connects to 0 V. Pin 7 connects to pin 6 and drives no other load. |

#### Expected gain and waveform

The divider feeds 10/(20 + 10) of the output back to pin 2. To match pin 3, the output must swing three times as far as the input. The gain is 1 + 20/10 = 3. Input peaks of +0.50 V and −0.50 V should produce +1.50 V and −1.50 V in phase with the input, about 3 V peak to peak. The instructor checks the amplitude at pin 3 because some generators display the voltage they would deliver into 50 Ω.

A flat lower half of the waveform can mean that pin 4 connects to 0 V instead of −12 V. Never attach a ground clip to pin 4. The instructor checks pin 4 relative to the verified 0 V strip, which also connects to the generator and oscilloscope returns.

<a id="p60"></a>

### LM741 • inverting a DC voltage

A positive voltage at the wiper produces a negative output in this circuit. The LM741 contains one amplifier, so its power and output pins differ from those of the two dual amplifiers.

![Feedback holds pin 2 near zero. Although its voltage nearly matches ground, there is no wire between pin 2 and the ground strip.](figures/invamp.png)

_Feedback holds pin 2 near zero. Although its voltage nearly matches ground, there is no wire between pin 2 and the ground strip._

| Connection | LM741 in a DIP-8 package |
| --- | --- |
| Power | J2.9 supplies +15 V to pin 7 and J2.1 supplies −15 V to pin 4. J3 connects to 0 V. Each supply pin has a 100 nF ceramic capacitor to 0 V. |
| Input | A 10 kΩ linear potentiometer connects between J2.5 (+3.3 V) and 0 V. The wiper feeds pin 2 through 10 kΩ. Pin 3 connects to 0 V. |
| Feedback and meter | A 20 kΩ resistor connects output pin 6 to pin 2. With COM at 0 V, the instructor measures the DC voltage at the wiper with the load connected, then at pin 6. |
| Unused pins | Offset adjustment pins 1 and 5 and unused pin 8 remain open. |

#### Why the sign reverses

If the connected wiper reads +1.00 V, about 1 V/10 kΩ = 100 µA flows toward pin 2. Since the amplifier takes very little of that current, almost all of it flows through the 20 kΩ feedback resistor. The resulting 2 V drop puts pin 6 about 2 V below pin 2, or −2.00 V. If the wiper reads +2.00 V, expect about −4.00 V.

The 10 kΩ input resistor draws current from the potentiometer. In the equation Vout ≈ −2 × Vin, use the wiper voltage measured with that resistor connected. A wire from pin 2 to ground would divert the current that makes the feedback circuit work.

> At +3.3 V across the input resistor, the calculation gives −6.6 V. The ±15 V supply allows that swing. With ±5 V supplies the amplifier would reach its limit before the output could fall to −6.6 V.

## Appendix • Design records and drawings

<a id="p61"></a>

### Design records and component data

The [KiCad project](../kicad/12v-3a-to-8rail-rev6.kicad_pro) contains the editable design. Use KiCad 10 with the local symbol and footprint tables. Keep the board, schematic and libraries together.

| Record | What to check |
| --- | --- |
| [Assembly and fabrication notes](../README.md) | Supplier responsibilities, assembly options, mechanical fit, masks and the open qualification items. |
| [BOM](../jlcpcb/12v-3a-to-8rail-rev6-jlcpcb-bom.csv) and [placement file](../jlcpcb/12v-3a-to-8rail-rev6-jlcpcb-cpl.csv) | 159 fitted parts, including four through hole parts. Check library rotations against the actual parts. |
| [Verification record](../verification/release-checks.txt) | Net assignments, matched parts, paste, holes, copper and ZIP comparison. |
| [Simulation guide](../simulation/ltspice/README.md) | The test circuits, operating assumptions and data behind the plots. |
| [Rev B mechanical files](../../rev5_tester_revB/mechanical/) | Guard, supports and mask options. Confirm switch direction before choosing a mask. |

#### Device references

TI publishes the data sheets for the [TPS54302](https://www.ti.com/lit/ds/symlink/tps54302.pdf), [TPS55340](https://www.ti.com/lit/ds/symlink/tps55340.pdf), [TPS54560](https://www.ti.com/lit/ds/symlink/tps54560.pdf), [TPS25921A](https://www.ti.com/lit/ds/symlink/tps25921a.pdf) and [TPS259470A](https://www.ti.com/lit/ds/symlink/tps25947.pdf). Check the package pin map, operating limits and thermal conditions for the suffix in the BOM.

ST supplies the [LDL1117](https://www.st.com/resource/en/datasheet/ldl1117.pdf) and [L78M](https://www.st.com/resource/en/datasheet/l78m.pdf) documentation. See onsemi for the [MC79M12](https://www.onsemi.com/pdf/datasheet/mc79m00-d.pdf). Confirm the tab voltage before specifying a heat sink.

> The [assembly locator](#p62) and schematics on [pages 63](#p63) and [64](#p64) identify physical parts and electrical connections. These drawings cannot establish thermal performance or supplier acceptance.

<a id="p62"></a>

### Rev 6 assembly locator

[Rev 6 assembly locator](../renders/assembly-locator.pdf)

<a id="p63"></a>

### Rev 6 supply schematic

[Rev 6 supply schematic](../12v-3a-to-8rail-rev6-schematic.pdf)

<a id="p64"></a>

### Rev B tester schematic

[Rev B tester schematic](../../rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf)
