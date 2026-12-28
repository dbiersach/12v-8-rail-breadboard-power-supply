# The 8-Rail Breadboard Power Supply

Theory of operation • Rev 5 supply and Rev B load tester

**Dave Biersach**

Engineering prototypes. Read the test boundaries before using the wiring examples.

## Contents

**1   Why seven voltages?**

- [Powering analog and digital circuits](#p3)
- [Choosing a bench power supply](#p4)
- [Pin limits and the power budget](#p5)
- [Current, power and energy](#p6)
- [The 12 V DC adapter](#p7)
- [Reading the drawings](#p8)

**2   Inside the supply**

- [Power supply block diagram](#p9)
- [J1 to TP1 • the unswitched input](#p10)
- [Q1 and the voltage window](#p11)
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
- [Printed circuit board layout](#p22)

**3   Failure modes and simulation**

- [Voltage ripple and transients](#p23)
- [Feedback stability and ringing](#p24)
- [Power losses and heat dissipation](#p25)
- [Troubleshooting the supply](#p26)
- [Rev 3 • the original LTspice trace](#p27)
- [Shared return impedance](#p28)
- [Rev 5 • three numerical studies](#p29)
- [Rev 5 and Rev B together in LTspice](#p30)
- [Startup timing for all seven outputs](#p31)
- [Inrush current at the input](#p32)
- [The power drawn by each profile](#p33)
- [All seven outputs under load](#p34)
- [Response to a sudden change in load](#p35)
- [Interaction between supply rails](#p36)
- [Ripple under the three loads](#p37)
- [Limitations of the LTspice model](#p38)
- [Options for improving the design](#p39)

**4   The passive tester**

- [The Rev B resistive load tester](#p40)
- [Load current and voltage sensing](#p41)
- [Switches, test points and loads](#p42)
- [Series and parallel load resistors](#p43)
- [Tester supports, guard and switch masks](#p44)

**5   Systematic verification**

- [The test plan and stop rules](#p45)
- [1   Check the tester with power off](#p46)
- [2   Locate the supply test points](#p47)
- [3   Reverse current and initial startup](#p48)
- [4   Connections and checks without a load](#p49)
- [5   One switch at a time](#p50)
- [6   Permitted load combinations](#p51)
- [7   Record regulation and efficiency](#p52)
- [8   Oscilloscope connections](#p53)
- [9   Measure ripple and headroom](#p54)
- [10   Watch startup and load steps](#p55)
- [11   Thermal tests and acceptance criteria](#p56)

**6   Practical op-amp circuits**

- [Choose rails for the signal](#p57)
- [LM358P • buffer a sensor](#p58)
- [TL072CP • amplify a bipolar signal](#p59)
- [LM741 • invert a DC measurement](#p60)

**Appendix A   Project references**

- [Design files and simulations](#p61)
- [Component index](#p62)

**Appendix B   Public reading**

- [Power conversion and protection](#p63)
- [Measurement and further study](#p64)

**Appendix C   TI model comparison**

- [Manufacturer models and their limits](#p65)
- [Startup of the board and the U8 eFuse](#p66)
- [Power at the input, socket and load bank](#p67)
- [The −5 V dip under the Digital load](#p68)
- [Rail voltages and inductor currents](#p69)
- [How to distinguish drift from ripple](#p70)

**Appendix D   Assembly and schematics**

- [Rev 5 assembly locator](#p71)
- [Rev 5 supply schematic](#p72)
- [Rev B tester schematic](#p73)

## Chapter 1 • Why seven voltages?

<a id="p3"></a>

### Powering analog and digital circuits

A microphone signal can swing above and below ground, but the analog input on a typical microcontroller can only read voltages between ground and a positive limit.

Consider a sound level meter built around a microphone, an amplifier and a 3.3 V microcontroller. The amplifier can use positive and negative supplies to reproduce both halves of the waveform. Before the microcontroller can read the signal, the circuit must also shift it into the range its input can accept. A 5 V display would need its own supply rail as well.

![The 12 V adapter plugs into the left side of the Rev 5 board. The output sockets are on the right.](../../rev5/renders/rev5-3d-front-left.png)

*The 12 V adapter plugs into the left side of the Rev 5 board. The output sockets are on the right.*

#### Seven output voltages and a common ground

The Rev 5 board converts the output of one isolated 12 V DC adapter into seven fixed voltages. All seven outputs share a common ground, which counts as the eighth rail. A single board can power an amplifier at ±15 V, a filter at ±12 V and a microcontroller at +3.3 V, provided their combined load stays within the limits on page 5.

To check how well the supply holds each voltage under load, the test engineer can plug the Rev B tester into the output sockets in place of the experiment.

> Both boards are prototypes. The component values and connections come from the design files. Calculations and simulations help the test engineer plan the bench tests, but the continuous current ratings depend on measurements made on the assembled boards.

<a id="p4"></a>

### Choosing a bench power supply

If your circuit needs both ±12 V and ±15 V, check whether the supply provides both pairs at once. Some models let you use only one pair at a time.

#### Output voltages available from four designs

| Design | Available outputs | Practical limitations |
| --- | --- | --- |
| Sunhayato SRX-42PS | +5 V with a switch selecting ±12 V or ±15 V | A circuit that needs ±12 V and ±15 V at the same time requires a second supply. |
| Digilent Analog Discovery Studio | Fixed ±12 V, +5 V and +3.3 V, plus two programmable supplies reaching ±5 V | The fixed outputs include ±12 V but omit ±15 V. |
| Analog Devices MAXREFDES1316 | USB input, +5 V and three adjustable outputs including a negative one reaching −11 V | The negative output reaches −11 V, so this design cannot supply a circuit that requires −12 V. |
| Rev 5 prototype | ±15 V, ±12 V, ±5 V and +3.3 V from one 12 V input | All seven voltages are available at once, but the outputs share a ground and cannot be adjusted. |

#### When fixed voltages are useful

Most digital circuits need only a positive supply, so a lab that works mainly with microcontrollers may have little use for the three negative outputs. For someone building a modular synthesizer, the first question is often whether the supply can deliver enough current at ±12 V to run all the modules.

Fixed outputs save time in a teaching lab where each class builds the same circuit. If you work on a variety of prototypes, you may prefer two adjustable outputs, each with its own meter and current limit. The examples in Appendix B illustrate these choices, but they tell us little about market demand or why manufacturers chose those designs.

> Seven outputs give you 21 possible pairs of voltages, even before you count ground. A misplaced jumper can put 15 V on a logic input. During startup, one rail can feed current into a chip before its own supply comes on.

<a id="p5"></a>

### Pin limits and the power budget

Read J2 from the bottom with the component side up, title upright and jack to the left. The table gives the project's initial open-air screening limits at the socket.

| J2 | Label | DC window (V) | Max test A | W at label | Ripple mVpp |
| --- | --- | --- | --- | --- | --- |
| 1 | −15 V | −15.75 to −14.25 | 0.50 | 7.50 | 100 |
| 2 | −12 V | −12.60 to −11.40 | 0.10 | 1.20 | 50 |
| 3 | −5 V | −5.25 to −4.75 | 0.50 | 2.50 | 50 |
| 4 | GND | Reference | See below | — | — |
| 5 | +3.3 V | +3.135 to +3.465 | 0.25 | 0.825 | 33 |
| 6 | +5 V | +4.75 to +5.25 | 0.50 | 2.50 | 50 |
| 7 | GND | Reference | See below | — | — |
| 8 | +12 V | +11.40 to +12.60 | 0.10 | 1.20 | 50 |
| 9 | +15 V | +14.25 to +15.75 | 0.50 | 7.50 | 100 |

> Max test A is the initial external load ceiling for one output. No guaranteed maximum continuous current or separate connector-contact rating is established. An attached part may need tighter voltage or noise limits. The ripple figures are investigation thresholds at 20 MHz bandwidth.

#### Four constraints apply at once

**Per pin.** Stay within the individual ceilings above. J2.4, J2.7 and J3.1 through J3.4 are common ground. There is no documented independent amp allowance per ground pin. Parallel contacts can share unequally. The weakest wire, contact or breadboard strip may set a lower limit.

**Per family.** Add current magnitudes on +5 and +3.3, on +15 and +12, and on −15 and −12 separately. Keep each pair below 1 A. This extra constraint still applies if individual limits are ever reconsidered.

**Outputs.** Sum the actual voltage magnitude times the external current magnitude on each rail. Stay below 20 W, including measurement uncertainty. All seven listed ceilings together would be 23.225 W at nominal voltage.

**Input.** Keep measured DC power at J1 below 30 W. At 12.00 V that means less than 2.50 A. The specified regulated, isolated 12 V, 3 A adapter has 36 W of nameplate capacity. That is a source rating, not permission to use 36 W here.

<a id="p6"></a>

### Current, power and energy

Voltage tells us how much energy each unit of charge can transfer. Current tells us how much charge passes per second. Multiplying the two gives the energy transferred per second.

#### Power dissipation in resistor R5

Closing S4 on the tester places a 22 Ω resistor across +5 V and ground. A volt is a joule per coulomb. An ampere is a coulomb per second. A watt is a joule per second. The Ω symbol means ohms, the unit of resistance.

| Question | Calculation | Meaning |
| --- | --- | --- |
| How much current? | I = V/R = 5/22 = 0.227 A | About 227 mA passes through R5. |
| How much power? | P = VI = 5 × 0.227 ≈ 1.14 W | This becomes heat in the resistor. |
| How much energy? | E = Pt ≈ 1.136 × 60 = 68.2 J | A minute deposits 68 joules. Some escapes while the resistor warms. |
| What if voltage rises 5%? | P = V²/R = 5.25²/22 = 1.25 W | Heat rises by 10.25% at fixed resistance. |

#### Power dissipation on the negative rail

With S7 alone the second 22 Ω resistor sits between ground and −5 V. Conventional current flows from the higher potential, 0 V, toward −5 V. Both the current direction and voltage sign reverse relative to S4. Their product stays positive. Together the resistors dissipate about 2.27 W even if their return currents cancel at P3.

#### Calculating efficiency

Suppose a set delivers 15 W while the plug measures 12.0 V and 1.50 A. The board receives 18 W. Its efficiency is 15/18, or 83%. The difference, 3 W, heats the supply and its connections. In this example the tester still gives off another 15 W. A measurement at the wall would include the adapter's losses as well.

> For metric prefixes, k means a thousand, m a thousandth, µ a millionth, n a billionth and p a trillionth. A 100 nF capacitor is 0.1 µF. A 10 kΩ resistor is 10,000 Ω.

<a id="p7"></a>

### The 12 V DC adapter

The electrical boundary of this project is a barrel plug. The conversion from household mains to isolated low voltage belongs inside a separate, enclosed adapter.

#### Why a transformer needs changing current

A changing current in a coil sets up a changing magnetic field. A nearby coil sharing that field develops a voltage. A transformer can therefore transfer energy without a metal connection between its two windings. In an ideal transformer the voltage ratio follows the turns ratio. Half as many turns gives half the voltage and, for equal power, twice the current.

Steady DC creates no continuing change in the field. A conventional line-frequency supply uses alternating mains directly in a transformer, a diode bridge to steer both half cycles into one polarity and a capacitor to fill the gaps. On 60 Hz mains the full-wave charging pulses arrive 120 times per second.

#### How a small adapter can do the same job

A common switching adapter first rectifies the mains, then switches rapidly through a magnetic component. In one common arrangement, a flyback converter, energy builds in the magnetic field during one part of the cycle and reaches the isolated secondary during the other. A rectifier and capacitor supply DC. Feedback adjusts transferred energy as the load changes.

This explains a possible adapter. The project specifies the output and isolation, without establishing the exact internal circuit of any particular adapter. Keep mains equipment closed. Use an appropriately certified, isolated, regulated 12 V DC source with a center-positive 5.5 × 2.1 mm plug rated for the required current.

#### What is actually on Rev 5

L1 through L4 each store energy in a single winding. L6 filters the input. L5 has two coupled windings but a continuous wire path through each. It filters noise. The board offers no further galvanic isolation, the absence of a direct conductive path between circuits.

> Never substitute a 12 V AC transformer, a laptop adapter or an unregulated source. A matching barrel plug establishes mechanical fit only. SW1 leaves the entrance circuit energized.

<a id="p8"></a>

### Reading the drawings

The large supply schematic uses named connections. Two wire ends carrying the same net name on that sheet are joined by copper, even when they appear in different boxes.

#### Find a component in three views

Start with the schematic for electrical purpose. Use the bill of materials (BOM) for the value and exact orderable device. Then find its reference on the placement drawing or PCB layout. The last two pages reproduce the original sheets for zooming. Reference numbers start again on the tester.

| Mark | Meaning | What to look for |
| --- | --- | --- |
| R, C, L | Resistor, capacitor, inductor | A value and the two nets it joins |
| D, LED, Q | Diode, light source, transistor | Direction, polarity and pin names |
| F, FB | Fuse, ferrite bead | Series elements. An IC pin named FB instead means feedback. |
| U, J, P | IC, jack or socket, mating plug | A dot in J2.6 means pin 6 of J2. |
| SW, S, TP, TST | Switches and measurement points | TP4 is supply ground. TST4 is tester +5 V. |

#### Storage and control

A capacitor stores energy in an electric field. A change in voltage needs charge to enter or leave. At roughly constant current, voltage change equals current × time / capacitance. A 0.1 A deficit lasting 10 µs discharges 10 µF by about 0.1 V.

An inductor stores energy in a magnetic field. Voltage across its winding changes current. In an ideal 10 µH winding, 5 V applied for 1 µs changes current by 0.5 A. Opening its path abruptly can create a large voltage as it tries to keep current flowing.

A transistor lets a small signal control a larger current. Inside an integrated circuit (IC), many transistors form switches, detectors and amplifiers. A regulator compares a sample of its output to a stable reference and corrects the error. That is negative feedback.

> Follow one net. At +5V_PRE the same copper links L1, C7, C8, R1, C6, C11, U2 input and FB1 input. A break at FB1 can leave U2 working even though +5 V is missing at the socket.

## Chapter 2 • Inside the supply

<a id="p9"></a>

### Power supply block diagram

Trace each horizontal path, then look for branches. In the drawing an arrow means power passes through a stage. Every external load also needs a path back.

![PRE marks a raw output, FLT a filtered node and SW a switched feed. Three linear regulators branch off the four switching stages.](figures/tree.png)

*PRE marks a raw output, FLT a filtered node and SW a switched feed. Three linear regulators branch off the four switching stages.*

#### Why the 12 V outputs take a detour

At 12 V in, even a good diode, cable and switch lose some voltage. A conventional linear regulator can only reduce voltage. The +12 V output therefore starts with a boost to roughly +15 V. U5 spends some of that extra voltage maintaining +12 V. U6 does the analogous job from a negative source.

#### Why a fault can affect two outputs

U8 is upstream of both +15 and +12. U11 protects just the external +5 path. U2 has already taken its power upstream. U6 takes its feed before F3. These three branch positions explain why losing one rail sometimes leaves its neighbor alive.

> In the drawing SW after a rail name means a switched supply. A pin called SW on a converter is a rapidly pulsing internal node. Never connect an experiment to the latter.

<a id="p10"></a>

### J1 to TP1 • the unswitched input

An adapter plug can arrive backwards, bounce as it enters, or carry a brief surge. These are different problems. The parts at the jack divide the work.

#### From the center pin to the first reservoir

**J1** is the DC-005-A200 jack. Its 2.0 mm pin accepts the specified plug. Pin 1 feeds F1. Both the sleeve terminal 2 and the jack's auxiliary contact 3 go to GND_IN. The auxiliary contact does no source selection here. TP2 is the input return.

**F1** is a resettable positive-temperature-coefficient fuse (PTC). Its resistance increases as heating takes it through a transition. Its listed 3 A hold and 6 A trip values refer to stated test conditions. A current-limited 3 A adapter could sustain a damaging fault without tripping it. Recovery needs power removed and time to cool.

**D1** is a 40 V, 5 A SS54C Schottky diode. Forward current runs from the fused input to its striped cathode at +12V_D, measured at TP1. Reverse polarity blocks the normal path. Schottky construction helps reduce the forward loss. Even 0.4 V at 2 A would mean 0.8 W concentrated near the jack.

#### What happens on a fast edge

**D2** spans TP1 to TP2. The SMBJ24A transient voltage suppressor (TVS) normally conducts very little. Above breakdown it diverts surge current. Its 24 V standoff describes the quiet region. Its specified clamp can be as high as 38.9 V at the specified pulse current. This part cannot hold a prolonged 19 V mistake down to 12 V.

**C52** (10 µF, 50 V ceramic) accepts rapid changes in current. **C64** (100 µF, 35 V electrolytic) supplies bulk charge and its internal series resistance damps ringing with the cable inductance. Both span the same two nodes. A ceramic alone can exchange energy with the cable several times before losses stop the oscillation.

> SW1 off still leaves D2, C52, C64 and the detector supply connected. Removing power means unplugging J1 and all other sources and verifying discharge.

<a id="p11"></a>

### Q1 and the voltage window

SW1 carries a small control current. Q1 carries the load current. This arrangement lets two voltage detectors override the switch.

#### How a transistor opens the high side

Q1 is an AO4421 P-channel MOSFET. Its insulated gate controls a conductive channel. Pins 1 to 3 are the source at +12V_D, 4 is the gate and 5 to 8 are drains at +12V_SW. Pulling the gate below the source makes it conduct. Bringing the two voltages together switches it off. The relevant quantity is gate voltage minus source voltage.

R20 (47 kΩ) returns the gate to the source for OFF. C61 (1 µF) slows the change, reducing an abrupt turn-on at the cost of time in a partly conducting, hotter state. D14, a 15 V Zener with cathode at the source, limits gate stress. Q1's ±20 V gate rating is a separate limit from its 60 V drain rating.

#### Too little voltage

SW1 joins common pin 2 to pin 1 for ON. Pin 3 is unused. U9, an ATL431A controlled current sink, can then pull the gate down through R21 (10 kΩ). It conducts when REF rises to about 2.5 V above its anode at GND_IN. R34 (27 kΩ) samples TP1, R35 (10 kΩ) returns REF to TP2 and R36 (100 kΩ) feeds back the switched voltage.

With Q1 off and its drain near zero the divider needs roughly 9.93 V at TP1. Once on, the drain also helps feed REF. The falling threshold becomes about 7.81 V. This separation, called hysteresis, helps a marginal source avoid rapid on-off chatter.

#### Too much voltage

U10 is a second ATL431A. R37 (47 kΩ) and R38 (10 kΩ) set about 2.5 × (1 + 47/10) = 14.25 V at TP1. U10 then draws base current through R39 (10 kΩ). This turns on Q2, an MMBT3906 PNP transistor. Current from its emitter to collector pulls Q1's gate toward its source. R40 (10 kΩ) normally returns the base to the emitter.

> These are approximate detector thresholds after D1. Device tolerances, delay, source impedance and stored charge matter. The permitted source remains 12 V DC.

<a id="p12"></a>

### Input noise and filtering

A converter takes pulses of current. With no filter, the adapter cable can carry those pulses out of the board and disturb other equipment.

![The upper and lower L5 paths share a magnetic core. TP2 and TP4 are connected through a winding. There is no external jumper.](figures/filter.png)

*The upper and lower L5 paths share a magnetic core. TP2 and TP4 are connected through a winding. There is no external jumper.*

#### Differential current

Ordinary load current goes out on one conductor and comes back on the other. A disturbance between those two conductors is differential noise. C53 (10 µF) shunts fast current at +12V_SW to GND_IN. L6 (2.2 µH) resists a fast current change. C54 (10 µF) gives it another local path at +12V_LC. The three elements make a capacitor-inductor-capacitor or pi filter.

#### Common-mode current

High-frequency current can also travel the same way on both wires, returning by stray capacitance to nearby objects. In L5 the magnetic effects of ordinary send and return current largely cancel. For common-mode current they reinforce. The TDK ACM7060 choke presents high impedance to that noise. Its 700 Ω designation is a high-frequency figure, not the DC resistance in the adapter circuit.

L5 pins 1 to 4 feed +12V_BUS at TP3. Pins 2 to 3 link GND_IN and board GND at TP4. C1 (100 µF, 35 V) stores charge across this filtered bus. The converter input ceramics keep the fastest current loops local. C64 is on the other side of Q1 and cannot replace C1.

> Joining the jack sleeve directly to J3 gives noise a route around one winding. A grounded instrument or a computer cable can make that connection unintentionally.

<a id="p13"></a>

### U1 • the +5 V buck converter

A linear path from 12 V to 5 V at 0.5 A would throw away 3.5 W. U1, a TPS54302 synchronous buck converter, uses two internal switches to lower the voltage in small packets.

![Idealized continuous conduction. At 400 kHz each cycle takes 2.5 µs. Switch voltage jumps while inductor current changes gradually.](figures/buck.png)

*Idealized continuous conduction. At 400 kHz each cycle takes 2.5 µs. Switch voltage jumps while inductor current changes gradually.*

#### Two intervals in one cycle

**High switch on.** VIN pin 3 drives SW pin 2 toward the bus. Current rises through L1 (10 µH) into +5V_PRE. The load takes part of it. Any surplus charges C7 and C8 (22 µF each). C2 and C3 (10 µF each) plus C5 (100 nF) feed the local pulse from VIN to GND pin 1.

**Low switch on.** The upper device opens. The lower device connects SW close to ground. Current keeps going from ground through that switch and L1 to the load and back to ground. L1 now sees the opposite voltage. Its current falls. The output capacitors cover any deficit. A controlled lower transistor replaces a continuously conducting catch diode during this interval.

#### How long to stay on

For steady current from cycle to cycle the average voltage across L1 must be nearly zero. Ignoring losses, the on fraction or duty cycle is Vout/Vin. With an 11.6 V bus and 5.066 V target it is about 44%. At small loads U1 can skip pulses. The waveform above illustrates a heavier continuous load.

C4 (100 nF) connects BOOT pin 6 to SW. It charges when SW is low and rides upward with SW to power the high-side gate driver. R41 (178 kΩ) and R42 (27 kΩ) divide the bus for EN pin 5, delaying operation until the bus has risen.

<a id="p14"></a>

### U1 feedback and the 3.3 V branch

U1 cannot infer the output voltage just by counting pulses. It samples the voltage after L1 and adjusts what it delivers.

#### Why the target is 5.066 V

At DC, R1 (75 kΩ) from +5V_PRE and R2 (10 kΩ) to ground pass about one eighth of the output to FB pin 4. When that sample reaches 0.596 V the full output is 0.596 × (1 + 75/10) = 5.066 V. A small fall in the sample calls for more energy. A rise calls for less.

C6 (100 pF) parallels R1. It passes rapid changes to FB faster than the resistive divider alone. This feed-forward path shapes how quickly the loop responds. It does not set the DC ratio. U1 senses before FB1 and U11, so losses farther along the +5 V path remain visible at J2.

#### U2 trades efficiency for simplicity

U2 is an LDL1117S33R low-dropout linear regulator. It takes +5V_PRE directly at pin 3. Inside, a reference and amplifier adjust a transistor in series with the load. Increasing conduction restores a sagging output, within the available voltage and current. Pin 1 is GND. Pin 2 and the tab supply +3V3_OUT on J2.5.

| Part | Value | Reason for its location |
| --- | --- | --- |
| C11 | 4.7 µF, 16 V | Input reservoir beside U2. Check that effective capacitance stays at least 1 µF under bias and temperature. |
| C12 and C13 | 10 µF and 100 nF | Hold the regulator output steady and provide a short path for quick changes near U2. |
| C63 | 22 µF | More charge near the socket. The tracks between two capacitors have inductance, so position matters. |

> U2 taps off before U11. An external voltage on J2.5 can drive U2's output. There is no dedicated reverse-blocking switch here. At 250 mA, U2 alone loses roughly (5.066 − 3.3) × 0.25 = 0.44 W, plus its own operating power.

<a id="p15"></a>

### U11 • protection for the +5 V output

A USB cable can provide power even when a project appears to be off. In a simple buck circuit, current entering the output can travel backward through the inductor and a transistor's intrinsic diode into the rest of the supply.

#### Follow the forward path

FB1 is a ferrite bead between +5V_PRE and +5V_FLT. Its magnetic material dissipates some high-frequency noise. C9 (22 µF) and C10 (100 nF) bypass the filtered node to ground. R51 (2.2 kΩ) bleeds charge away and gives small leakage currents a defined path. The filtered node feeds pin 5 of U11.

U11 is a TPS259470A electronic fuse or eFuse. Two series MOSFETs face opposite ways so their internal diodes cannot form a continuous backward path. The controller turns off reverse conduction. Pin 6 feeds J2.6. C62 (22 µF) and C68 (100 nF) supply brief local demand. Pin 8 is ground.

| Control | What it does |
| --- | --- |
| R47, R48, R49 | 33 kΩ, 5.1 kΩ and 10 kΩ form one ladder. Pin 1 sees the lower 15.1 kΩ and pin 2 sees 10 kΩ. At about 1.20 V per comparator, rising enable and overvoltage thresholds are about 3.82 and 5.77 V. |
| R50 at pin 9 | 2.2 kΩ sets a typical active limit near 3334/2200 = 1.52 A. This is well above the 0.50 A external test ceiling. |
| C67 at pin 7 | 4.7 nF controls the output slope. At about 0.426 V/ms the rise to 5.066 V takes about 11.9 ms. |
| Pins 3, 4, 10 | AUXOFF and fault output are unused. ITIMER is open for the shortest response. The device can retry automatically. |

#### Why USB still stays disconnected

Small reverse leakage and a brief transient can remain. Forward current can still flow from this board toward a lower-voltage USB supply. D13, an SMBJ5.0A suppressor across J2.6, absorbs short spikes within its rating. Neither component makes it safe to join two live supplies. Use one source, with USB VBUS physically isolated.

<a id="p16"></a>

### U3 • the +15 V boost converter

The TPS55340 makes the input voltage and the inductor's voltage work together. The switch here connects a node to ground to store energy before delivering it to the output.

![The upper path charges L2. The lower path shows the same L2 delivering current through D3. The capacitor bank holds up the load between deliveries.](figures/boost.png)

*The upper path charges L2. The lower path shows the same L2 delivering current through D3. The capacitor bank holds up the load between deliveries.*

#### Charging and delivery

L2 (10 µH) starts at the bus. When U3's internal transistor pulls SW pins 1, 15 and 16 low, L2 current rises. D3, an SS34 Schottky diode, blocks the output capacitors from discharging through the switch. When the transistor opens, L2 drives SW above the output until D3 conducts into +15V_PRE at TP5. The bus and L2 both supply energy during this interval.

The ideal continuous-duty estimate is 1 − Vin/Vout. At 11.6 V in and 15.117 V out it is about 23%. Raising voltage costs input current. Delivering 15 V at 0.4 A takes 6 W, or at least 0.52 A from 11.6 V even with perfect conversion.

#### Around the IC

C14 and C15 (10 µF each) supply pulse current near VIN pin 2. EN pin 3 follows the bus. R5 (75 kΩ) programs FREQ pin 9. SYNC pin 5 is grounded for internal timing. C18 (100 nF) on SS pin 4 slows the rise of the target. AGND 6, power grounds 11 to 13, exposed pad 17 and reserved pins 10 and 14 all connect to board ground.

C19 (220 µF polymer), C20 and C21 (22 µF each) and C56 (100 nF) span TP5 to ground. The large capacitor covers the interval with D3 off. The smaller parts reduce fast local excursions.

> With U3 idle, L2 and D3 can still pass current from the bus. A voltage at TP5 alone does not prove boost action. A reading close to the bus instead of about 15 V is a useful clue.

<a id="p17"></a>

### U8 • the +15 V output switch

A boost converter has a natural path from input to output. U8 adds a controlled series switch so that the external load need not follow that path during startup.

#### How U3 knows when to stop adding energy

R3 (113 kΩ) and R4 (10 kΩ) sample TP5 for U3 pin 8. The 1.229 V reference gives 1.229 × 12.3 = 15.117 V. Both resistors have 0.1% tolerance because this voltage must also leave room for the +12 V regulator.

R6 (5.1 kΩ) in series with C16 (100 nF) connects U3 COMP pin 7 to ground. C17 (100 pF) bypasses this series pair at high frequency. These parts shape the control amplifier's response so it can correct a slow error without chasing every edge.

#### The TPS25921A at TP5 and TP6

| Connection | Operation |
| --- | --- |
| Pins 4, 5 and 1 | Input at TP5, output at TP6, return to GND. An internal pass transistor controls connection and current for both +15 and +12. |
| R15 and R16 | 82 kΩ over 10 kΩ drives ENUV pin 3. At a typical 1.39 V rising trip the input must reach about 12.79 V. |
| R17 and R18 | 113 kΩ over 10 kΩ drives OVP pin 8. The same typical rising threshold corresponds to about 17.10 V. This protects a broad window, much wider than ±5%. |
| R19 and C55 | 113 kΩ at ILIM pin 7 targets about 1.19 A. A 4.7 nF capacitor at SS pin 2 programs roughly 14.85 ms of rise. Thermal shutdown can lead to a retry. |
| R33 and LED8 | A 10 kΩ resistor from TP5 drives the red LED when active-low FLT pin 6 sinks current on a reported under-, overvoltage or thermal fault. Without TP5 power it can be dark even in failure. |

#### Where the current splits

At TP6, U5 takes its input before FB2. The bead leads to J2.9, with C22 (22 µF) and C23 (100 nF) to ground after the bead. A good TP5 with low TP6 directs attention to U8 or either load. A good TP6 with only J2.9 low points farther downstream.

<a id="p18"></a>

### U4 and U7 • inverting converters

A meter reports the red lead's potential minus the black lead's. Holding a node 15 V below the common return gives a reading of −15 V. The trick is to let the regulator use that lower node as its own zero.

![U4 and U7 use this same circuit. The load connects between board GND and the negative output. The regulator's own GND is down at the raw negative output.](figures/invert.png)

*U4 and U7 use this same circuit. The load connects between board GND and the negative output. The regulator's own GND is down at the raw negative output.*

#### Turn a buck converter upside down electrically

Both chips are TPS54560 step-down regulators used as inverting buck-boost stages. For U4, VIN sees about +11.6 V and the chip ground is −15 V. The chip therefore experiences 26.6 V. From its viewpoint the far end of L3, at board ground, is a positive 15 V output. The chip regulates that separation. The common end stays at zero, so the chip's own ground moves negative.

**Switch closed.** Current runs from the positive bus through the internal high switch, out of SW pin 8 and through L3 to board ground. The inductor gains energy. D4 is reverse biased. The charged output capacitors supply the external load.

**Switch open.** L3 current keeps flowing toward board ground. Its left end drops below the raw negative rail. D4 conducts from that negative rail back to SW. Current flows around the loop through L3, ground and the load or capacitors, pulling charge from the negative node. U7 repeats the process with L4 and D7.

#### How far below zero?

In continuous conduction the ideal duty fraction is the output magnitude divided by the sum of bus voltage and output magnitude. At 11.6 V in, −15 V needs about 56%, and −5 V about 30%. Load current comes through the diode during only part of each cycle, so the winding may carry much more than the load.

> Pin 7 and exposed pad 9 of each IC are live negative nodes. Connecting either to an earth-referenced scope ground can short the rail.

<a id="p19"></a>

### Comparison of the two inverters

The pin functions match. Voltage stress, feedback ratios and start conditions differ. Read each column as a separate circuit.

| Function | U4 supplies −15V_PRE | U7 supplies −5V_PRE |
| --- | --- | --- |
| Bus to local negative | C27, C28 each 10 µF plus C65 100 nF | C41, C42 each 10 µF plus C66 100 nF |
| Bus to board GND | C29 10 µF | C43 10 µF |
| BOOT 1 to SW 8 | C30 100 nF | C44 100 nF |
| Power path | L3 10 µH and D4 SS36, 60 V | L4 10 µH and D7 SS34, 40 V |
| RT/CLK pin 4 | R7 200 kΩ to local return | R11 200 kΩ to local return |
| FB pin 5 | R8 178 kΩ from GND, R9 10 kΩ to −15V_PRE | R12 52.3 kΩ from GND, R13 10 kΩ to −5V_PRE |
| COMP pin 6 | R10 33 kΩ in series with C31 22 nF, paralleled by C32 100 pF | R14 10 kΩ in series with C45 22 nF, paralleled by C46 100 pF |
| Raw reservoirs | C33 220 µF polymer, C34 and C35 each 22 µF | C47 220 µF polymer, C48 and C49 each 22 µF |
| Enable pin 3 | Intentionally open. Internal pull-up permits operation. | R43 178 kΩ from bus and R44 27 kΩ to the moving negative reference. |

#### Read feedback from the chip's viewpoint

Both compare FB to 0.8 V above their own ground. The ratios give 0.8 × (1 + 178/10) = 15.040 V and 0.8 × (1 + 52.3/10) = 4.984 V. These are magnitudes. Both outputs read negative against TP4. The positive ends of C33 and C47 face board GND.

#### Details that matter on a real board

Pin 2 and the local return span the sum of bus and output magnitudes. The 50 V input ceramics and higher reverse rating on D4 allow for that extra stress. The bootstrap capacitors power the moving gate drivers. The timing resistors set frequency. Both compensation networks use their own local negative returns. U7's enable senses a larger voltage once the negative rail builds up, so its restart can differ from U4's.

<a id="p20"></a>

### U5 and U6 • the ±12 V linear regulators

Linear regulators act like continuously adjustable series elements. They avoid adding another switching clock, but their ability to reject disturbances falls as the voltage across them runs out.

| Function | U5 • L78M12CDT | U6 • MC79M12CDTRKG |
| --- | --- | --- |
| Input | Pin 1 from TP6, before FB2 | Pin 2 from −15V_PRE, before FB3 and F3 |
| Return and tab | Pin 2 and tab at GND | Pin 1 at GND. Tab is live at raw −15 V. |
| Input bypass | C24 330 nF | C38 1 µF |
| Output | Pin 3 to J2.8 | Pin 3 to J2.2 |
| Output bypass | C25 10 µF and C26 100 nF | C39 10 µF and C40 100 nF |
| Permanent load | R45 2.2 kΩ | R46 2.2 kΩ |

#### Why draw current when the socket is empty?

Each regulator has operating conditions under which its output accuracy is specified. R45 and R46 provide a predictable minimum load. At 12 V each takes 12/2200 = 5.45 mA, turning about 65 mW into heat. At 11.4 V with a 1% high resistor the load is still about 5.13 mA. These parts trade a little idle efficiency for predictable behavior.

#### Dropout and headroom

Headroom is the input magnitude left over after providing the output. At 15 V in and 12 V out it is 3 V. Dropout occurs when the pass transistor can no longer adjust enough to hold the target. The necessary margin depends on load, temperature and device. The project uses 14.5 V input magnitude as a conservative regulation check for these 12 V stages.

A meter might average +14.65 V at TP6 while a 0.40 V peak-to-peak symmetrical ripple takes the minimum to +14.45 V. The board would miss that check. At C38 the dangerous excursion is toward zero, so look at the maximum signed value. A peak of −14.45 V is also too close to zero.

> At 100 mA and 3 V of headroom each pass element dissipates about 0.30 W before preload and bias. A shared bare metal heat sink across these tabs would connect ground to the raw negative rail.

<a id="p21"></a>

### Output filters, protection and indicators

Small components at the edge of the drawing perform three distinct jobs. They filter current, respond to faults and show whether a rail has enough voltage to light an LED.

#### The negative outputs

FB3 feeds −15V_FLT with C36 (22 µF) and C37 (100 nF) to ground. F3 then feeds J2.1. FB4 feeds −5V_FLT with C50 (22 µF) and C51 (100 nF). F4 continues to J2.3. All four beads FB1 through FB4 are specified at 220 Ω at 100 MHz, 3 A. Their small DC resistance and changing impedance under load matter separately.

F3 and F4 are 1.5 A hold, 3 A trip PTCs. They add some drop and respond to sustained heating. They cannot enforce a 0.50 A operating limit. A fault inside the raw stage or on U6's branch need not pass through F3.

#### Which direction can a protection diode conduct?

D5, D6 and D8 have their cathodes at GND and their anodes at −15V_PRE, −12V_OUT and −5V_PRE respectively. They conduct if those nodes are forced positive enough. D9, D10, D11 and D12 instead have grounded anodes. Their cathodes are at +12, +15, +5 and +3.3 V outputs. They conduct if a positive output is driven below ground. All seven are SS34s. These paths limit wrong-sign excursions, subject to current and energy limits.

| Green LED | Series resistor | Path of conventional current |
| --- | --- | --- |
| LED1, LED2 | R26, R27 each 10 kΩ | GND through resistor and LED to −15 and −12 respectively |
| LED3 | R28 2 kΩ | GND toward −5 |
| LED4 | R29 1 kΩ | +3.3 through resistor and LED to GND |
| LED5 | R30 2 kΩ | +5 toward GND |
| LED6, LED7 | R31, R32 each 10 kΩ | +12 and +15 respectively toward GND |

> At +5 V a green LED dropping an illustrative 2 V leaves 3 V across R30, about 1.5 mA. A dim or bright LED is a clue. Only a measurement establishes polarity, accuracy and ripple. LED8 reports U8 alone.

<a id="p22"></a>

### Printed circuit board layout

A printed circuit board (PCB) replaces wires with patterned copper. Wide regions carry current and spread heat. Plated holes called vias join layers. Even a short trace has resistance and inductance.

![Top view. Find the four square 10 µH inductors from top to bottom. L1, L2, L3 and L4 mark the +5, +15, −15 and −5 converters respectively.](../../rev5/renders/board-top.png)

*Top view. Find the four square 10 µH inductors from top to bottom. L1, L2, L3 and L4 mark the +5, +15, −15 and −5 converters respectively.*

#### Look through the layers

The 105 × 77 mm board has four layers and four 8.5 mm corner notches. The top carries the 163 fitted parts and short power paths. The first inner layer contains GND and GND_IN regions. The second distributes +12V_BUS and has input-return copper. The bottom includes return areas, +3.3 V and negative copper that also removes heat.

The supplier needs a flat solder surface over 16 thermal vias, four below U3 and six each below U4 and U7. Epoxy fill and copper caps help keep solder from draining away. Each via must join the right net. Only U3's pad is common ground.

#### Holes and deliberately empty sites

H1 through H4 are 3.5 mm non-plated mounting holes for insulating supports. SH1 through SH8 are grounded shield lands. They carry no fitted shield. TP1 through TP6 are bare probe pads. The eight empty resistor and capacitor sites allow later damping experiments. No part is missing simply because those pads are bare.

## Chapter 3 • Failure modes and simulation

<a id="p23"></a>

### Voltage ripple and transients

A digital multimeter (DMM) can report a reassuring average while the rail repeatedly leaves the range a sensor can tolerate. The time scale tells us which part of the design to examine.

![Illustrative waveforms with exaggerated vertical scales. Ripple repeats, a step produces a temporary error, and sustained ringing warrants investigation.](figures/noise.png)

*Illustrative waveforms with exaggerated vertical scales. Ripple repeats, a step produces a temporary error, and sustained ringing warrants investigation.*

#### Three ways a voltage can be wrong

**Ripple** is a repeating fluctuation around the DC level. A buck inductor delivers a changing current. Its output capacitors charge and discharge. Real capacitors have equivalent series resistance (ESR), so a change in current also makes an immediate voltage step. Low-ESR polymer parts such as C19, C33 and C47 help. In the cable circuit some ESR in C64 instead helps damp a resonance.

**Spikes** are narrow, fast disturbances. Stray inductance opposes sudden current changes, with voltage proportional to the rate of change. A 10 nH connection changing by 1 A in 10 ns can develop 1 V. Short current loops, local ceramics, return planes and beads help. A long scope ground wire can itself pick up a similar spike.

**Load transients** start when a load changes faster than the control loop can follow. C62 and C63 help near the sockets. A local bypass capacitor beside the load still matters because a long jumper lies between the two. A sustained lower DC level suggests a different problem, such as contact drop or current limiting.

#### Why the layout cannot solve everything

A switched node's electric field can couple into a nearby feedback track. A wide current loop can couple magnetic noise into another loop. Even two otherwise sound converters can produce a slow beat when their switching frequencies mix. Inspect the U1 switching path, inverter diode loops and U9 sense routing when correlating observed noise with this layout.

<a id="p24"></a>

### Feedback stability and ringing

Imagine turning a shower tap again before the warmer water has reached you. A regulator that corrects too strongly and too late can overshoot, reverse its correction and repeat the error.

#### Two different sources of ringing

A coil and a capacitor can exchange stored energy after a sharp edge, often at very high frequency. A feedback loop can also alternate between overcorrection and undercorrection. A damped edge first suggests a local resonance. A repeating or growing envelope after a load step calls for a stability investigation. The appearance alone cannot identify the cause.

R6 with C16 and C17, R10 with C31 and C32, and R14 with C45 and C46 shape the three external compensation networks. U1 has internal compensation plus C6. In a boost stage, longer switch-on initially delays diode delivery even though more energy will arrive later. That temporary move in the wrong direction restricts how aggressively the loop can react.

#### Why these pads have no parts

| Empty series pair | From | To |
| --- | --- | --- |
| R22 and C57 | U1_SW | Board GND |
| R23 and C58 | U3_SW | Board GND |
| R24 and C59 | U4_SW | −15V_PRE |
| R25 and C60 | U7_SW | −5V_PRE |

A series resistor and capacitor across a switching path is an RC snubber. A fast edge passes current through the capacitor and the resistor dissipates some of the oscillation energy. An oversized snubber wastes power every cycle. These pairs remain unpopulated until actual ringing, pulse energy and temperature justify specific values.

#### How an engineer would decide

A step test screens for problems. A loop measurement goes further by injecting a small disturbance and measuring gain and delay versus frequency. Phase margin describes how far the loop is from reinforcing itself where its gain reaches one. Gain margin asks the corresponding question where delay becomes critical. Rev 5 proposes 45° and 10 dB respectively as design targets. Neither is established by a DC load test.

<a id="p25"></a>

### Power losses and heat dissipation

A supply can make the right voltage while quietly overheating. Find the loss in watts first. Temperature also depends on the path that carries heat away.

| Loss | Physical cause | Rev 5 response and remaining test |
| --- | --- | --- |
| Linear regulation | The pass device carries current while losing voltage. | U2 starts near 5 V. U5 and U6 start near 15 V magnitude. Check tabs, headroom and local temperatures. |
| Conduction | Resistors, copper and on-state transistors dissipate I²R. Diodes dissipate about Vf × I. | Q1 switches a heavy path. U1 uses synchronous rectification. Check hot D1, D3, D4, D7 and connectors. |
| Switch transitions | For a short time a transistor carries current with substantial voltage across it. | Switchers save the large continuous linear loss. Check the remaining switching loss, loop area and ringing. |
| Magnetics | Winding resistance and repeated changes of magnetic field heat the core and copper. | L1 through L4 have listed 8 A RMS and 10 A saturation figures. Verify peaks and heating at temperature. |
| Idle power | LEDs, preloads and controllers draw energy without an external load. | R45 and R46 maintain loading. Record idle watts separately from loaded efficiency. |

#### Where the heat goes

The silicon junction heats the package. Heat flows through tabs, solder and copper to the surrounding air. A heat sink is a larger conducting surface, often finned, that improves that path. Here the PCB copper does much of the work. There are no separate finned heat sinks in the fitted BOM.

Thermal resistance in °C/W relates a steady temperature rise to watts for a particular setup. At an illustrative 60 °C/W, 0.44 W means a 26 °C rise. This is not a measured U2 value. A package-top reading needs the correct junction-to-top characterization parameter and the device's own loss to estimate junction temperature.

> Loading every output to its individual ceiling would overuse the board. Conversely, the Analog profile leaves the digital branches idle. Unused capacity on one branch does not increase the permitted current in another.

<a id="p26"></a>

### Troubleshooting the supply

A good design anticipates ways it could fail. A useful test separates two explanations that produce the same symptom.

| Symptom | How it can happen | What Rev 5 does and what to check |
| --- | --- | --- |
| All rails pulse together | Several converters try to recharge their capacitors. The source limits current and the bus collapses. | U9 adds hysteresis, U1 and U7 have enable dividers, and U8 and U11 ramp their loads. Compare TP1 with TP3 and watch input current. |
| A logic board resets when another load starts | A shared return changes the logic ground potential. A long supply lead adds drop. | Six ground contacts allow separate returns. Compare the J2 voltage with the voltage directly across the IC supply pins. |
| Only +12 or −12 sags | A dip in the parent voltage consumes the pass regulator's headroom. | Dedicated ±15 V stages and precision divider parts provide room. Check the least magnitude at TP6 and C38. |
| Voltage stays low under load | A hot PTC, connector or bead develops voltage drop. A feedback loop senses upstream. | Measure both sides of the loss. Compare the tester's live and switched posts. Check P3 even if TST3 looks correct. |
| LEDs glow with SW1 off | An external source can energize a socket or feed backward through another circuit. | U11 blocks the ordinary reverse +5 path. Disconnect USB and check the separate reverse-feed screen. +3.3 has no equivalent switch. |
| Buzz, heat or current spikes | An inductor near saturation loses inductance. Current rises faster, increasing losses. | The large inductors allow peak margin on paper. Check hot current and waveform shape. A DC ammeter hides peaks. |
| Wrong supply or bridged pins | Common plugs fit other voltages. Unkeyed sockets allow mistakes. | D1, D2, U10, Q1 and the rail clamps have limited jobs. Verify polarity and alignment before power. No intentional fault test with this tester. |

#### Why fitting a larger capacitor can backfire

Charging current is capacitance times the voltage rise per second. U8's nominal ramp is about 1.018 V/ms. Adding 470 µF calls for about 0.48 A extra during startup. The project's faster-ramp example with existing capacitors and a 0.6 A modeled load reaches 1.37 A, above U8's typical limit. More stored charge can improve a brief dip yet prevent startup.

<a id="p27"></a>

### Rev 3 • the original LTspice trace

The original question was whether the other outputs could disturb a microcontroller. A time-domain simulation lets us see the switching node and a remote load at exactly the same instant.

![Archived Rev 3 LTspice data, 4.180 to 4.200 ms of 01-steady.raw. All three curves share time. The lower two have different, greatly magnified voltage scales.](figures/trace.png)

*Archived Rev 3 LTspice data, 4.180 to 4.200 ms of 01-steady.raw. All three curves share time. The lower two have different, greatly magnified voltage scales.*

#### What the model contains

The Rev 3 .cir files are text circuits, called decks. They describe a 12 V source, a 680 µF reservoir, a cable, input filtering and four switching controllers. Timers and controlled switches approximate their behavior. The buck's unpublished compensation was fitted. The old U2 model approximates frequency-dependent rejection of input noise.

The transient command calculates 4.2 ms with a maximum step of 25 ns and specified starting conditions. It skips the ordinary initial operating-point solution. It answers a running-circuit question. It cannot establish cold startup.

#### Read the graph from top to bottom

The switch moves by nearly 12 V. L1 and the output capacitors reduce the raw fluctuation to about 6.36 mV peak to peak in this window. At the modeled load, V(o5) minus V(gm) varies by about 0.093 mV. The reference matters. V(gm) itself sits 22.5 mV above board ground. A different time window gives a different peak-to-peak value.

> These are extracted simulated signals. Rev 5 has a different U2 and U11 replaces the earlier +5 V PTC path. The plot is evidence about the mechanism, not a Rev 5 ripple specification.

<a id="p28"></a>

### Shared return impedance

Two LTspice cases ask nearly the same question. In case 05 the other loads return to board ground. In case 13 they return through the microcontroller's jumper. Compare the largest excursions from the average.

| Rev 3 case and stimulus | +5 V low / high | +3.3 V low / high |
| --- | --- | --- |
| 05 • other loads, 1 kHz | −0.64 / +0.74 mV | ≈0 / +0.01 mV |
| 09 • light logic load | −4.22 / +1.63 mV | −0.04 / +0.04 mV |
| 12 • poor cable and weak caps | −1.48 / +1.68 mV | −0.04 / +0.05 mV |
| 13 • shared jumper | −39.97 / +58.03 mV | −40.00 / +58.00 mV |
| 14 • +5 own load step | −75.57 / +37.33 mV | −0.18 / +0.15 mV |
| 15 • +3.3 own load step | −39.88 / +41.06 mV | −31.48 / +29.08 mV |

#### Why both logic rails jumped together

The shared return model has 45 mΩ and 0.1 µH. Even steady logic current of 0.3 + 0.2 A explains the 22.5 mV drop. The other demands change in 1 µs. The inductive term now matters too. A change in the common reference appears in both readings. Improving just the +5 V regulator would leave this mechanism intact.

The 1 kHz decks pulse the equivalent positive 15 V group from 0.05 to 0.75 A, the negative group to 0.70 A and −5 V to 0.50 A. The CSV reports low and high deviations separately from pre-step ripple. These are simulation stimuli, outside any authority to load the prototype beyond its limits.

#### What later simulation exposed

Rev 4 carries the original 16 cases forward. Decks 17 through 21 study the cut-off circuit separately. The Rev 4 account reports a modeled 34 V peak across its switch during a wrong-adapter scenario. That explains the concern about transient rating. Rev 5 uses a 60 V Q1 and adds D14 and C64. The older simplified transistor model cannot verify the new devices.

> Case 16 applies a simulated fault to an internal node without a thermal model of the socket PTC. It says nothing reliable about when F3 will clear a real fault. Never reproduce it on the tester.

<a id="p29"></a>

### Rev 5 • three numerical studies

The Rev 4 review reports that its full LTspice startup model did not converge. A solver that fails to find a solution gives no verdict on the circuit. The later work therefore separates three questions into numerical models.

#### 1   Can the cable launch an overvoltage?

The input-surge calculation starts with Q1 off. It uses a 1 µs source rise, 1.5 µH lead, 0.165 Ω total series resistance, a piecewise capacitance curve for C52 and simplified diodes. It advances in 1 ns steps for 500 µs.

| 12 V model case | Peak at TP1 | Peak line current |
| --- | --- | --- |
| Without C64 | 25.23 V | 20.97 A |
| C64 at 100 µF and 0.60 Ω ESR | 11.62 V | 23.37 A |
| Largest sampled values with C64 | 14.22 V | 36.46 A |

The last two maxima come from different cases. C64 damps voltage overshoot while increasing some charging peaks. The source in this calculation has no current limit. Its peaks cannot predict a particular adapter or connector.

#### 2   Can the output switches charge the loads?

The 108-case inrush calculation uses capacitor current and approximate slew rates. The U8 estimate counts 32.53 µF across C22 through C26 as a lumped load. It gives about 33 mA before extra capacitance or external current. U11 gives about 9.4 mA for C62 plus C68. U5's actual startup sequence can change the first estimate.

#### 3   Can the converters recover together?

Earlier modeling exposed a possible stalled restart after a 3 to 20 ms dip with a 22 W stress load. The Rev 5 Python switching model uses a 3 A source with 680 µF, 20 ns time steps, eight load mixes, three start ramps and six dip durations. All 72 saved cases put the four modeled voltages within 5% of target for the final 5 ms of samples. The largest calculated inductor current was 6.871 A.

> That result supports the restart strategy within the model. It omits detailed protection behavior and the individual linear stages. The negative values are internal. It cannot establish seven socket voltages, thermal safety, noise, or recovery from every disturbance.

<a id="p30"></a>

### Rev 5 and Rev B together in LTspice

What happens to the other six outputs when one tester switch closes? To find out, let the supply and tester solve the same circuit at each instant. A fixed voltage source on every post would hide the very dips we want to see.

#### What goes into the model

The two KiCad netlists define the connections. The input path feeds four switching stages, two electronic fuses and three linear regulators. The tester has all 13 plug contacts, 11 switches, 19 resistors and 21 posts. A switch adds its actual resistor combination. If the voltage sags, the resistor draws less current, just as it would on the bench.

The installed LTspice library lacked models for the fitted controllers. In the 50 ms runs, each controller uses a behavioral model that imitates its main functions. A clock starts a pulse, a current comparator ends it and the feedback network changes the next pulse. This keeps the inductors, capacitors and feedback paths active. It cannot reproduce every decision made inside a real IC. [Appendix C](#p65) compares these models with TI models at seven IC positions.

#### Three separate starts at 27 °C

Each 50 ms run starts with SW1 on, the supply discharged and the attached tester switches open. A 12 V adapter model feeds a cable with 0.10 Ω and 1.5 µH. The jack voltage can therefore fall below 12 V. Each plug contact adds 20 mΩ and a closed switch adds 30 mΩ. These are estimates.

| Profile | Close in this order | Commands | Ideal loads |
| --- | --- | --- | --- |
| Base | S6, S4, S7, S3, S9, S1, S10 | 35–41 ms | 13.69 W |
| Analog | S3, S9, S1, S10, S2, S11 | 35–40 ms | 15.01 W |
| Digital | Base, then S5 and S8 | 35–43 ms | 15.63 W |

The last column is a wiring check. Separate LTspice runs with ideal rail voltages reproduce the sum of V²/R for the selected branches. The following pages use the complete paired circuit.

> One millisecond between commands keeps the simulation short. The physical procedure uses much longer waits and different source limits. The solver also relaxed its tolerances at some switching edges. Read the checks at the end of this study before interpreting small differences.

<a id="p31"></a>

### Startup timing for all seven outputs

An op amp connected to ±15 V can see a negative supply long before it sees a positive one. Watch where each trace reaches its flat section.

![All three profiles share this unloaded interval. Curves show Rev B live posts relative to TST3, averaged in 20 µs slices. The upper and lower panels share time.](figures/start5.png)

*All three profiles share this unloaded interval. Curves show Rev B live posts relative to TST3, averaged in 20 µs slices. The upper and lower panels share time.*

The −15 V post enters its ±5% band and stays there from about 5.32 ms until loading. The +15 V post takes 34.05 ms. U3 must build its internal voltage, then U8 meters charge into the output. U5 takes its input from that rising voltage. It reaches the +12 V band at 33.21 ms. The +3.3 V rail can lead the external +5 V rail because U2 taps the buck before U11.

#### Look closely at the first few milliseconds

TST7 and TST9 briefly go positive, reaching +0.39 and +0.31 V. Capacitors between the rising bus and the negative rails can pull both upward before the inverters take over. The clamp diodes limit the excursion in this model. Check this interval when evaluating sensitive loads.

> The model starts unloaded. The separate bench test with Base already selected asks whether the board can start while supplying current. These curves cannot answer that question.

<a id="p32"></a>

### Inrush current at the input

A charged capacitor can deliver current much faster than its charger. Look at the same cable twice, first in microseconds and then in milliseconds.

![Base run. The top trace averages each 50 ns interval. The lower panel starts 2.5 ms later and averages 5 µs at a time. Its two winding currents circulate in different loops and do not add up to the cable current.](figures/inrush5.png)

*Base run. The top trace averages each 50 ns interval. The lower panel starts 2.5 ms later and averages 5 µs at a time. Its two winding currents circulate in different loops and do not add up to the cable current.*

#### At the plug

The adapter model has a 680 µF reservoir already charged to 12 V. The 3 A limit applies to its charging path. When the cable meets C52 and C64, the reservoir supplies a brief 22.98 A peak at 6.23 µs. The cable inductance slows the rise. Resistance in the cable and capacitors damps the pulse. TP1 peaks at 11.62 V over the unloaded start.

#### As the converters start

After Q1 begins to conduct, L3 reaches 6.47 A and L4 reaches 7.43 A at their individual peaks. These are individual solver samples. A slower display smooths them out. The L4 peak approaches the controller model’s 7.5 A setting. Its timing and size depend strongly on the startup assumptions.

> These peaks flag where the supplier should measure inrush and check switch, diode and magnetic stresses. Adapter capacitance, current limiting and cable construction can change them substantially. No continuous current rating follows from a brief pulse.

<a id="p33"></a>

### The power drawn by each profile

Follow the vertical marks. S1 and S10 each add about 4.5 W because each connects two 100 Ω resistors in parallel across a 15 V magnitude.

![The paired circuit, in 10 µs averages. At a step the capacitors briefly supply energy while the input catches up. Read efficiency on a level section, after the stored energy has stopped changing appreciably.](figures/power5.png)

*The paired circuit, in 10 µs averages. At a step the capacitors briefly supply energy while the input catches up. Read efficiency on a level section, after the stored energy has stopped changing appreciably.*

| Profile | J1 V | J1 A | J1 W | J2 W | Bank W | J2 / J1 |
| --- | --- | --- | --- | --- | --- | --- |
| Base | 11.814 | 1.375 | 16.25 | 13.71 | 13.70 | 84.4% |
| Analog | 11.800 | 1.480 | 17.47 | 15.03 | 15.01 | 86.0% |
| Digital | 11.789 | 1.563 | 18.43 | 15.62 | 15.60 | 84.7% |

The table averages instantaneous power from 49 to 50 ms. J1 is the input jack, J2 the supply socket and Bank the tester resistors alone. A negative rail has negative current under our sign convention, so its voltage times current adds positive watts.

Digital draws the most. Roughly 2.81 W stays on the supply side and 0.023 W heats fixture contacts and switches. These are modeled losses. Real switching and magnetic losses may make efficiency lower.

<a id="p34"></a>

### All seven outputs under load

Each entry gives the mean voltage at the live post relative to TST3, then the magnitude of the tester current in milliamps. A zero means the branch is open to the precision shown.

| Rail and post | Base • V / mA | Analog • V / mA | Digital • V / mA |
| --- | --- | --- | --- |
| +15 • TST1 | +15.063 / 301 | +15.043 / 437 | +15.063 / 301 |
| +12 • TST2 | +11.990 / 80 | +11.990 / 80 | +11.990 / 80 |
| +5 • TST4 | +5.045 / 229 | +5.066 / 0 | +5.028 / 423 |
| +3.3 • TST5 | +3.289 / 149 | +3.300 / 0 | +3.289 / 149 |
| −5 • TST7 | −4.952 / 225 | −4.984 / 0 | −4.926 / 415 |
| −12 • TST8 | −11.990 / 80 | −11.990 / 80 | −11.990 / 80 |
| −15 • TST9 | −14.997 / 300 | −14.978 / 436 | −14.997 / 300 |

All 21 means from 49 to 50 ms fall inside the provisional DC windows. The largest relative error is Digital at TST7. The missing 0.074 V is about 1.49% of 5 V. Part of the drop occurs outside the board. Its 0.415 A through a 0.020 Ω pin accounts for 8.3 mV between J2 and TST7.

#### Why the winding carries more than the load

![Analog run, 20 ns averages. L2 and L3 rise and fall at different rates. A winding carries pulsed energy for its own 15 V load and the associated 12 V regulator.](figures/current5.png)

*Analog run, 20 ns averages. L2 and L3 rise and fall at different rates. A winding carries pulsed energy for its own 15 V load and the associated 12 V regulator.*

L3 peaks near 1.94 A in this final millisecond while TST9 supplies about 436 mA. Current builds during one part of each cycle, then feeds the output during another. The capacitors keep supplying the load between pulses.

<a id="p35"></a>

### Response to a sudden change in load

A sudden demand takes charge from a capacitor before the controller can respond. The immediate jump includes resistance. The curved part shows the regulator catching up.

![Each trace subtracts that post’s average over the preceding 200 µs. Zero time is the command. Contacts close about 1 µs later. The plots use 10 µs averages and different vertical scales.](figures/step5.png)

*Each trace subtracts that post’s average over the preceding 200 µs. Zero time is the command. Contacts close about 1 µs later. The plots use 10 µs averages and different vertical scales.*

| Example | Before | Extreme | Change |
| --- | --- | --- | --- |
| Base • S10 at 41 ms | −15.033 V | −14.898 V | +135 mV |
| Analog • S2 at 39 ms | +15.062 V | +15.026 V | −36 mV |
| Digital • S8 at 43 ms | −4.952 V | −4.903 V | +49 mV |

A move toward zero is a sag on either polarity. The largest change among all 22 closures was about +135 mV on −15 V, roughly 0.90% of its label. In Base it peaked 218 µs after S10 closed. The table uses the original solver samples for the first 0.99 ms, so the graph may look smoother.

<a id="p36"></a>

### Interaction between supply rails

Closing S9 puts 150 Ω across −12 V. U6 must get that extra 80 mA from somewhere. Watch the live post of its parent supply even though S10 and S11 are still open.

![Base at 39 ms. Both curves show the change from their own preceding 200 µs average. A positive change on a negative output means it moves toward ground. Samples average 10 µs.](figures/cross5.png)

*Base at 39 ms. Both curves show the change from their own preceding 200 µs average. A positive change on a negative output means it moves toward ground. Samples average 10 µs.*

#### Which output moved more?

TST8 shifts by +9.6 mV while TST9 moves as much as +55.8 mV. U6 adjusts its pass transistor and keeps most of the disturbance off −12 V. Even so, a circuit using −15 V directly sees that larger excursion.

| Profile and switch | Loaded post | Other post | Other shift |
| --- | --- | --- | --- |
| Base • S3 | +12 V | +15 V | −24.3 mV |
| Base • S9 | −12 V | −15 V | +55.8 mV |
| Analog • S9 | −12 V | −15 V | +56.1 mV |
| Digital • S4 | +5 V | −5 V | −1.1 mV |

Each row selects the largest excursion by magnitude on the named neighbor during the next 0.99 ms. The sequence matters. A rail may still be recovering from an earlier step. The table shows what happened together, without attributing every change to the last switch.

> Across 34.5–49 ms all seven posts stayed within ±5% in all three runs. The smallest input magnitudes for U5 and U6 were 14.71 V at TP6 and 14.94 V at the raw negative rail. Both exceed the project’s 14.5 V headroom check. TP6 was still rising at the start of this window.

<a id="p37"></a>

### Ripple under the three loads

Zoom in until a complete switching cycle fits between two nearby peaks. Subtract the average so that a fraction of a millivolt becomes visible on a 15 V supply.

![TST9 relative to TST3 from 49.940 to 49.980 ms, centered separately for each run. The 20 ns averages reveal about 19 cycles in 40 µs, consistent with U4’s modeled 484 kHz clock.](figures/ripple5.png)

*TST9 relative to TST3 from 49.940 to 49.980 ms, centered separately for each run. The 20 ns averages reveal about 19 cycles in 40 µs, consistent with U4’s modeled 484 kHz clock.*

| Peak to peak | +15 V | +5 V | −5 V | −15 V |
| --- | --- | --- | --- | --- |
| Base • mV | 0.061 | 0.099 | 0.114 | 0.174 |
| Analog • mV | 0.072 | 0.372 | 0.282 | 0.196 |
| Digital • mV | 0.062 | 0.107 | 0.145 | 0.177 |

The table uses maximum minus minimum across the full final millisecond at the live posts. Extra digits help compare runs. The plot shows only a short excerpt. Analog leaves both 5 V loads open, yet both traces have ripple.

> The linear models show essentially zero ripple at +3.3 V and ±12 V because they omit real frequency response and internal noise. The other four estimates also omit PCB coupling and probe pickup. Actual acceptance uses the specified pads, ground spring and 20 MHz instrument setting.

<a id="p38"></a>

### Limitations of the LTspice model

A useful test is to change one assumption and see which answers move. In Digital, cut the larger ceramic capacitors to half their marked values to explore possible loss of capacitance under DC voltage.

![TST4 in Digital, with each 40 µs mean removed. The two traces share a scale. Larger ceramics and C11 change together. The orange curve is a sensitivity experiment, not a measured bias curve.](figures/bias5.png)

*TST4 in Digital, with each 40 µs mean removed. The two traces share a scale. Larger ceramics and C11 change together. The orange curve is a sensitivity experiment, not a measured bias curve.*

The +5 V mean changes by only 0.033 mV, yet its full-window ripple rises from 0.107 to 3.14 mV. Capacitors and inductors filter each pulse together. Changing capacitance shifts the frequencies they suppress. A meter can miss the difference.

#### Check the solver as well as the parts

LTspice 26.2.1 used Gear integration, which advances the circuit in small time steps. It relaxed tolerance 5,505 times in Base, 4,885 in Analog and 5,419 in Digital. All runs reached 50 ms. Relaxation means the solver accepted a looser numerical test. Treat sharp peaks with particular caution.

Halving the Digital step ceiling from 25 to 12.5 ns moved input power by less than 0.001 W. A second check started with charged capacitors, softened the switching edges and used trapezoidal integration. The three warm runs had 29, 23 and 26 relaxations. Each reproduced its J2 power within 0.01 W, while J1 power rose by 0.09–0.12 W. This checks loaded behavior only.

#### Repeat the experiment

Open [the simulation directory](https://github.com/dbiersach/12v-8-rail-breadboard-power-supply/tree/main/rev5/simulation/ltspice) and keep the include files beside base.cir, analog.cir and digital.cir. Run a deck and plot V(tst9,tst3) alongside V(tst20,tst10) to see S10 connect. Read the SPICE error log for averages. Compare profiles.csv, rails.csv and events.csv with the waveform samples. The decks and tables give predictions for supplier verification. See [the Digital load comparison](#p68) for the effect of the controller model on the −5 V rail.

<a id="p39"></a>

### Options for improving the design

The best upgrade depends on the measurement that fails. Each proposal below needs a new design review and tests.

#### Connector design and fault protection

A keyed connector with a dedicated return beside each power contact, plus a clearly labeled breadboard breakout, would make a one-position shift less likely. A per-rail current limiter, reverse blocking and a coordinated shutdown circuit could prevent an unpowered IC from being driven through its signal pins. Negative rails need circuitry appropriate to their polarity. Each additional series element loses some voltage.

#### For sensitive analog work

A higher intermediate voltage followed by dedicated low-noise post-regulators could reduce ripple on ±15 V. The LT3045 and LT3094 illustrate complementary positive and negative approaches. Each is a 500 mA class part. Neither is a drop-in upgrade for the present raw voltages or for the combined parent loads.

An extra 2 V drop at 0.4 A costs 0.8 W per rail. Two rails add 1.6 W in a small enclosure. Output voltages available from four designs measures noise at the amplifier input and the hottest junction at the same output power. A synchronized switching design, closer return planes and smaller switching loops may solve the observed problem with less heat.

#### For efficiency and long runs

An ideal-diode controller with a suitable MOSFET could reduce D1's loss. At 2 A an illustrative 25 mΩ path loses 0.10 W versus 0.80 W for a 0.4 V diode. The replacement still has to survive cable surges, reversed plugs and startup. Larger copper areas, an engineered insulated thermal path and a ventilated enclosure could improve heat transfer.

#### Test equipment and calibration

A programmable multichannel load with isolated control, calibrated current shunts, remote voltage sensing and a timed source can repeat load steps and interruptions. A thermal chamber and conducted-emissions measurements reveal problems a room-temperature resistor bank cannot. Calibration, wiring and test time add cost along with the hardware.

> For a teaching bench, start with connector protection and reproducible measurement. Spend on ultra-low-noise parts when measurements show that the supply, rather than the wiring or sensor, limits the experiment.

## Chapter 4 • The passive tester

<a id="p40"></a>

### The Rev B resistive load tester

A voltmeter draws so little current that it can show the expected voltage even when a connector is loose. When a resistor draws current through that same connection, the voltage drop across it may be large enough to measure.

![The two plugs on the left connect the tester to the supply. The white blocks on the right are power resistors. This view leaves out the protective guard and switch masks so the components are visible.](../../rev5_tester_revB/renders/tester-B-probe-points.png)

*The two plugs on the left connect the tester to the supply. The white blocks on the right are power resistors. This view leaves out the protective guard and switch masks so the components are visible.*

#### Switches and test points

Each of the eleven switches connects a resistor or a group of resistors to one of the supply outputs. The 21 test posts provide access to the incoming voltages, the switched loads and the returns. Load current flows through a copper area on the back of the board to P3, the upper plug on the left. The board measures 148 × 172 mm and has two copper layers. The tester needs no separate supply, processor or firmware.

> The tester has 53 parts and no automatic interlock. The supplier must install the supports, ventilated guard and verified switch mask. Both boards need independent support with the supply outside its case.

<a id="p41"></a>

### Load current and voltage sensing

The tester has three black posts because it uses separate connections for voltage measurements and load current. The posts must be isolated from one another until the tester plugs into the supply.

![Example with S4 on. Load current passes through P3. A voltmeter connected between TST4 and TST3 draws only a tiny sensing current.](figures/returns.png)

*Example with S4 on. Load current passes through P3. A voltmeter connected between TST4 and TST3 draws only a tiny sensing current.*

#### Ground connections on P2 and P3

**P2.7 to TST3** is sense B. **P2.4 to TST6** is sense A. These are independent paths to the two supply ground contacts in J2. A handheld meter normally uses TST3 for its black COM lead. These wires sense voltage. They do not control the supply's feedback.

**P3.1 through P3.4 and TST10** join the resistor return bus. This carries the load current through J3. A measurement from TST10 to TST3 reveals return-path drop. The sign can reverse when the negative rails carry more current. Cancellation can hide a weak connection.

#### What if P3 misses the socket?

Suppose S1 and S6 are closed but the load bus floats. There is still a path from +15 V through 50 Ω, then 22 Ω, into +3.3 V. With ideal stiff rails that is (15 − 3.3)/72 ≈ 0.163 A flowing into a rail intended to supply current. A regulator unable to absorb it could let that rail rise. This is a paper example only.

> All seven live posts could look correct at idle with P3 completely absent. Verify the return unpowered before every run. A continuity beep through one contact cannot prove that the other three are seated.

<a id="p42"></a>

### Switches, test points and loads

Each SS-12D10-G050 switch has its rail at pin 2. ON connects 2 to 3. Pin 3 joins the white switched post and resistor network. The unused throw at pin 1 leaves the rail disconnected from the load.

| Switch | Rail V | Live TST | Out TST | Tester resistors | Ω | mA |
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

#### Read one row all the way through

S5 takes +5 V from P2.6 at TST4. Closing it drives TST15. Current splits between R6 and the path through R7 then R18. Both end at TST10 and return through P3. Opening S5 leaves TST4 live. The resistors pull TST15 close to zero if the return is sound. A switched point shows contact state, not the current itself.

All live and switched posts are white Keystone 5012 loops. The three returns are black 5011 loops. Numbering on the live side follows the physical socket top to bottom. S1 through S11 run top to bottom, with each switched post numbered ten higher than its switch.

> In the table, + between resistors means series and // means parallel. Currents are magnitudes at label voltage and nominal resistance. Tester R1 and supply R1 are different parts. Supply TP4 is ground while tester TST4 is +5 V.

<a id="p43"></a>

### Series and parallel load resistors

The goal is a useful set of currents using available values while sharing the heat. A resistor's watt marking describes what it can dissipate under specified conditions. The circuit determines what it actually dissipates.

#### Parallel branches share voltage

R1 and R2 are 100 Ω, 10 W parts across the same 15 V when S1 closes. Each draws 150 mA and dissipates 2.25 W. Together they behave as 50 Ω at 4.50 W. R13 and R14 do the same for S10 on −15 V. An open resistor halves current without changing the voltage across the surviving resistor.

#### Series parts share current

S2 sends about 136 mA through R3 (100 Ω, 10 W) and R16 (10 Ω, 1 W). Their drops add to 15 V. The 100 Ω body releases about 1.86 W and the small chip about 0.186 W. R15 and R17 do the same for S11. The 10 Ω parts reduce the second step so both 15 V branches together draw about 436 mA per polarity.

#### One parallel pair with unequal arms

S5 puts R6 (47 Ω) in parallel with R7 (47 Ω) plus R18 (10 Ω). The equivalent resistance is 47 × 57/(47 + 57) ≈ 25.76 Ω. At 5 V the currents are 106.4 and 87.7 mA. R6 dissipates 0.532 W, R7 about 0.362 W and R18 about 0.077 W. S8 mirrors them with R10, R11 and R19. The 47 Ω bodies are 5 W each. Both 10 Ω chips are 1 W.

#### Single branches

R4 and R12 (150 Ω, 5 W) take 80 mA apiece on ±12 V, or 0.96 W each. R5 and R9 (22 Ω, 5 W) take 227 mA each on ±5 V, or 1.14 W each. R8 uses the same 22 Ω body at 3.3 V, giving 150 mA and 0.495 W.

> Adding Base by hand gives 2 × 4.50 + 2 × 0.96 + 2 × 25/22 + 0.495 = 13.69 W. All of that heat appears on a board smaller than a sheet of paper.

<a id="p44"></a>

### Tester supports, guard and switch masks

The ceramic blocks can be hot enough to burn. Their height, the supports underneath and the air above them are part of the tester's operation.

#### What the assembly supplier must provide

| Location | Purpose and completion requirements |
| --- | --- |
| P2 and P3 | Right-angle male 2.54 mm headers project left. P3 above P2. The supply's female sockets open right. Top sides face up and pin 1 is at the bottom of each row. |
| H1 through H4 | Four insulating feet support the tester independently at the supply's mating height. H2 and H4 share stacked guard hardware. The connectors must not support the assembly. |
| H10 through H13 | Two temperature-rated insulating bars, 7 × 170 × 4.5 mm, support the resistor bodies. Keep 4 to 5 mm under both ends of R1 through R15. The four 2512 chips sit flat. |
| H8, H2, H9, H4 | An 85 × 170 × 2 mm perforated insulating guard on four 25 mm standoffs reduces contact risk. Side openings still admit fingers and leads. |
| H5, H6, H7 | Three 7.5 mm supports locate one transparent switch mask at a time. H7 keys the orientation. Supply Base, Analog and Digital plates for the electrically confirmed ON direction. |
| All fittings | Include compatible M3 fasteners, insulating washers, locking nuts, spacers, feet and shims as required. Verify clearances, temperature ratings, airflow and access with actual clips. |

#### Why the plates matter

Eleven switches have 2,048 possible patterns. A mask restricts travel on the switches a particular test must leave open. There are left-ON and right-ON drawing variants. The supplier must verify every contact electrically and confirm that blocked switches cannot close. The plate provides no electronic protection.

> The PCB order files alone exclude these separate mechanical items. A ready-to-use build requires supplier sourcing, installation and verification of both assemblies, their supports and protective hardware. Enclosure fit, cutouts, adapter, cables and any closed-case qualification are separate requirements. No customer fabrication is assumed.

## Chapter 5 • Systematic verification

<a id="p45"></a>

### The test plan and stop rules

The test sequence is for a qualified supplier or instructor supervising an equipped low-voltage bench. It is also a reading exercise. Predict each result before looking at the next measurement.

#### Equipment and boundaries

Use an isolated 12 V bench source capable of 3 A with adjustable current limiting and voltage and current monitoring. For the reverse test use a second isolated source with a verified 10 mA limit. Provide insulated supports, the guarded tester with verified masks, a handheld DMM, secure insulated probes, a scope with a 20 MHz limit and short ground springs, and insulated temperature sensors. Floating measurements require appropriately rated differential equipment.

| Stage | Main question | Reason for the order |
| --- | --- | --- |
| Cold checks | Is every branch and contact correct? | Avoid energizing a wiring fault. |
| Supply alone | Does protection work at low energy? Do all outputs start? | A missing tester return cannot confuse this check. |
| Mated idle | Are polarity and references correct? | Use this baseline for every later comparison. |
| One load, then sets | Which branch causes change? | Separate contact drop and shared regulation from total overload. |
| Scope and heat | What does a DC meter miss? | Find short events and slow drift before connecting valuable circuits. |

#### Power off always means disconnected and discharged

All tester switches OFF, SW1 off, J1 unplugged and all other sources removed, including USB. With the meter in DC volts, verify TP1 to TP2, TP3 to TP4 and every rail to output ground are below 0.5 V in magnitude. Wait for discharge. Never short a capacitor. Before moving clips, masks, wires or plugs repeat this sequence. Let the load bank cool.

> Stop on reversed polarity, a missing return, unexpected current limiting, rapid heating, smoke, odor, sustained oscillation or a failed limit. Remove power safely and investigate before continuing. Do not bridge rails or apply an intentional short. Record unperformed checks as NOT RUN.

<a id="p46"></a>

### 1   Check the tester with power off

Leave the tester entirely disconnected. The resistance checks here can reveal a missing load that a powered voltage test would miss.

#### Confirm the meter and the switch directions

In resistance mode touch the leads together and record their resistance. Subtract it from low readings. Measure each live post to its matching switched post. ON gives nearly zero ohms and OFF reads open. Record the actual direction for every switch. Stop for any disagreement or a plate that lets a prohibited contact close.

With all switches off, TST10 to each of the four P3 pins should be close to lead resistance and under 1 Ω after correction. Any pair among TST3, TST6 and TST10 must be open. Each live rail to TST10 should also be open. Confirm P2 against the pin table, especially the two isolated sense contacts.

#### One resistance at a time

Keep black on TST10. Close just the listed switch, measure at the live post and open it again. The windows below follow the project procedure. Record actual ohms at room temperature. Allow for instrument uncertainty near either edge.

| ON | Live / out TST | Nominal Ω | Window Ω | Actual Ω |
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

> About 100 Ω on S1 or S10 suggests a lost parallel arm. About 47 or 57 Ω on S5 or S8 suggests which arm remains. For later current estimates, measuring switched post to TST10 directly excludes switch resistance. Return the meter to DC volts.

<a id="p47"></a>

### 2   Locate the supply test points

With the tester absent, establish ground paths and inspect the assembly before any powered checks. Match the actual board orientation to the map.

![Rev 5 meter map. The two small gold pads below the switch are TP2 on the left and TP1 on the right. Use the indicated pad, not an adjacent lead or metal tab.](../../rev5_tester_revB/renders/rev5-meter-points.png)

*Rev 5 meter map. The two small gold pads below the switch are TP2 on the left and TP1 on the right. Use the indicated pad, not an adjacent lead or metal tab.*

| Red / black | What it measures | Interpretation |
| --- | --- | --- |
| TP1 / TP2 | After D1 | Live while plugged in, even with SW1 off |
| TP3 / TP4 | Filtered bus | Power available to all four converters |
| TP5 / TP4 | +15V_PRE | Boost output before U8 |
| TP6 / TP4 | +15V_SW | After U8, feeding U5 and FB2 |
| C38.2 / TP4 | −15V_PRE | U6 input at the upper pad of C38 |

#### Cold checks

After confirming discharge, inspect polarity, solder joints and clearances. In ohms, TP4 to all four J3 positions, J2.4, J2.7 and TP2 should be near lead resistance, under 1 Ω. TP2 connects via L5. Check for sustained shorts across J1, TP1 to TP2, TP3 to TP4 and each output to GND. Use red on positive outputs and black on negative outputs to avoid forward-biasing clamps. Capacitors can make the reading drift. Investigate persistent low resistance before applying power.

<a id="p48"></a>

### 3   Reverse current and initial startup

Two deliberately separate tests answer different questions. First, can voltage on an unpowered +5 V socket reach the bus? Then, can the supply start normally without external loads?

#### Reverse isolation screen

Leave J1 and the tester disconnected. SW1 starts off. The only source in this special test is an isolated bench channel set to zero volts and limited to 10 mA. Connect its return to J3 and positive to J2.6. Never use a PC. The test technician should secure access to the small pads while disconnected.

Raise the source slowly to 5.00 V. After five seconds check R51 pad 1, C11 pad 1, TP3 and TP5 against TP4. Target below 0.10 V steady at each. If stable repeat at 5.25 V and repeat both levels with SW1 on. Record peaks separately. LED5 can glow and C62 and C68 can charge. Source current alone is not leakage through U11.

Stop for persistent limiting, another rail rising or converter activity. Return the source to zero, disconnect and verify discharge. If the isolated low-current source is unavailable this test remains unverified.

#### Initial power without the tester

| Action | Expected observation |
| --- | --- |
| Check the loose plug | Red on center, black on sleeve gives +12.00 V. Disable the source for connection. Set the initial limit to 0.30 A. |
| J1 powered, SW1 off | TP1 to TP2 should approach input less D1 drop, roughly 11.6 to 12 V. TP3 to TP4 stays low. Below 1 V is an estimate. |
| SW1 on | TP3 typically near 11.5 to 12 V. TP5 about +14.8 to +15.5 V. TP6 close to TP5 at idle. Seven green LEDs expected and red off after settling. |
| Inspect every output | Black at J3. Record every J2 position against the pin table. Watch current and temperatures for five minutes. Capture the first 500 ms if equipped. |

> Do not turn up the limit to cure a stalled start. First rule out shorts, wrong orientation and an unstable source. Current limiting itself can cause retries. A technician should establish the cause before advancing.

<a id="p49"></a>

### 4   Connections and checks without a load

The most important connection cannot be verified from the seven voltage readings. Start with the meter in ohms only after disconnecting power and confirming discharge.

#### Mate all thirteen contacts

With both component sides up and all loads off, support both boards level. P3 enters J3 above P2 entering J2. Check pin 1 at the bottom of both rows. Inspect every pin from the side. A shifted, tilted or partly seated pair is a stop condition.

Measure TST10 to supply TP4, TST10 to TST3 and TST10 to TST6. All three must stay near corrected lead resistance, below 1 Ω and steady with a gentle unpowered seating check. The 1 Ω screen detects gross faults. Even much lower resistance matters under load. Repeat before every powered run.

#### Take the baseline

Return the leads to COM and V, select DC volts, and secure black at TST3. Power at 12.00 V with the 0.30 A initial limit. A handheld insulated red probe can touch one accessible loop at a time. Move fixed clips only after shutdown. TST11 through TST21 should all read near zero. Record the live posts below.

| TST | J2 | V label | Acceptable V | Alone J2 | Mated V |
| --- | --- | --- | --- | --- | --- |
| 1 | 9 | +15 | +14.25 to +15.75 |  |  |
| 2 | 8 | +12 | +11.40 to +12.60 |  |  |
| 4 | 6 | +5 | +4.75 to +5.25 |  |  |
| 5 | 5 | +3.3 | +3.135 to +3.465 |  |  |
| 7 | 3 | −5 | −5.25 to −4.75 |  |  |
| 8 | 2 | −12 | −12.60 to −11.40 |  |  |
| 9 | 1 | −15 | −15.75 to −14.25 |  |  |

#### Before drawing power

Compare the two columns. A discrepancy present only after mating points toward alignment, unwanted loading or a sense contact. Check TST6 relative to TST3. A negative rail should display a minus sign. Keep the black lead on the same reference throughout signed measurements.

> Never put a meter in current mode across an output. It creates a low-resistance path. The resistor bank supplies known loads so that the meter can stay in voltage mode.

<a id="p50"></a>

### 5   One switch at a time

After a clean idle check the procedure allows a 1.0 A source limit for single branches. Use the appropriate verified mask, changing it only while disconnected. No other switch may be on.

#### For each row

Close the switch and wait 30 seconds while monitoring input current. With COM at TST3 read the switched post, the live rail and the neighbor. Check signed bands and compare the live rail with its own idle value. Open the switch and confirm the switched post returns near zero. Record the actual voltages.

| ON | Out / live TST | Neighbor TST | Max shift | Out V | Live V | Other V |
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

#### Interpret the differences

The shift screen is 2% of label voltage. Check the ±5% absolute window independently, including the neighbor. A live-to-switched difference above about 50 mV is a reason to inspect the contact. That figure is an estimate. For S7 a reading near −5 V on TST17 is correct.

**Worked S4 example.** Suppose TST4 is +5.01 V, TST14 is +4.99 V and TST10 is +0.01 V, all against TST3. R5 sees 4.98 V. At 22.0 Ω this gives 226 mA and 1.13 W. The switch lost 20 mV. Its approximate contact resistance is 0.020/0.226 ≈ 0.088 Ω. These numbers illustrate the calculation only.

<a id="p51"></a>

### 6   Permitted load combinations

Only subsets of a single listed set are permitted. Begin with all switches off. Fit that set's verified plate while disconnected. Return all switches to OFF between sets.

| Profile | Add switches in order | Label W | Cold W | Drift W |
| --- | --- | --- | --- | --- |
| Base | 6, 4, 7, 3, 9, 1, 10 | 13.69 | 15.89 | 16.25 |
| Analog | 3, 9, 1, 10, 2, 11 | 15.01 | 17.40 | 17.80 |
| Digital | 6, 4, 7, 3, 9, 1, 10, 5, 8 | 15.63 | 18.13 | 18.55 |

#### How these values were obtained

The nominal calculation sums V²/R over closed branches. The cold screen increases voltage magnitudes by 5% and decreases the ceramic resistor values by 5% and chip values by 1%. The drift screen further multiplies resistance by 0.9775 to explore sensitivity. Actual hot values can differ. The project compares series-parallel arithmetic with a network solution at all 2,048 states for each assumption.

All eleven ON would look marginally acceptable at 19.72 W nominal but could reach 22.86 W in the cold calculation. **Never select all eleven.** The three masks together allow 560 distinct subsets including the empty set. The analysis assumes ideal contacts and a good return.

#### Run each set

At 12.00 V the procedure specifies a 2.50 A source limit for combined testing. That setting equals the 30 W boundary. Keep actual measured input strictly below it and allow for meter error. Add one branch at a time. Each current increase must settle without limiting. Wait five minutes at the completed set. Record all rails, including unloaded ones, and TST10 against TST3. Investigate a return magnitude above about 20 mV.

Measure each branch drop from its switched post to TST10, or subtract the two signed readings taken against TST3 under steady conditions. Divide by the actual branch resistance to estimate current. Sum currents on each rail. Multiply by the corresponding rail magnitude and sum to check output watts. Use independent hot-current measurements near limits.

> Monitor input and output together. A resistive load draws less current if voltage collapses. A low wattage cannot excuse a failed rail. Restore all switches to OFF and check recovery before shutdown.

<a id="p52"></a>

### 7   Record regulation and efficiency

Use a fresh record for each board and source. Log uncertainty when a value approaches a limit. The three right columns cover a Base load with only the bench input changed.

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

With Base selected by the approved ramp, compare 11.64, 12.00 and 12.36 V measured at the plug. Stay within that range for this controlled check. At 12.36 V the 30 W boundary is only 2.427 A. Reduce the limit as needed to keep margin. Recheck every output, then restore 12.00 V. Investigate a rail span exceeding about 1% of its nominal magnitude. All readings must remain in their signed windows.

#### Separate the three questions

**DC error** compares a rail to its label. **Load regulation** compares loaded with idle at the same input. **Line regulation** compares two inputs with the same loads. To express any difference as a percentage here, divide its magnitude by the nominal rail magnitude and multiply by 100.

**Efficiency** is 100 × total external output watts / J1 watts. Use simultaneous readings or a demonstrably steady load. A value above 100% flags a measurement, sign, timing or bookkeeping error. Include lead losses consistently by naming the measurement boundary.

<a id="p53"></a>

### 8   Oscilloscope connections

An oscilloscope plots voltage vertically against time horizontally. A bench scope's ground clips are normally joined to one another and to protective earth. A clip can complete a short circuit. Have the technician map all earth paths before connecting any instrument.

![Top side with the sockets at right. The red marks show tips, black marks show local output ground. Confirm pad identity against the PCB before connection.](../../rev5_tester_revB/renders/rev5-scope-points.png)

*Top side with the sockets at right. The red marks show tips, black marks show local output ground. Confirm pad identity against the PCB before connection.*

#### Ground stays at output ground

Use an isolated source with no unintended earth bonds. Connect conventional scope returns only to verified output GND. Never clip to TP2, a negative output, SW, U6's tab or the U4 and U7 exposed pads. A negative voltage goes on the tip. Keep protective earth intact. Use a suitably rated differential probe if both points move or the grounding arrangement is uncertain.

> Secure probes with power removed. A probe holder and a short spring keep the loop small. If the marked points cannot be reached without bridging pads, the supplier must provide safe test access. Do not improvise a live attachment.

<a id="p54"></a>

### 9   Measure ripple and headroom

First confirm DC level and sign. Then use AC coupling to magnify the small variation riding on the DC level. This view hides the DC level itself.

#### Make the observation repeatable

Use matching 10× probe and scope settings, 1 MΩ input, 20 MHz bandwidth limit, no averaging, about 10 mV/div and 2 µs/div at 100 MS/s or faster. Never terminate a powered rail directly into 50 Ω. With tip and spring on the same GND pad establish a noise floor below about 6 mV peak to peak. Improve a noisy setup before judging the board.

Use the shortest local ground shown. Record the larger peak-to-peak result from the fast view and a 1 ms/div peak-detect view. Repeat idle and with each verified set, observing the shutdown and mask rules. Check full-bandwidth spikes separately. Do not subtract peak-to-peak noise readings from each other.

| Rail | Tip | Spring | mVpp | Idle | Base | Analog | Digital |
| --- | --- | --- | --- | --- | --- | --- | --- |
| +15 | C22.1 | C22.2 | 100 |  |  |  |  |
| +12 | C25.1 | C25.2 | 50 |  |  |  |  |
| +5 | C62.1 | C62.2 | 50 |  |  |  |  |
| +3.3 | C63.1 | C63.2 | 33 |  |  |  |  |
| −5 | F4.2 | C50.1 | 50 |  |  |  |  |
| −12 | C39.2 | C39.1 | 50 |  |  |  |  |
| −15 | F3.2 | C63.2 | 100 |  |  |  |  |

#### Look for dropout with DC coupling restored

At 20 MHz bandwidth, start near 2 V/div with suitable offset and check for clipping. Measure the minimum at TP6 and maximum at C38.2 against output ground for each set, especially Analog. Require TP6 above +14.5 V and C38.2 more negative than −14.5 V throughout the steady run. Record the closest approach to zero.

TP6 minimum V   Base ______   Analog ______   Digital ______

C38 maximum V   Base ______   Analog ______   Digital ______

> A quiet output at idle cannot demonstrate headroom under load. Correlate any failure with U5 or U6 output at the same instant. The sign of the C38 measurement is essential.

<a id="p55"></a>

### 10   Watch startup and load steps

A meter may miss the first 50 milliseconds. A single-shot scope capture records whether a rail starts once, overshoots or repeatedly tries to recover.

#### Startup

Secure CH1 at TP3 and CH2 at the chosen live post, both referenced to verified output ground. Use DC coupling, 5 V/div and 100 ms/div. Trigger on TP3 rising through 5 V with about one fifth of the screen before the trigger. Check all seven rails one at a time. Start unloaded, then repeat under the approved Base load with the monitored combined-load setting.

Capture five one-second SW1 off-on restarts with Base selected for each rail. This controlled switch test involves no wiring changes. Verify each rail enters its signed window within 500 ms and stays there. Watch for at least two more seconds. Investigate overshoot past the outer limit, repeated retries or a reset. Check the input current limit if the loaded start fails.

#### Switch a known branch

Use CH1 at the live post, AC coupled at about 100 mV/div. CH2 monitors the switched post, DC coupled at about 5 V/div or 2 V/div for S6. Trigger at half the signed output on CH2, rising for positive and falling for negative. Start at 1 ms/div. Reverse slope for release. Check a DC-coupled capture as well to see the true final level.

| Already on | Toggle | CH1 / CH2 TST | Peak under | Settling ms |
| --- | --- | --- | --- | --- |
| None | S6 | 5 / 16 | 165 mV |  |
| S4 | S5 | 4 / 15 | 250 mV |  |
| S7 | S8 | 7 / 18 | 250 mV |  |
| None | S3 | 2 / 13 | 600 mV |  |
| None | S9 | 8 / 19 | 600 mV |  |
| S1 | S2 | 1 / 12 | 750 mV |  |
| S10 | S11 | 9 / 21 | 750 mV |  |

Aim for less than 5% excursion and return within 2% of the new steady level in 5 ms without sustained ringing. Start each row from all OFF with its own permitted subset. Contact bounce can produce multiple edges. This screens response but cannot generate a calibrated current step.

<a id="p56"></a>

### 11   Thermal tests and acceptance criteria

Only after the controlled bench tests pass should the supplier repeat idle and load checks using the intended isolated, regulated 12 V, 3 A adapter. Verify polarity, ground continuity and the ability to monitor DC input power first.

#### An attended run for each set

Start cool in still air and record room temperature. Keep tester heat from blowing onto the supply. Record all rail voltages and currents along with the temperatures below. Check the jack, contacts, Q1, rectifiers, inductors, PTCs, capacitors, beads, ICs, support bars, switches and guard. Use insulated sensors. Repeat ripple while warm.

Set __________   Adapter and cable ____________________   Board __________

| Min | Air | U2 | U5 | U6 | U8 | U11 | J1 | Hottest |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 |  |  |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |  |  |
| 10 |  |  |  |  |  |  |  |  |
| 15 |  |  |  |  |  |  |  |  |
| 30 |  |  |  |  |  |  |  |  |
| 45 |  |  |  |  |  |  |  |  |
| 60 |  |  |  |  |  |  |  |  |
| +10 |  |  |  |  |  |  |  |  |
| +20 |  |  |  |  |  |  |  |  |

Run for at least an hour and until the hottest rise above ambient changes by less than 1 °C over 15 minutes. Continue logging as necessary. Cool between sets. Stop at 80 °C on any supply component, 50 °C at any connector or accessible enclosure surface, a lower applicable limit, or accelerating heating. Apply the resistor, adapter and guard limits separately. These are stop triggers, not proof of safe touch or junction temperatures.

#### What a pass means

Record PASS only for the tests completed within limits. Use HOLD for uncertainty, omitted tests or unresolved anomalies. A failed screen warrants shutdown and investigation. Record the revision, environment, source, load, instruments and findings.

The tester reaches about 436 mA on either 15 V output, 421 mA on either 5 V output, 80 mA on either 12 V output and 150 mA at 3.3 V at nominal values. It cannot certify full current, a closed case, timed power dips, emissions or fault survival.

Disposition __________   Tests outstanding ________________________________

## Chapter 6 • Practical op-amp circuits

<a id="p57"></a>

### Choose rails for the signal

An operational amplifier uses power from its supply pins to change its output. The + and − signs at its two signal inputs describe which way those inputs steer the output. They are different from the power pins.

#### One rule with conditions

An op amp amplifies the difference between its inputs enormously. Returning some output to the inverting input makes the amplifier oppose error. In stable negative feedback, with input voltages inside the permitted common-mode range and enough output swing available, the two input voltages are nearly equal. Almost no current enters either input. Those approximations explain all three circuits that follow.

If a calculation demands −2 V from an amplifier powered by 0 and +5 V, the output hits its lower limit and the approximation fails. Even a valid output may be several volts away from a supply rail on an older device. Check both input range and output swing for the actual load.

#### Physical wiring for all three examples

Use one example at a time on a verified supply with the tester removed. These are separate classroom circuits, not parts included with either board. A lab supplier provides the specified DIP-8 IC, suitable solderless breadboard, insulated male jumper leads, 1% quarter-watt resistors, bypass capacitors and the indicated signal source or control. The instructor verifies the assembly before power.

Place the package across the breadboard center gap. Viewed from above with the notch up, count 1 to 4 down the left, then 5 to 8 up the right. Confirm the exact package data sheet. Check for split strips with power removed. Label the reference strip 0 V. For a split supply the negative strip is another powered conductor. Provide three distinct strips.

Run short power and return wires together. Use 100 nF, 50 V ceramic bypasses at the IC pins as specified on each page. Confirm actual signed voltages at the chip before applying a signal. The diagrams show signal connections. Power pins and unused channels are specified in the tables.

> Never feed a negative signal into an ordinary 3.3 V microcontroller input. Even a +5 V output can exceed its rating. Use a verified scaling, bias and protection circuit before any digital connection. Keep USB VBUS isolated.

<a id="p58"></a>

### LM358P • buffer a sensor

A 10 kΩ potentiometer represents a position sensor. Its voltage can change when a load draws current. A voltage follower supplies that current while disturbing the sensor very little.

![A unity-gain follower. The line returning from pin 1 to pin 2 is a direct connection. The potentiometer wiper drives pin 3.](figures/buffer.png)

*A unity-gain follower. The line returning from pin 1 to pin 2 is a direct connection. The potentiometer wiper drives pin 3.*

| Connection | LM358P dual, 8-pin DIP |
| --- | --- |
| Power | J2.6 (+5 V) to pin 8. J2.7 to the 0 V strip and pin 4. Fit 100 nF from 8 to 4. |
| Sensor supply | J2.5 (+3.3 V) to the upper end of a 10 kΩ linear pot. Lower end to 0 V. Wiper to pin 3. Use the lower part of its travel, about 0.5 to 2.0 V. |
| Feedback and load | Pin 1 to pin 2. A 10 kΩ resistor from pin 1 to 0 V models the receiving circuit. Read output at pin 1 relative to 0 V. |
| Second amplifier | Pin 5 to the same wiper. Pin 7 directly to pin 6. Leave pin 7 otherwise unloaded. |

#### What should the meter say?

At halfway, the pot is two 5 kΩ resistors. The unloaded wiper sits near 1.65 V. Connecting the load directly across the lower half would turn that half into 5 kΩ in parallel with 10 kΩ, about 3.33 kΩ. The wiper would fall to roughly 3.3 × 3.33/8.33 = 1.32 V.

With the follower, pin 3 takes little current. Pin 1 should instead be close to the wiper's 1.65 V and supply about 0.165 mA to the 10 kΩ load. The +5 V rail furnishes that energy. The sensor mainly supplies information.

> LM358 input and output operation near the positive rail is limited. The restricted wiper range leaves margin. A small offset is normal. A large error suggests the wrong pin, broken feedback, missing ground or clipping.

<a id="p59"></a>

### TL072CP • amplify a bipolar signal

A small alternating signal centered on zero should be able to go negative without hitting the floor of a single supply. Give a TL072CP both +12 V and −12 V and use its first amplifier at a gain of three.

![Pin 2 receives one third of the output. Feedback makes that sample follow pin 3.](figures/noninv.png)

*Pin 2 receives one third of the output. Feedback makes that sample follow pin 3.*

| Connection | TL072CP dual, 8-pin DIP |
| --- | --- |
| Power | J2.8 to pin 8 (+12 V). J2.2 to pin 4 (−12 V). J3 to a separate 0 V strip. Bypass pin 8 and pin 4 each to that strip with its own 100 nF ceramic. |
| Signal | Use a verified ground-compatible, low-impedance sine source at 1 kHz, 1.00 V peak to peak, zero offset. Signal to pin 3, return to 0 V. Add 100 kΩ from pin 3 to 0 V to define its level with the source absent. |
| Feedback | 20 kΩ from output pin 1 to pin 2. 10 kΩ from pin 2 to 0 V. Observe pin 1 with a high-impedance scope input. |
| Second amplifier | Pin 5 to 0 V. Pin 7 to pin 6. No other load on pin 7. |

#### Predict the waveform

Pin 2 sees 10/(20 + 10) of the output. The gain is 1 + 20/10 = 3. At a +0.50 V input peak expect about +1.50 V. On the other half cycle expect −1.50 V. The output is about 3 V peak to peak, in phase. Confirm the actual input at pin 3. Some generators display the amplitude expected into a 50 Ω termination.

If the lower half flattens, check pin 4 against the reference strip. Accidentally wiring it to 0 V removes the negative supply. A ground clip on pin 4 would be a potentially destructive mistake. All conventional instrument returns belong at the verified 0 V point.

<a id="p60"></a>

### LM741 • invert a DC measurement

A positive control voltage can command a negative output. This example uses a single LM741 in an 8-pin DIP. Its power and output pins differ from the dual amplifiers.

![Inverting connection. The summing junction at pin 2 is held near zero by feedback. No conductor joins it directly to the ground strip.](figures/invamp.png)

*Inverting connection. The summing junction at pin 2 is held near zero by feedback. No conductor joins it directly to the ground strip.*

| Connection | LM741, 8-pin DIP |
| --- | --- |
| Power | J2.9 to pin 7 (+15 V). J2.1 to pin 4 (−15 V). J3 to 0 V. Use one 100 nF ceramic from each supply pin to 0 V. |
| Input | Connect a 10 kΩ linear pot between J2.5 (+3.3 V) and 0 V. Wiper through 10 kΩ to pin 2. Connect pin 3 to 0 V. |
| Feedback and meter | 20 kΩ from output pin 6 to pin 2. COM stays on the 0 V strip. Measure the loaded wiper and pin 6 in DC volts. |
| Unused pins | Leave offset trim pins 1 and 5 and no-connect pin 8 open. Do not copy the dual-amplifier supply wiring. |

#### Why the sign reverses

With the connected wiper measured at +1.00 V, about 1 V/10 kΩ = 100 µA flows toward pin 2. Very little enters the op amp. Almost all must leave through the 20 kΩ feedback resistor. That needs a 2 V drop from the near-zero junction toward pin 6. The output is therefore about −2.00 V. At a measured +2.00 V input it should be about −4.00 V.

The 10 kΩ input resistor loads the potentiometer. Use the actual wiper reading in Vout ≈ −2 × Vin. In contrast, a direct connection between pin 2 and ground would prevent the feedback network from establishing the intended gain.

> A check for understanding. With +3.3 V directly at the input resistor, predict −6.6 V. The ±15 V pair gives plenty of room. An amplifier on ±5 V could never reach that requested output irrespective of resistor precision.

## Appendix A • Project references

<a id="p61"></a>

### Design files and simulations

You can trace the +5 V output from U1 to socket J2 on the schematic. To check how closely the LTspice model predicts the voltage at J2, the test engineer measures it on the assembled board under the same load.

#### Board drawings and assembly files

The last three pages of the PDF contain the assembly drawing and both KiCad schematics at their original sizes. The Markdown edition links to the same drawings. All paths in the table start at the root of the project.

| Location | Use |
| --- | --- |
| rev5/kicad and rev5/jlcpcb | These folders contain the schematic, PCB layout, footprints and assembly files. The count of 163 parts excludes hardware and unused pads. |
| rev5/renders | The drawing in assembly-top.svg shows where each part goes. The board views and STEP models show the proposed assembly. |
| rev5_tester_revB/kicad | The schematic shows how P2, P3, the switches and the test posts connect to the resistors. LOAD1 through LOAD11 label the switched nodes. TRIM16 through TRIM19 join resistors in series. |
| rev5_tester_revB/mechanical | The DXF files specify the supports, guard and switch masks. The supplier must match all three masks to the verified ON direction. |

#### Simulation files and load tables

**.archive/rev3/simulation** contains 16 LTspice cases and a summary in results.csv. The plot on page 27 uses samples from 01-steady.cir. You can find those samples in figures/ltspice-window.csv. The original project keeps the full waveform file locally. Cases 05-all-1khz.cir and 13-all-shared-ground.cir illustrate how the return path affects both logic supplies.

**.archive/rev4/simulation** includes the 16 Rev 3 cases and five simulations of the Rev 4 cutoff circuit. To compare the return paths, open copies of cases 05 and 13 in LTspice and plot V(o5,gm) and V(o33,gm) over the same interval with the same axis scales. Never reproduce the simulated faults on the boards.

**rev5/simulation/ltspice** holds the paired Rev 5 and Rev B decks, measurements and waveform samples. **rev5/simulation** contains the input-surge, inrush and startup-and-dips models and their CSV outputs. **rev5_tester_revB/verification** contains load-sets.csv and the three full state tables. In a switch-state integer, bit zero represents S1 and bit ten represents S11. A set bit closes the corresponding switch.

<a id="p62"></a>

### Component index

Both boards have a resistor labeled R1. On the supply, R1 is part of the feedback circuit, while on the tester it serves as a load.

| Rev 5 circuit | References |
| --- | --- |
| Input and detection | J1, SW1, F1, D1, D2, D14, Q1, Q2, U9, U10, R20, R21, R34 through R40, C52, C61, C64, TP1 and TP2 |
| Filter and bus | L5, L6, C1, C53, C54, TP3 and TP4 |
| +5 buck | U1, L1, R1, R2, R41, R42, C2 through C8 |
| +3.3 linear | U2, C11 through C13, C63 |
| +5 socket | FB1, U11, R47 through R51, C9, C10, C62, C67, C68, D13 |
| +15 boost | U3, L2, D3, R3 through R6, C14 through C21, C56, TP5 |
| +15 switch and +12 | U8, FB2, U5, R15 through R19, R45, C22 through C26, C55, TP6 |
| −15 and −12 | U4, L3, D4, FB3, F3, U6, R7 through R10, R46, C27 through C40, C65 |
| −5 | U7, L4, D7, FB4, F4, R11 through R14, R43, R44, C41 through C51, C66 |
| Clamps and indicators | D5, D6, D8 through D12, LED1 through LED8, R26 through R33 |
| Interfaces and bare sites | J2, J3 and H1 through H4. The design leaves SH1 through SH8, R22 through R25 and C57 through C60 empty. |

#### Rev B tester

| Function | References |
| --- | --- |
| Interface | P2 and P3, live TST1, TST2, TST4, TST5, TST7 to TST9 and black TST3, TST6, TST10 |
| Loads | S1 through S11 connect to TST11 through TST21. R1 through R15 sit above the board, while R16 through R19 mount directly on its surface. |
| Support system | The feet use H1 to H4, the mask uses H5 to H7 and the guard uses H2, H4, H8 and H9. H10 to H13 hold the resistor supports. |

## Appendix B • Public reading

<a id="p63"></a>

### Power conversion and protection

Open a title for the manufacturer's document. Start with the typical application picture and pin table. Then compare the conditions on a limit with those in this circuit. An absolute maximum is a damage boundary, never a recommended operating point.

#### Tutorials

[TI • Buck power-stage calculations](https://www.ti.com/lit/an/slva477c/slva477c.pdf) and [boost power-stage calculations](https://www.ti.com/lit/an/slva372d/slva372d.pdf) derive the duty ratios and peak-current checks behind L1 and L2.

[TI • Create an Inverting Power Supply From a Step-Down Regulator](https://www.ti.com/lit/an/slva317b/slva317b.pdf) shows the ground shift, duty cycle and voltage stresses used in U4 and U7.

[Analog Devices • AN88](https://www.analog.com/media/en/technical-documentation/application-notes/an88f.pdf) explains why a cable and ceramic input capacitor can produce a destructive surge and why damping helps.

#### Parts by schematic location

[Alpha & Omega • AO4421](https://www.aosmd.com/sites/default/files/res/datasheets/AO4421.pdf) gives Q1's source, drain, gate ratings and pulse limits. [TI • ATL431](https://www.ti.com/lit/ds/symlink/atl431.pdf) explains REF, anode and cathode behavior in U9 and U10.

[TI • TPS54302](https://www.ti.com/lit/ds/symlink/tps54302.pdf) covers U1's 400 kHz operation, light-load mode and feedback reference. [TI • TPS55340](https://www.ti.com/lit/ds/symlink/tps55340.pdf) describes U3's external diode, timing, compensation and soft start.

[TI • TPS54560](https://www.ti.com/lit/ds/symlink/tps54560.pdf) provides the U4 and U7 pin functions, internal enable bias and 0.8 V reference. Read its examples together with the inverting application note above.

[TI • TPS25921A](https://www.ti.com/lit/gpn/TPS25921A) gives U8's ENUV and OVP thresholds, fault reporting and rise-time equations. [TI • TPS25947 family](https://www.ti.com/lit/ds/symlink/tps25947.pdf) covers U11's reverse blocking, current limit and timer options. Look up the 470A variant and RPW package.

[ST • LDL1117](https://www.st.com/resource/en/datasheet/ldl1117.pdf), [ST • L78M](https://www.st.com/resource/en/datasheet/l78m.pdf) and [onsemi • MC79M00](https://www.onsemi.com/pdf/datasheet/mc79m00-d.pdf) give the linear regulator pinouts, required bypassing and test conditions. Compare the tabs before considering any thermal attachment.

<a id="p64"></a>

### Measurement and further study

#### Learn to measure

[Fluke • DC voltage with a digital multimeter](https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-measure-dc-voltage-with-a-digital-multimeter) explains the COM and V inputs. [Tektronix • Floating measurements and operator protection](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection) explains why a scope changes the circuit when its ground is connected.

[Analog Devices • UG-439, page 4](https://www.analog.com/media/en/technical-documentation/user-guides/ug-439.pdf#page=4) illustrates short probe connections. [MT-031](https://www.analog.com/media/en/training-seminars/tutorials/MT-031.pdf) covers grounding and [MT-101](https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf) explains decoupling.

[TI • Semiconductor and IC Package Thermal Metrics](https://www.ti.com/lit/an/spra953d/spra953d.pdf) explains why a board-dependent thermal resistance and a junction-to-top characterization parameter serve different purposes.

#### Practice and simulate

[TI • Handbook of Operational Amplifier Applications](https://www.ti.com/lit/an/sboa092b/sboa092b.pdf) develops feedback and gain. Compare the package drawings and operating ranges for [LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf), [TL072](https://www.ti.com/lit/ds/symlink/tl072.pdf) and [LM741](https://www.ti.com/lit/ds/symlink/lm741.pdf) before studying the worked examples.

[Analog Devices • LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) provides simulator software and tutorials. Try plotting a difference voltage before trusting a rail measured against an ideal zero.

#### Compare alternatives

[Sunhayato • SRX-42PS](https://shop.sunhayato.co.jp/products/srx-42ps) lists a switch choice in the output specification. [Digilent • Analog Discovery Studio](https://files.digilent.com/datasheets/Analog-Discovery-Studio-Datasheet.pdf#page=2) distinguishes fixed from programmable supplies. [Analog Devices • MAXREFDES1316](https://www.analog.com/media/en/reference-design-documentation/reference-designs/maxrefdes1316.pdf) shows a different breadboard design with USB input.

[Analog Devices • LT3045](https://www.analog.com/en/products/lt3045.html) and [LT3094](https://www.analog.com/en/products/lt3094.html) show the noise, dropout, capacitor and thermal considerations for a complementary pair of low-noise post-regulators.

> For a final check, trace S3 backward from R4 through P2.8, J2.8, U5 and U8 to U3. Then trace S9 through U6 to U4. Which branch goes through an electronic fuse? Only the positive one. Neither load depends on the external ±15 V socket contacts.

## Appendix C • TI model comparison

<a id="p65"></a>

### Manufacturer models and their limits

[Chapter 3](#p30) uses simplified controllers to follow the supply for 50 ms. Here we use models from Texas Instruments (TI) to ask a narrower question. How much does each voltage change as the tester switches on its loads?

#### What changed in the simulation

A transient model describes how a circuit responds over time. This comparison uses the same Rev 5 connections and all 19 Rev B resistors. All 74 IC pin connections in the schematic agree with the PCB, including the exposed pads. The tester has no ICs. TI supplies five readable PSpice models covering seven positions, including every switching converter.

| Position | Part family | Model used |
| --- | --- | --- |
| U1 | TPS54302 | [SLVMBL9](https://www.ti.com/lit/zip/SLVMBL9) • synchronous buck, including both switches |
| U3 | TPS55340 | [SLVMD92](https://www.ti.com/lit/zip/SLVMD92) • boost converter with external D3 |
| U4, U7 | TPS54560 | [SLVMCU1](https://www.ti.com/lit/zip/SLVMCU1) • two copies with local references |
| U8 | TPS25921A | [SLVMAE6](https://www.ti.com/lit/zip/SLVMAE6) • eFuse, timing and current limit |
| U9, U10 | ATL431A | [SLVMBJ2](https://www.ti.com/lit/zip/SLVMBJ2) • two precision shunt references |
| U11 | TPS259470A | The [TI family model](https://www.ti.com/lit/zip/SLVMDJ6) is encrypted for Cadence PSpice. The earlier approximation remains. |
| U2, U5, U6 | LDL1117, L78M12, MC79M12 | No suitable public transient libraries located at ST or onsemi. The three linear stages keep the earlier estimates. |

#### Why a direct connection can give a false answer

The TPS54560 model ties its ground to the simulator’s zero through 0.001 Ω. That would nearly short a negative rail. The interface instead presents each pin voltage relative to that chip’s return. It measures the current into the model and draws exactly that current between the corresponding board pin and the local return.

For example, U4 sees a bus near +11 V and a return near −15 V. The difference is 26 V. At an instant when its input draws 0.1 A, the modeled port transfers 2.6 W in either coordinate system.

> TI writes these files for PSpice. The [model directory](https://github.com/dbiersach/12v-8-rail-breadboard-power-supply/tree/main/rev5/simulation/ltspice/manufacturer) gives the adaptations, original file checks, pin connections and a repeatable download procedure. The adaptations have no independent validation from TI.

<a id="p66"></a>

### Startup of the board and the U8 eFuse

One experiment follows the board from a discharged state. A second gives U8 a known input so that its timing can be understood on its own.

![The time scales differ. The upper panel shows the supply with the tester attached and all switches open in 5 µs averages. The lower panel uses a separate eFuse circuit with 25 µs averages.](figures/ti-start.png)

*The time scales differ. The upper panel shows the supply with the tester attached and all switches open in 5 µs averages. The lower panel uses a separate eFuse circuit with 25 µs averages.*

#### Why the negative output moves first

At 5 ms the bus has reached 10.4 V and TST9 is at −6.91 V. The +15 V post is still at zero. U8 needs a higher input before it opens the path. Earlier solver attempts stopped near 3.43 ms and 4.04 ms. The adapted model reached the 5 ms endpoint. This short check cannot predict the rest of the startup.

#### How slowly does U8 pass the rising voltage?

In the lower experiment TP5 rises to 15.117 V in 1 ms. U8 drives 39 Ω and 22 µF with the actual divider, current setting and C55. Its timing pin charges before the output rises. TP6 passes 10% of the input’s final value at 5.03 ms and 90% at 16.99 ms. That roughly 12 ms interval describes the middle 80% of the rise.

> The 39 Ω load belongs only to this timing check. The three profile runs use the complete Rev B tester. They start with stored charge and cannot determine when the real board will be ready.

<a id="p67"></a>

### Power at the input, socket and load bank

For each profile we run the same experiment twice, once with the simplified models and once with the TI models. Both runs start with charged capacitors. Switch commands start at 0.200 ms and follow every 25 µs. Each load can arrive before the supply settles.

![The curves show the TI runs in 1 µs averages. The output capacitors supply current while the jack power catches up. The table compares the simplified models (Ref) with TI from 1.000 to 1.200 ms. Bank power goes to the tester resistors.](figures/ti-watts.png)

*The curves show the TI runs in 1 µs averages. The output capacitors supply current while the jack power catches up. The table compares the simplified models (Ref) with TI from 1.000 to 1.200 ms. Bank power goes to the tester resistors.*

| Profile | TI J1 (V) | TI J1 (A) | Ref J1 (W) | TI J1 (W) | Ref J2 (W) | TI J2 (W) | TI bank (W) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Base | 11.796 | 1.511 | 17.21 | 17.82 | 13.65 | 13.64 | 13.62 |
| Analog | 11.783 | 1.611 | 18.44 | 18.99 | 14.94 | 14.91 | 14.89 |
| Digital | 11.770 | 1.706 | 19.43 | 20.08 | 15.56 | 15.55 | 15.53 |

In Analog, the two 15 V outputs carry the largest loads. At J2 the models differ by about 0.03 W. In the TI run the plug contacts and switches absorb about 15 mW, calculated before rounding. The rest reaches the resistors.

> In Analog the mean input power fell 73 mW between the two halves of the final window. Changes in stored energy affect the power ratio, so it cannot establish steady efficiency. The 50 ms runs in [Chapter 3](#p30) use different timing.

<a id="p68"></a>

### The −5 V dip under the Digital load

Both Digital runs use the same switch commands. S5 gets its command at 0.375 ms and S8 at 0.400 ms. Each closes about 1 µs later. S5 loads +5 V and S8 loads −5 V while both rails are still responding to earlier switches.

![Rev B live posts relative to TST3 in 1 µs averages. Both panels show volts. Read the bottom scale carefully. Closer to the top means less negative.](figures/ti-step.png)

*Rev B live posts relative to TST3 in 1 µs averages. Both panels show volts. Read the bottom scale carefully. Closer to the top means less negative.*

#### Follow the −5 V rail

The TI model predicts a peak of −4.819 V near 0.509 ms. Under the same timing, the earlier model reaches −4.868 V near 0.471 ms. The two extremes differ by about 50 mV. The peak is 0.181 V closer to zero than the nominal −5 V. How much room does that leave before the provisional limit of −4.75 V? Subtract 0.181 V from 0.250 V to get 0.069 V, or 69 mV.

Halving the maximum time step from 25 to 12.5 ns reproduces the TI peak within 0.4 mV. This makes the transient worth checking on the board. It says little about component tolerances or the effect of a warm fuse.

> The 25 µs spacing deliberately overlaps responses. The 2% shift criterion applies separately once the voltage settles. A supplier should record the level before the step, the peak and the settled value independently.

<a id="p69"></a>

### Rail voltages and inductor currents

The table gives mean voltages at the live posts, using TST3 as zero, from 1.000 to 1.200 ms. Read the three columns across a row to see what changed when a different set of loads drew current.

| Live post | Base (V) | Analog (V) | Digital (V) |
| --- | --- | --- | --- |
| TST1  •  +15 V | +15.037 | +15.015 | +15.035 |
| TST2  •  +12 V | +11.990 | +11.990 | +11.990 |
| TST4  •  +5 V | +5.073 | +5.101 | +5.056 |
| TST5  •  +3.3 V | +3.289 | +3.300 | +3.289 |
| TST7  •  −5 V | −4.945 | −5.039 | −4.918 |
| TST8  •  −12 V | −11.990 | −11.990 | −11.990 |
| TST9  •  −15 V | −14.884 | −14.870 | −14.883 |

![Analog, 20 ns averages. The two models drive the same 10 µH inductors. L2 supplies the boost stage. L3 supplies the −15 V inverter. Their instantaneous currents can exceed the external load currents.](figures/ti-coils.png)

*Analog, 20 ns averages. The two models drive the same 10 µH inductors. L2 supplies the boost stage. L3 supplies the −15 V inverter. Their instantaneous currents can exceed the external load currents.*

In the three TI runs, all seven live posts stay inside the provisional ±5% windows throughout loading. In Analog, L3 reaches 2.11 A even though the −15 V tester branch draws about 0.43 A. The inverter also supplies U6 and delivers energy only during part of each cycle.

> LTspice relaxed its numerical tolerance once in Analog. Base and Digital finished without a relaxation. All three logs warn about very steep diode curves. Use the traces to choose measurements, and keep the bench limits provisional.

<a id="p70"></a>

### How to distinguish drift from ripple

If a voltage changes slowly while the converter switches, a meter can hide both effects. Try separating them by looking at the same signal on two time scales.

![TST9 in Digital relative to TST3. The top panel averages 1 µs per point. The lower panel expands the final 40 µs using 20 ns averages. Both subtract the same reference of −14.90 V.](figures/ti-drift.png)

*TST9 in Digital relative to TST3. The top panel averages 1 µs per point. The lower panel expands the final 40 µs using 20 ns averages. Both subtract the same reference of −14.90 V.*

#### What a peak to peak reading includes

Between 1.000 and 1.200 ms, the most positive and most negative readings differ by 32.48 mV. The mean of the second 100 µs is already 16.41 mV more negative than the mean of the first 100 µs. Much of that range therefore comes from the rail returning toward its target. Calling all 32.48 mV switching ripple would overstate the ripple.

#### Why the input power differs

Compare the runs in the [power table](#p67). Before rounding, the two models agree on socket power to within 0.028 W for all three profiles. Yet the TI models draw an extra 0.54 to 0.65 W at the jack. Both internal losses and changes in stored energy affect the input reading as the circuits settle. A longer observation would help separate those effects.

> To repeat the comparison, use the [model directory](https://github.com/dbiersach/12v-8-rail-breadboard-power-supply/tree/main/rev5/simulation/ltspice/manufacturer) to prepare the TI libraries. Run ti-digital.cir and ref-digital.cir in LTspice and plot V(tst9,tst3). Compare the same interval on both traces. The three simplified linear regulators cannot predict real ripple rejection on +3.3 V or ±12 V.

## Appendix D • Assembly and schematics

<a id="p71"></a>

### Rev 5 assembly locator

[Rev 5 assembly locator](../../rev5/renders/assembly-top.svg)

<a id="p72"></a>

### Rev 5 supply schematic

[Rev 5 supply schematic](../../rev5/12v-3a-to-8rail-rev5-schematic.pdf)

<a id="p73"></a>

### Rev B tester schematic

[Rev B tester schematic](../../rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf)
