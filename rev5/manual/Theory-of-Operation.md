# Breadboard power supply with eight rails

Theory of operation • Rev 5 supply and Rev B load tester

Dave Biersach

## One supply for a breadboard lab

A sensor circuit may need +3.3 V while an operational amplifier (op-amp) in the same experiment needs positive and negative supplies. Rev 5 puts those voltages on one breadboard supply. Students can study a signal that swings above and below ground without having to set up a separate bench supply for each voltage.

One regulated 12 V DC adapter feeds seven outputs. The board provides +3.3 V and three pairs of voltages, ±5 V, ±12 V and ±15 V. The eighth rail in the name is the common ground. Some outputs share a converter, so drawing current from one can affect another.

### Why the supply has a separate load tester

The Rev B load tester lets the test engineer check how well the supply holds each voltage as the load changes. Eleven switches select known resistor loads. Test posts on both sides of the switches let the engineer compare the rail voltage with the voltage that reaches the resistors.

### Where the 227 mA label beside S4 comes from

On the tester, S4 connects the +5 V rail to R5. With 5.00 V across 22 Ω, the calculated current is 5.00 V / 22 Ω, or about 227 mA. Current returns through the load ground at TST10 and plug P3 to J3 on the supply.

TST3 and TST6 sense ground through a different plug, P2. Even with P3 disconnected, all seven voltages can look right with the loads off. The supplier must check the return from TST10 to supply TP4 with power disconnected and discharge confirmed.

**Both boards are prototypes.** The supplier must establish continuous ratings by testing. Never close all eleven switches. The resistors can cause burns. [Chapter 5](#p45) gives the test sequence, load restrictions and stop conditions.

[Known limitations and gotchas](#p78) · [Voltage between socket pins](#voltage-between-socket-pins) · [Label table](#component-pin-and-signal-labels) · [Supply top](#rev-5-supply-top-silkscreen) · [Supply bottom](#rev-5-supply-bottom-silkscreen) · [Tester top](#rev-b-tester-top-silkscreen) · [Tester bottom](#rev-b-tester-bottom-silkscreen) · [Contents](#contents)

## Component, pin and signal labels

The letters in a part label tell you the type of part. The number picks out one part on that board. Supply R1 sets a voltage. Tester R1 draws current from the +15 V rail.

A dot selects a pin. J2.6 means pin 6 of supply socket J2. An underscore joins parts of a wire name. U1_FB is the feedback connection of U1.

[Rev 5 schematic](../12v-3a-to-8rail-rev5-schematic.pdf) · [Rev B schematic](../../rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf) · [Component index](#p62) · [Data sheets](#p63)

| Label | Meaning | Example on the supply or tester |
|---|---|---|
| 1x4, 1x9 | One row of contacts | Tester P3 has four pins for supply J3. P2 has nine pins for J2. |
| 2-3 | Closed switch contacts | On the tester, ON joins pin 2 to pin 3. The supplier verifies the direction with power disconnected. |
| 3V3 | 3.3 volts | The V marks the decimal point. +3V3_OUT at supply J2.5 becomes +3V3 at tester P2.5. |
| ±5 V | Pair of 5 V outputs | +5V_OUT at J2.6 and -5V_OUT at J2.3 share the same ground. The full span is 10 V. |
| 8-RAIL | Seven voltages and ground | Rev 5 counts the common ground once. J2 brings it out on two contacts. |
| ±12 V | Pair of 12 V outputs | +12V_OUT is on J2.8 and -12V_OUT on J2.2. Each voltage uses J2.4 or J2.7 as its reference. |
| +12V_IN | Adapter input | J1 feeds F1. The input return is GND_IN. The regulated +12V_OUT on J2.8 comes from U5. |
| +12V_SW | Switched adapter voltage | Q1 passes the input from +12V_D to L6 when enabled. This node precedes the input filter. |
| ±15 V | Pair of 15 V outputs | +15V_OUT is on J2.9 and -15V_OUT on J2.1. Both share the same ground. Their full span is 30 V. |
| +15V_SW | Switched boost voltage | U8 feeds FB2 and U5 here. The +15V_OUT line reaches J2.9 after FB2. |
| +136 mA, +194 mA | Added load current | The plus sign before a current means an extra load. S11 adds about 136 mA of load on the negative 15 V rail. |
| 0805 | Package size | On the supply, 10R 0805 specifies a 10 Ω resistor in an 0805 body. R22 through R25 stay empty. |
| A | Ampere or anode | 3A means 3 amperes. A on U9 and U10 identifies the anode, pin 3. |
| A1, A4 | Drawing sheet sizes | A1 in the supply title block and A4 on the tester describe paper sizes. |
| AGND | Analog ground | U3 pin 6 provides the reference for the control circuit. It connects to supply GND. |
| ANALOG | Tester load profile | S1, S2, S3, S9, S10 and S11. The other switches stay off. See page 51 for the sequence and limits. |
| AO4421 | Transistor part number | Supply Q1 switches the input path between +12V_D and +12V_SW. |
| ATL431AIDBZR | Shunt reference | U9 and U10 compare a fraction of the input voltage with an internal reference. |
| A to K | Drawing coordinates | Letters and numbers along the sheet edges locate parts. The tester uses rows A to D. |
| AUXOFF | Auxiliary channel control | U11 pin 3 can control a second power path. Rev 5 leaves this output open. |
| B | Base or revision letter | Q2_B goes to the base of supply Q2. TESTER B identifies the tester revision. See GND B for the sense contact. |
| BASE | Tester load profile | S1, S3, S4, S6, S7, S9 and S10. The other switches stay off. See page 51. |
| BOOT | Bootstrap supply | U1_BOOT, U4_BOOT and U7_BOOT feed the internal switch drivers. Each bootstrap capacitor returns to its own SW node. |
| BUS | Shared power line | +12V_BUS feeds the converters after L5. Its test pad is TP3, with TP4 as the return. |
| BZT52C15 | Zener diode | D14 limits the voltage between the gate and source of Q1. |
| C | Capacitor or collector | Supply C64 stores charge on the input side of Q1. The C pin of transistor Q2 is its collector. |
| C57_A to C60_A | Unused junctions | C57_A, C58_A, C59_A and C60_A join pads for optional damping parts. The crossed positions stay empty. |
| CENTER + | Positive center contact | The adapter plug has a positive center and a negative outer sleeve. See TIP and SLEEVE. |
| CLK | Clock input | The CLK part of RT/CLK denotes an external timing signal. Rev 5 uses a resistor instead. |
| COM | Common switch contact | Pin 2 on supply SW1 and tester S1 through S11. It connects to one of the other two pins. |
| COMP | Loop compensation | U3_COMP, U4_COMP and U7_COMP connect to parts that shape the regulator response to a load change. |
| CZ | Compensation junction | U3_CZ, U4_CZ and U7_CZ each join a resistor and capacitor in a feedback network. |
| D | Diode or drain | D1 is the supply input diode. D on Q1 means drain. The suffix in +12V_D identifies the node after D1. |
| DC | Direct current | 12V DC describes the adapter output. DC VOLTS marks the tester’s voltage measurement area. |
| DC-005-A200 | Barrel jack model | Supply J1 accepts the specified 5.5 × 2.1 mm center-positive plug. |
| DIGITAL | Tester load profile | The Base set plus S5 and S8. S2 and S11 stay off. See page 51. |
| DNP | Do not populate | Crosses mark parts the supplier leaves out. A bare test pad can also carry this flag and remain usable. |
| DVDT | Voltage change per unit time | C67 on U11 pin 7 controls how quickly the +5 V output rises. The wire is U11_SLEW. |
| E | Emitter | Q2 pin 2 connects the emitter to +12V_D. |
| E.D.A. | Electronic design automation | The KiCad title block identifies the software used to draw each schematic. |
| EN | Enable | U1_EN and U7_EN control converter startup. U4 pin 3 is open. U3 pin 3 connects to +12V_BUS. |
| ENUV | Enable and low-voltage cutoff | U8 pin 3 uses U8_UV. U11 pin 1 uses U11_UV. Each circuit checks its own input voltage. |
| EP | Exposed pad | The pad on U3 connects to GND. U4 and U7 have pads on -15V_PRE and -5V_PRE. Never ground those pads. |
| F | Fuse or farad | F1 is a resettable input fuse. F3 and F4 protect negative outputs. In 10uF, F means farad. |
| FB | Ferrite bead or feedback | FB1 to FB4 filter outputs. U1_FB, U3_FB, U4_FB and U7_FB carry voltage information back to the converters. |
| FLT | Fault or filtered voltage | U8_FLT drives red LED8 when low. U11 pin 4 is unused. +5V_FLT, -5V_FLT and -15V_FLT are power lines after beads. |
| FREQ | Frequency setting | R5 on U3_FREQ sets the switching frequency of the boost converter. |
| FUSED | After the fuse | +12V_FUSED runs from F1 to D1. It can remain live with SW1 off. |
| G | Gate | Q1_G goes to the gate of Q1. R21 connects it to Q1_SWG on the switch side. |
| GND | Ground reference | Supply J2.4, J2.7, TP4 and all four J3 pins share ground. On U4 and U7 the GND pins sit at negative voltages. |
| GND A, GND B | Tester sense labels | GND A is TST6 through P2.4. GND B is TST3 through P2.7. Both sense voltage. Load current returns through P3. |
| GND_IN | Adapter return | The sleeve of J1 and TP2 share GND_IN. A winding of L5 connects it to GND at TP4. |
| HOT | Burn hazard | The tester load resistors heat up under load. Keep the guard in place and allow the parts to cool. |
| IC | Integrated circuit | Each U number identifies a chip. Supply U1 and U3 perform different conversions. |
| Id | Sheet identifier | 1/1 in a drawing title block means sheet one of one. |
| ILIM | Current limit setting | R19 on U8_ILIM sets the limit for U8, ahead of the +15 V output and the +12 V regulator. |
| ILM | Current limit and monitor | R50 on U11_ILM sets the +5 V protection threshold. The pin voltage also reflects load current. |
| IN | Input | +12V_IN starts at J1.1. IN on U6 is -15V_PRE. The tester’s IN power limit applies at the supply input. |
| ITIMER | Overcurrent timing | U11 pin 10 sets the delay for an overload. Rev 5 leaves it open. |
| J | Jack or socket | J1 takes the 12 V adapter. J2 carries the outputs and two grounds. J3 provides four ground contacts. |
| K | Cathode | U9_K and U10_K identify the cathodes of the two voltage references. |
| k | Thousand | 75k on supply R1 means 75,000 Ω. An uppercase K on a pin has a different meaning. |
| L | Inductor or left | L1 to L4 store energy in the converters. L5 and L6 filter the input. L beside a tester switch means left. |
| L78M12CDT-TR | Positive linear regulator | U5 takes +15V_SW at its input and supplies +12V_OUT. |
| LC | Inductor and capacitor filter | +12V_LC lies between inductor L6 and the common-mode choke L5. |
| LDL1117S33R | 3.3 V linear regulator | U2 takes +5V_PRE and supplies +3V3_OUT at J2.5. |
| LED | Light-emitting diode | LED1 through LED7 indicate output voltages. LED8 indicates a fault at U8. A lit lamp cannot verify a lead. |
| LED1_A | -15 V lamp anode | R26 feeds LED1 from GND. Its cathode goes to -15 V. |
| LED2_A | -12 V lamp anode | R27 feeds LED2 from GND. Its cathode goes to -12 V. |
| LED3_A | -5 V lamp anode | R28 feeds LED3 from GND. Its cathode goes to -5 V. |
| LED4_A | +3.3 V lamp anode | R29 feeds LED4 from +3.3 V. Its cathode goes to GND. |
| LED5_A | +5 V lamp anode | R30 feeds LED5 from +5 V. Its cathode goes to GND. |
| LED6_A | +12 V lamp anode | R31 feeds LED6 from +12 V. Its cathode goes to GND. |
| LED7_A | +15 V lamp anode | R32 feeds LED7 from +15 V. Its cathode goes to GND. |
| LED8_A | Fault lamp anode | R33 feeds LED8 from +15V_PRE. U8_FLT pulls the cathode low to light the lamp. |
| LOAD1 | +15 V after S1 | TST11 connects to R1 and R2 in parallel. |
| LOAD2 | +15 V after S2 | TST12 connects to R3 in series with R16. |
| LOAD3 | +12 V after S3 | TST13 connects to R4. |
| LOAD4 | +5 V after S4 | TST14 connects to R5. The load returns to TST10. |
| LOAD5 | +5 V after S5 | TST15 connects to R6 in parallel with the series pair R7 and R18. |
| LOAD6 | +3.3 V after S6 | TST16 connects to R8. |
| LOAD7 | -5 V after S7 | TST17 connects to R9. |
| LOAD8 | -5 V after S8 | TST18 connects to R10 in parallel with the series pair R11 and R19. |
| LOAD9 | -12 V after S9 | TST19 connects to R12. |
| LOAD10 | -15 V after S10 | TST20 connects to R13 and R14 in parallel. |
| LOAD11 | -15 V after S11 | TST21 connects to R15 in series with R17. |
| LOAD GND | Tester load return | TST10 and all four P3 pins carry the combined return current to J3. TST3 and TST6 cannot replace P3. |
| L / R | Left and right | The letters mark the ends of a tester switch. The supplier checks the ON direction with a meter before applying power. |
| mA | Milliampere | 1,000 mA equals 1 A. The +136 mA marking at S2 means additional nominal current on +15 V. |
| MAX | Maximum | 20 W TOTAL MAX refers to all Rev 5 outputs together. The test engineer must stay below 20 W out and 30 W in. |
| MC79M12CDTRKG | Negative linear regulator | U6 takes -15V_PRE at pin 2 and supplies -12V_OUT at pin 3. |
| MHz | Megahertz | 100 MHz is 100 million cycles per second. The bead value 220R@100MHz refers to impedance at that frequency. |
| mm | Millimeter | The adapter plug has a 5.5 mm outside diameter and a 2.1 mm bore. |
| MMBT3906 | Transistor part number | Supply Q2 acts on the gate of Q1 when the input voltage rises too high. |
| NC | Reserved pin (no connect) | On U3 the manufacturer requires pins 10 and 14 to connect to ground. Both connect to GND on Rev 5. |
| nF | Nanofarad | 100nF means 100 billionths of a farad. C4 is one example. |
| OFF | Open load or disabled supply | A tester switch joins pins 2 and 1, leaving its load disconnected. Supply SW1 does not isolate J1 or C64. |
| ON | Selected contact | Tester ON joins pins 2 and 3. Supply SW1 uses pins 2 and 1 for ON. The two switch types differ. |
| OS102011MA1QN1 | Slide switch model | SW1 controls the supply input transistor Q1. |
| OUT | Output | The suffix marks a socket output such as +5V_OUT. On a chip, OUT is the pin that supplies power to the next stage. |
| OV | High-voltage sense node | U8_OV and U11_OV carry divided input voltages to the overvoltage pins. |
| OVLO | Overvoltage lockout | U11 pin 2 senses U11_OV. Excess input voltage can switch off the +5 V path. |
| OVP | Overvoltage protection | U8 pin 8 senses U8_OV. It monitors the voltage at the input to U8. |
| P | Mating plug | Tester P2 mates with J2 on the supply. P3 mates with J3. Both connectors are necessary. |
| pF | Picofarad | 100pF means 100 trillionths of a farad. C6 has this value. |
| PGND | Power ground | U3 pins 11 to 13 carry switching current to the ground plane. |
| PINS | Direction of the plugs | The arrows point toward the mating edge. The square pad at the bottom of each group identifies pin 1. |
| PRE | Before output protection or filtering | +5V_PRE, +15V_PRE, -5V_PRE and -15V_PRE are internal nodes. The socket voltages can differ under load. |
| PTC | Positive temperature coefficient | The resistance of a resettable fuse rises as it heats. A brief overload can pass before the fuse heats up. |
| Q | Transistor | Q1 switches input power. Q2 helps turn Q1 off if the input voltage rises too high. |
| R | Resistor, ohms or right | Supply R1 sets feedback. Tester R1 draws current. 100R means 100 Ω. R beside a tester switch means right. |
| REF | Reference input | U9_R and U10_R connect to REF on U9 and U10. Each divider sets a voltage threshold. |
| RESET ALL OFF | Tester switch instruction | The engineer returns all eleven switches to OFF between sets. Rev B has no reset button. |
| REV | Revision | REV 5 identifies the supply. The letter B identifies the matching load tester. |
| RT, RT/CLK | Timing resistor or clock | U4_RT and U7_RT connect to pin 4 of each converter. The timing resistors set their switching frequencies. |
| S | Load switch or source | Tester S1 through S11 select loads. S on supply Q1 means source, on +12V_D. |
| SENSE_A | Ground sense A | Tester TST6 reaches supply J2.4 through P2.4. The tester keeps this connection separate from LOAD GND. |
| SENSE_B | Ground sense B | Tester TST3 reaches supply J2.7 through P2.7. It can read correctly even with the P3 return open. |
| SH | Shield solder pad | SH1 to SH8 are bare grounded pads on the supply. They have no fitted parts. |
| SLEEVE | Outer barrel contact | Supply J1 pin 2 connects the outside of the adapter plug to GND_IN. |
| SLEW | Output rise rate | U11_SLEW connects C67 to the DVDT pin on U11. |
| SMA | Surface-mount diode package | SS36 SMA identifies the diode type and package at D4. |
| SMBJ24A | Transient suppressor | D2 sits between +12V_D and GND_IN to limit short voltage spikes. |
| SMBJ5.0A | Transient suppressor | D13 sits across +5V_OUT and GND at the socket. |
| SS | Soft start | U3_SS and U8_SS connect to capacitors that control startup. SS in a diode part number has a different meaning. |
| SS-12D10-G050 | Tester switch model | S1 through S11 use this switch. The supplier verifies which direction closes contacts 2 and 3. |
| SS34 | Schottky diode | Supply D3 conducts from the switching node of U3 toward +15V_PRE. |
| SS36 | Schottky diode | D4 belongs to the -15 V converter around U4. |
| SS54C | Schottky diode | D1 sits in series with the adapter input after F1. |
| SW | Switch or switching node | SW1 is the supply switch. U1_SW, U3_SW, U4_SW and U7_SW are rapidly changing voltages at the converters. |
| SWG | Gate control through SW1 | Q1_SWG joins supply SW1 pin 1 to R21 in the control path for Q1. |
| SWITCH | Jack contact | J1 pin 3 is the jack’s switched contact. Rev 5 connects it to GND_IN. |
| SW OUT | Switched output | Tester TST11 through TST21 connect to the resistor side of S1 through S11. |
| SYNC | Synchronization | U3 pin 5 can accept clock timing. It connects to GND here, so R5 sets the frequency. |
| T1 to T6 | Printed test pad labels | T1 and T2 appear on the back. The actual TP1 and TP2 pads are on top. T3 through T6 identify TP3 through TP6. |
| TIP | Center contact | J1 pin 1 receives the positive 12 V input. The sleeve provides the return. |
| TP | Supply test point | TP1 uses TP2 as its reference. TP3, TP5 and TP6 use TP4. The tester uses TST numbers. |
| TPS25921ADR | Electronic fuse | U8 controls the +15 V path that also supplies U5. Its fault signal drives LED8. |
| TPS259470ARPWR | Electronic fuse | U11 limits current and opposes reverse flow on +5 V. Never drive this output from another source. |
| TPS54302DDCR | Step-down converter | U1 produces +5V_PRE from the converter bus. |
| TPS54560DDAR | Inverting stages | U4 and U7 use this regulator to produce -15V_PRE and -5V_PRE. |
| TPS55340RTER | Step-up converter | U3 raises the bus voltage to +15V_PRE. |
| TRIM16 to TRIM19 | Series resistor junctions | TRIM16, TRIM17, TRIM18 and TRIM19 lead to fixed 10 Ω resistors. They set the load values for S2, S11, S5 and S8. |
| TST | Tester measurement post | TST4 is on the +5 V rail. TST14 is after S4. The voltage across R5 is V(TST14) minus V(TST10). |
| U | Integrated circuit | The number identifies the chip. In U1.4 the dot selects pin 4, the feedback input of U1. |
| uF | Microfarad (µF) | The drawing uses u for micro. 10uF means 10 millionths of a farad. |
| uH | Microhenry (µH) | 10uH is the inductance of L1. One microhenry is a millionth of a henry. |
| USB | Universal Serial Bus | A USB connection can bring power into a circuit. Keep USB power separate from the +5 V output. |
| UV | Low-voltage sense node | U8_UV and U11_UV feed the ENUV pins of the two electronic fuses. |
| V | Volt | The sign gives polarity relative to the reference. Tester TST9 is nominally -15 V relative to TST3. |
| VBUS | USB bus power | The rear warning prohibits tying the USB power conductor to the Rev 5 +5 V rail. |
| V DC | Volts of direct current | The supply requires regulated 12 V DC. Keep the 19 V adapter away from Rev 5. |
| VIN | Voltage input | U1, U3, U4 and U7 receive +12V_BUS at VIN. U4 and U7 measure it relative to their own negative rails. |
| W | Watt | 100R 10W marks a 100 Ω resistor rated at 10 W. At 15 V it dissipates 2.25 W. |
| x | By | In 5.5 x 2.1 mm the two numbers describe the outside and inside diameters of the plug. |

## Rev 5 supply, top silkscreen

With J1 on the left, J3 is the upper socket on the right. J2 pin 1 is the square pad at the bottom, beside the -15V marking.

![Rev 5 supply, top silkscreen before assembly](../renders/rev5-2d-top.png)

## Rev 5 supply, bottom silkscreen

J1 is on the right in this view. The T1 and T2 markings are on the back, but the TP1 and TP2 pads are on the component side.

![Rev 5 supply, bottom silkscreen before assembly](../renders/rev5-2d-bottom.png)

## Rev B tester, top silkscreen

P3 is above P2 on the left. Follow S4 across the board from TST4 to the switched post TST14 and the outline of R5.

![Rev B tester, top silkscreen before assembly](../../rev5_tester_revB/renders/tester-B-2d-top.png)

## Rev B tester, bottom silkscreen

P3 and P2 are on the right. The printed switch sets refer to the S numbers on the component side. See [page 51](#p51) for the permitted combinations.

![Rev B tester, bottom silkscreen before assembly](../../rev5_tester_revB/renders/tester-B-2d-bottom.png)

## Voltage between socket pins

With the component side up and J1 on the left, read J2 from the bottom up. Pin 1 is at the bottom. Pins 4 and 7 share ground. The diagram shows voltage levels. See [page 5](#p5) for the physical pin order.

### A circuit that needs +5 V

The positive supply input uses J2.6 and the return uses J2.7. The circuit sees V(J2.6) minus V(J2.7), or +5 V minus 0 V = +5 V. Leave J2.3 unused.

### An amplifier that needs ±5 V

The positive supply pin uses J2.6, the negative supply pin uses J2.3 and the signal common uses J2.7. The full span is +5 V minus (−5 V) = 10 V. Check the amplifier’s total supply rating as well as the voltage on each pin.

| Output pair | Positive pin | Common return | Negative pin | Full span |
|---|---|---|---|---|
| ±5 V | J2.6   +5 V | J2.7    0 V | J2.3   −5 V | 10 V |
| ±12 V | J2.8   +12 V | J2.7    0 V | J2.2   −12 V | 24 V |
| ±15 V | J2.9   +15 V | J2.7    0 V | J2.1   −15 V | 30 V |

> J2.3 is a live negative rail. Using it as the return for a +5 V circuit puts 10 V across that circuit. A grounded probe clip on J2.3 can short the rail through another instrument. Keep protective earth connected.

On the board, J2.7 sits above J2.6. Before changing any wiring, the operator must [disconnect all sources and verify discharge](#p45).

## Contents

[Known limitations and gotchas](#p78) · [Voltage between socket pins](#voltage-between-socket-pins)

### 1   Why seven voltages?

- [Powering analog and digital circuits](#p3)
- [Choosing a bench power supply](#p4)
- [Pin limits and the power budget](#p5)
- [Current, power and energy](#p6)
- [The 12 V DC adapter](#p7)
- [Reading the drawings](#p8)

### 2   Inside the supply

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

### 3   Failure modes and simulation

- [Voltage ripple and transients](#p23)
- [Feedback stability and ringing](#p24)
- [Power losses and heat dissipation](#p25)
- [Troubleshooting the supply](#p26)
- [Ripple along the +5 V path](#p27)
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

### 4   The passive tester

- [The Rev B resistive load tester](#p40)
- [Load current and voltage sensing](#p41)
- [Switches, test points and loads](#p42)
- [Series and parallel load resistors](#p43)
- [Tester supports, guard and switch masks](#p44)

### 5   Systematic verification

- [Test sequence and stop conditions](#p45)
- [1   Check the tester with power off](#p46)
- [2   Locate the supply test points](#p47)
- [3   Reverse current and initial startup](#p48)
- [4   Connections and checks without a load](#p49)
- [5   One switch at a time](#p50)
- [6   Permitted load combinations](#p51)
- [7   Record regulation and efficiency](#p52)
- [8   Oscilloscope connections](#p53)
- [9   Measure ripple and headroom](#p54)
- [10   Capture startup and load steps](#p55)
- [11   Thermal tests and acceptance criteria](#p56)

### 6   Operational amplifier circuits

- [Choosing supply voltages for an amplifier](#p57)
- [LM358P • sensor voltage buffer](#p58)
- [TL072CP • amplifying a bipolar signal](#p59)
- [LM741 • inverting a DC voltage](#p60)

### Appendix A   Project references

- [Design files and simulations](#p61)
- [Component index](#p62)

### Appendix B   Data sheets and tutorials

- [Power conversion and protection](#p63)
- [Measurement and further study](#p64)

### Appendix C   TI model comparison

- [Manufacturer models and their limits](#p65)
- [Startup of the board and the U8 eFuse](#p66)
- [Power at the input, socket and load bank](#p67)
- [The −5 V dip under the Digital load](#p68)
- [Rail voltages and inductor currents](#p69)
- [How to distinguish drift from ripple](#p70)

### Appendix D   Assembly and schematics

- [Rev 5 assembly locator](#p71)
- [Rev 5 supply schematic](#p72)
- [Rev B tester schematic](#p73)

### Appendix E   Rev 5 thermal estimates

- [Rev 5 temperatures in open air](#p74)
- [How much heat the board releases](#p75)

### Appendix F   Input protection

- [How much risk does inrush pose?](#p76)
- [Reducing D1 heat and controlling startup](#p77)

### Appendix G   Known limitations and gotchas

- [Known limitations and gotchas](#p78)
- [Power and probe connections](#p79)
- [The tester return and socket polarity](#p80)
- [External power and tester loads](#p81)
- [Protection and startup limits](#p82)
- [Load readings and design priorities](#p83)

## Chapter 1 • Why seven voltages?

<a id="p3"></a>

### Powering analog and digital circuits

Imagine a sound level meter with a microphone, an amplifier and a 3.3 V microcontroller. The microphone signal swings above and below ground. The microcontroller’s analog input accepts voltages only between ground and a positive limit.

The amplifier can use positive and negative supplies to reproduce both halves of the waveform. The circuit then has to shift the signal into the range the microcontroller can read. A 5 V display needs a supply of its own. Each line that distributes one of these voltages is a rail.

![The 12 V adapter plugs into the left side of the Rev 5 board. The output sockets are on the right.](../renders/rev5-3d-front-left.png)

_The 12 V adapter plugs into the left side of the Rev 5 board. The output sockets are on the right._

#### Seven output voltages and a common ground

The Rev 5 board takes direct current (DC) from one isolated 12 V adapter and supplies seven fixed voltages. The eighth rail is their common ground, the 0 V reference. One board can power an amplifier at ±15 V, a filter at ±12 V and a microcontroller at +3.3 V as long as the loads stay within the [limits on page 5](#p5).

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
| Rev 5 prototype | ±15 V, ±12 V, ±5 V and +3.3 V from one 12 V input | All seven voltages are available at once, but the outputs share a ground and cannot be adjusted. |

#### When fixed voltages are useful

A lab that works mainly with microcontrollers may need only +3.3 V and +5 V. The three negative outputs would add cost and take up space. For a modular synthesizer, the deciding factor may be how much current all the modules draw together at ±12 V.

Fixed outputs save time in a teaching lab where each class builds the same circuit. If you work on a variety of prototypes, you may prefer two adjustable outputs, each with its own meter and current limit. [Appendix B](#p64) links to the specifications for the three commercial examples.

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

#### Isolation and filtering on the Rev 5 board

The adapter provides the isolation. On Rev 5, L1 through L4 each store energy in one winding, and L6 filters the input. L5 has two windings that share a magnetic field, but current can flow straight through each one. L5 filters noise without isolating the board from the adapter.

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

## Chapter 2 • Inside the supply

<a id="p9"></a>

### Power supply block diagram

Start at an output on the right and follow the arrows backward to find its converter. Outputs that lead back to the same converter share its current capacity. Each load also needs a path through ground to complete the circuit.

![Four switching converters supply seven outputs. Three outputs also pass through linear regulators. PRE marks a raw output, FLT a filtered connection and SW a switched supply.](figures/tree.png)

_Four switching converters supply seven outputs. Three outputs also pass through linear regulators. PRE marks a raw output, FLT a filtered connection and SW a switched supply._

#### Why the ±12 V regulators need more than 12 V

The cable, input diode and switch each drop some voltage. That leaves less than 12 V for a linear regulator that can only reduce the voltage further. A boost converter solves this problem by raising the voltage to about +15 V first. U5 can then hold its output at +12 V. On the negative side, U6 uses the same principle to produce −12 V.

#### Which outputs share protection

When output switch U8 opens, it cuts power to both +15 V and +12 V. U11 protects the external +5 V output, but U2 draws power before U11 and can continue to supply +3.3 V. Likewise, U6 draws power before F3, so an open F3 can leave −12 V available.

> A rail name ending in SW identifies a switched supply. A converter pin labeled SW carries rapid voltage pulses. Never connect an experiment to that pin.

<a id="p10"></a>

### J1 to TP1 • the unswitched input

The circuit between the jack and TP1 protects the board against reversed polarity and brief surges. A plug can also make and break contact several times as it slides into the jack.

#### Input polarity and current protection

J1 is a DC-005-A200 jack with a 2.0 mm center pin. Pin 1 feeds F1, while the sleeve on pin 2 and the auxiliary contact on pin 3 both connect to GND_IN. The auxiliary contact does not select a power source. TP2 provides access to the input return.

F1 is a resettable fuse with a positive temperature coefficient (PTC). As it heats up, its resistance rises sharply. The 3 A hold and 6 A trip values apply under specified test conditions. An adapter that limits current to 3 A can sustain a damaging fault without tripping F1. F1 needs time to cool with power disconnected before it recovers.

D1 is an SS54C Schottky diode rated at 40 V and 5 A. Current from F1 enters the anode of D1 and leaves through the cathode, the striped end at +12V_D. TP1 connects to this point. Reversing the input polarity blocks that path. A Schottky diode has a relatively low forward voltage, but even a 0.4 V drop at 2 A releases 0.8 W near the jack.

#### Protection against voltage surges

D2, an SMBJ24A transient voltage suppressor (TVS), connects across TP1 and TP2. It draws very little current at its 24 V standoff rating. Once the voltage reaches breakdown, D2 diverts surge current. Even while D2 conducts, the voltage can reach 38.9 V at the specified pulse current. D2 cannot reduce a sustained 19 V input to 12 V.

Two capacitors also connect across TP1 and TP2. The ceramic C52 (10 µF, 50 V) responds to rapid changes in current. On its own it can exchange energy with the cable inductance and cause repeated voltage swings. The electrolytic C64 (100 µF, 35 V) stores additional charge, and its internal resistance helps damp those swings.

> Turning off SW1 leaves D2, C52, C64 and the detector supply connected. The test engineer must unplug J1, disconnect every other source and verify that the capacitors have discharged.

<a id="p11"></a>

### Q1 and the voltage window

SW1 controls the gate of Q1. The load current flows through Q1, so either voltage detector can turn the supply off even with SW1 on. One detector responds to low voltage and the other to high voltage.

#### How Q1 switches the positive supply

Q1 is an AO4421, a metal oxide semiconductor field effect transistor (MOSFET) with a P channel. The voltage between the insulated gate and the source controls the current from the source to the drain. Pins 1 to 3 connect the source to +12V_D, pin 4 connects to the gate and pins 5 to 8 connect the drain to +12V_SW. Lowering the gate voltage relative to the source turns Q1 on. Raising it back to the source voltage turns Q1 off.

R20 (47 kΩ) pulls the gate back to the source when the control circuit releases it. C61 (1 µF) slows the transition. Q1 then spends more time carrying current while it still has a voltage drop across it, so it releases more heat. D14, a 15 V Zener diode with its cathode at the source, limits the voltage across the gate insulation. The gate rating is ±20 V and the drain rating is 60 V.

#### Protection against low input voltage

In the ON position SW1 connects pin 2 to pin 1, leaving pin 3 unused. U9, an ATL431A, can then pull the gate down through R21 (10 kΩ). U9 starts drawing current when its reference pin (REF) rises about 2.5 V above its anode at GND_IN. R34 (27 kΩ) connects REF to TP1, R35 (10 kΩ) connects it to TP2 and R36 (100 kΩ) feeds back the voltage at the drain of Q1.

With Q1 off and its drain near zero, TP1 must reach about 9.93 V to turn Q1 on. Once Q1 conducts, its drain helps keep REF high until TP1 falls to about 7.81 V. This difference between the two thresholds, called hysteresis, prevents small voltage fluctuations from repeatedly switching the supply on and off.

#### Protection against high input voltage

R37 (47 kΩ) and R38 (10 kΩ) set the threshold of U10, another ATL431A, at about 2.5 × (1 + 47/10) = 14.25 V at TP1. Below that threshold R40 (10 kΩ) holds the base of Q2 near its emitter. Above the threshold, U10 draws current through R39 (10 kΩ) from the base of Q2. This turns on Q2, an MMBT3906 bipolar transistor of the PNP type. Q2 pulls the gate of Q1 toward its source and turns Q1 off.

> These estimates apply at TP1, after D1. Component tolerances, detector delay, source impedance and stored charge affect the actual switching voltages. Use only the specified 12 V DC source.

<a id="p12"></a>

### Input noise and filtering

Switching converters draw current in pulses. Without an input filter, those pulses can travel along the adapter cable and interfere with nearby equipment.

![The two windings of L5 share a magnetic core. One winding connects TP2 to TP4 inside the filter.](figures/filter.png)

_The two windings of L5 share a magnetic core. One winding connects TP2 to TP4 inside the filter._

#### Noise between the two conductors

Load current travels out on one wire and back on the other. Noise between those wires is called differential noise. C53 (10 µF) gives those pulses a short path between +12V_SW and GND_IN, while L6 (2.2 µH) opposes rapid changes through the cable. C54 (10 µF) provides another short return path at +12V_LC. These three parts form a pi filter, named for its shape on the schematic.

#### Noise traveling along both conductors

At high frequencies, current can travel in the same direction on both wires and return through stray capacitance to nearby objects. The magnetic fields from these currents reinforce each other in L5, while the fields from normal load current largely cancel. The TDK ACM7060 choke uses that difference to suppress noise shared by both wires, called common mode noise. Impedance describes how strongly a part opposes current at a particular frequency. The 700 Ω rating for L5 applies at high frequency. Its DC resistance is much lower.

One winding of L5 connects pins 1 and 4 to feed +12V_BUS at TP3. The other connects pins 2 and 3 between GND_IN and board ground at TP4. C1 (100 µF, 35 V) stores charge across the filtered bus. Ceramic capacitors at each converter keep the shortest pulses close to the chip. C64 cannot replace C1 because Q1 separates them.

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

U4 and U7 use the same pins for each function. Compare pin 3 first. U4 starts with that pin open, while U7 uses a divider whose voltage changes as its negative output develops.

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
| Enable pin 3 | The internal bias enables U4 with pin 3 open. | R43 (178 kΩ) connects to the bus and R44 (27 kΩ) to the negative reference. |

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

### Printed circuit board layout

A printed circuit board (PCB) connects parts with copper tracks. Wider areas of copper carry current and spread heat. Plated holes called vias connect the layers. Even short tracks have resistance and inductance.

![From top to bottom, the square 10 µH inductors L1 through L4 belong to the +5 V, +15 V, −15 V and −5 V converters respectively.](../renders/board-top.png)

_From top to bottom, the square 10 µH inductors L1 through L4 belong to the +5 V, +15 V, −15 V and −5 V converters respectively._

#### Copper layers and heat transfer

The board measures 105 × 77 mm and has four 8.5 mm corner notches. The top layer carries 163 parts and the short power connections. The first inner layer contains GND and GND_IN regions. The second carries +12V_BUS and the input return. The bottom layer carries return currents, +3.3 V and the negative supplies. Its copper also spreads heat.

The supplier must fill 16 thermal vias with epoxy and cap them with copper so molten solder stays on the pads instead of draining into the holes. U3 has four vias, while U4 and U7 each have six. Only the vias under U3 connect to board ground. Each inverter needs its own negative return.

#### Mounting holes and unused pads

H1 through H4 are unplated 3.5 mm holes for insulating supports. SH1 through SH8 are grounded pads for an optional shield. TP1 through TP6 provide bare copper for probes. The design leaves eight resistor and capacitor positions empty for possible damping circuits.

## Chapter 3 • Failure modes and simulation

<a id="p23"></a>

### Voltage ripple and transients

A sensor can stop working during a voltage dip that lasts only a few microseconds. A digital multimeter (DMM) averages the voltage over time, so its display may never change.

![The enlarged vertical scales show the difference between repeating ripple, a brief response to a change in load and oscillations that persist.](figures/noise.png)

_The enlarged vertical scales show the difference between repeating ripple, a brief response to a change in load and oscillations that persist._

#### Ripple, spikes and changes in load

Ripple is a regular fluctuation around the DC voltage. As the current through a buck inductor rises and falls, the output capacitors charge and discharge. A real capacitor behaves as though it has a small resistor in series. This equivalent series resistance (ESR) causes an immediate voltage change when the current changes abruptly. A low ESR helps C19, C33 and C47 reduce ripple. At the input, some ESR in C64 helps damp oscillations in the cable.

A spike can come from the inductance of a connection. If the current through 10 nH changes by 1 A in 10 ns, the connection develops 1 V. Short loops, nearby ceramic capacitors, ground planes and ferrite beads help reduce these spikes. A long ground lead on the oscilloscope probe can pick up a similar signal.

A sudden increase in load, called a load step, can drain charge from C62 or C63 before the regulator responds. A long jumper slows the supply of current to the load, so the load also needs a bypass capacitor nearby. If the voltage stays low, the cause may be a poor contact or a current limit.

#### How noise reaches a feedback circuit

The electric field around a switching connection can disturb a nearby feedback track. When the current in one loop changes, its magnetic field can induce a voltage in a neighboring loop. If two converters switch at slightly different frequencies, their signals can combine to produce a slow beat. On Rev 5 the engineer can check whether the noise coincides with switching at U1 or pulses through the inverter diodes. The route of the sense track to U9 can help explain how it picks up noise.

<a id="p24"></a>

### Feedback stability and ringing

When a load suddenly draws more current, the regulator increases its output. If the correction comes too late or is too large, the voltage can overshoot the target. Repeated corrections can make the voltage oscillate.

#### Distinguishing resonance from feedback problems

An inductor and a capacitor can exchange energy after a sharp voltage change. This often produces rapid oscillations, or ringing, that fade away. If oscillations persist or grow after a change in load, the engineer also needs to check the feedback loop. Either mechanism can produce a similar waveform.

Compensation sets how quickly a regulator corrects an error. U3 uses R6 with C16 and C17. The corresponding parts are R10 with C31 and C32 for U4 and R14 with C45 and C46 for U7. U1 uses internal compensation and C6. In a boost converter, holding the switch closed longer delays the next pulse through the diode. The output can briefly fall before the extra energy arrives, which limits how fast the loop can respond.

#### Optional damping circuits

| Unfitted parts | From | To |
| --- | --- | --- |
| R22 and C57 | U1_SW | Board GND |
| R23 and C58 | U3_SW | Board GND |
| R24 and C59 | U4_SW | −15V_PRE |
| R25 and C60 | U7_SW | −5V_PRE |

A resistor and capacitor in series across a switching path form an RC snubber. The capacitor passes a pulse of current through the resistor, which converts some of the oscillation energy into heat. Too much capacitance wastes power every cycle. The design leaves these pads empty until the engineer measures ringing, pulse energy and temperature to select suitable values.

#### Measuring stability

The test engineer injects a small disturbance into the feedback loop. On each trip around the loop, the signal changes in size (gain) and shifts in time (phase). Both depend on frequency. At the frequency where the gain equals one, the phase margin tells us how much more lag the loop can tolerate. Where the correction would reinforce the error, the gain margin tells us how much the gain can increase. Rev 5 targets 45° of phase margin and 10 decibels (dB) of gain margin. A load step can reveal oscillation, but a DC load test cannot establish either margin.

<a id="p25"></a>

### Power losses and heat dissipation

A regulator can hold its output voltage while it overheats. To estimate the temperature rise, you need both the power it dissipates and the resistance to heat flow between the chip and its surroundings.

| Source of heat | Cause | Checks for the test engineer |
| --- | --- | --- |
| Linear regulation | The pass transistor dissipates the voltage drop multiplied by the current. | U2 receives about 5 V. The inputs of U5 and U6 have magnitudes near 15 V. Check the tabs, headroom and local temperatures. |
| Conduction | Resistance turns power into heat at a rate of I²R. A diode dissipates about its forward voltage times its current. | Q1 carries the input current and U1 uses two switches to reduce conduction losses. Check D1, D3, D4, D7 and the connectors for heating. |
| Switching | During each transition the transistor briefly carries current while the voltage across it is high. | Check switching losses, the area of each current loop and ringing. |
| Inductors | Winding resistance heats the copper. Repeated changes in the magnetic field heat the core. | L1 through L4 have ratings of 8 A root mean square (RMS) and 10 A at saturation. Check the peaks and winding temperatures under load. |
| Idle power | The indicators, permanent loads and controllers draw power even with the sockets empty. | Include R45 and R46 in the idle measurement. Record this power separately from efficiency under load. |

#### Heat flow through the board

On Rev 5, heat from U2 flows through its soldered tab into the +3.3 V copper on the board. The copper spreads the heat over a larger area. A finned heat sink inside the case would also warm the air inside. The heat must still escape through the enclosure or its openings. [Appendix E](#p74) gives open-board temperatures under all three loads.

[ST’s LDL1117 data sheet](https://www.st.com/resource/en/datasheet/ldl1117.pdf) lists 120 °C/W from junction to ambient in Table 3. At the [calculated loss of 0.44 W](#p14), that gives a rise of about 53 °C under ST’s conditions. The copper layout and airflow affect the result. The supplier must [test the finished enclosure](#p56) and use the [appropriate thermal parameter](#p64) to estimate junction temperature from a package reading.

> A load profile specifies which tester switches close. Leaving the digital loads off in the Analog profile does not raise the current limits on the other outputs. Loading every output to its individual limit would exceed the power budget.

<a id="p26"></a>

### Troubleshooting the supply

If the +12 V output falls, the +15 V stage that feeds it may have lost voltage. Comparing the two readings helps the test engineer decide where to look next.

| Symptom | How it can happen | What Rev 5 does and what to check |
| --- | --- | --- |
| All outputs pulse together | The converters try to recharge their capacitors together. The source limits current and the bus voltage falls. | Compare TP1 and TP3 with input current. U9 provides hysteresis, U1 and U7 use enable dividers, and U8 and U11 limit the rate of rise. |
| A logic board resets as another load starts | A shared return shifts the ground voltage. A long supply lead adds resistance. | The six ground contacts allow separate returns. Compare the voltage at J2 with the voltage across the supply pins of the IC. |
| Only +12 V or −12 V falls | A dip in the supply feeding the regulator reduces its headroom. | Check how close TP6 and the input at C38 come to zero. The ±15 V stages use precision dividers to maintain headroom. |
| Voltage stays low under load | A warm PTC, connector or bead drops voltage beyond the point where feedback senses it. | Compare voltages on both sides of the part and at the tester posts before and after the switch. Check the load return at P3 even if the meter reference at TST3 looks correct. |
| LEDs glow with SW1 off | Another source feeds a socket or supplies current through a connected circuit. | Disconnect USB and follow the reverse current checks. U11 blocks the usual reverse path on +5 V. The +3.3 V output lacks that switch. |
| Buzzing, heat or current spikes | As an inductor approaches saturation its inductance falls. Current rises more rapidly and losses increase. | Check the current waveform at operating temperature. A DC ammeter can miss peaks even if the calculated margin looks adequate. |
| Incorrect input or bridged pins | Other adapters fit the jack and the sockets allow misalignment. | Verify polarity and alignment before applying power. D1, D2, U10, Q1 and the clamps offer limited protection. Never create an intentional fault with the tester. |

#### How extra capacitance affects startup

A larger capacitor can reduce a brief dip, but the supply has to charge it at startup. Multiply capacitance by the rate of voltage rise to find the charging current. At the nominal U8 rate of 1.018 V/ms, an extra 470 µF draws about 0.48 A. In a second case in inrush.csv, the voltage rises 1.5 times as fast. Charging all the capacitors while supplying a 0.6 A load would take about 1.37 A. That exceeds U8’s typical limit and could prevent startup.

<a id="p27"></a>

### Ripple along the +5 V path

As U1 switches, the current through L1 rises and falls but keeps flowing toward the load. C7 and C8 charge when L1 supplies more current than the load draws and discharge when it supplies less.

![The Rev 5 Digital simulation shows eight cycles in 20 µs. The middle plot uses millivolts and the bottom plot uses microvolts. One millivolt equals 1,000 microvolts.](figures/trace.png)

_The Rev 5 Digital simulation shows eight cycles in 20 µs. The middle plot uses millivolts and the bottom plot uses microvolts. One millivolt equals 1,000 microvolts._

#### Following the ripple to the tester

The middle trace shows +5V_PRE just after L1. The lower trace shows V(TST4) minus V(TST3) on the Rev B tester, beyond FB1, U11 and the plug contact. The ferrite bead and capacitors filter the ripple. From 49.940 to 49.960 ms, the peak-to-peak swing falls from 4.72 mV to 53.4 µV.

#### Checking the time scale

Divide 20 µs by eight cycles to get 2.5 µs per cycle. That agrees with the 400 kHz clock in the U1 model. The [Digital run](#p30) uses a maximum step of 25 ns. [Appendix A](#p61) identifies the samples.

> The same simulation gives 0.107 mV at TST4 over the [full last millisecond](#p37). A longer interval can include higher peaks and lower valleys. Neither value establishes the ripple on hardware.

<a id="p28"></a>

### Shared return impedance

When the tester adds a load on −5 V, the voltage drop in the return can fall even as the supply delivers more power. Current from the negative branch flows through the return in the opposite direction.

![In the Rev 5 Digital simulation, each label marks a switch command on the Rev B tester. Each point gives the average of V(TST10) minus V(TST3) over 10 µs. The switches stay closed.](figures/return-offset.png)

_In the Rev 5 Digital simulation, each label marks a switch command on the Rev B tester. Each point gives the average of V(TST10) minus V(TST3) over 10 µs. The switches stay closed._

#### Where the current flows

TST3 senses supply ground through P2.7. The load current returns through the four contacts of P3 at TST10. The model assigns 20 mΩ to each contact. Four equal resistances in parallel give 5 mΩ.

| Command and added load | Time after startup | Return voltage |
| --- | --- | --- |
| S6 on +3.3 V | 35 ms | +0.746 mV |
| S4 on +5 V | 36 ms | +1.891 mV |
| S7 on −5 V | 37 ms | +0.767 mV |

Each row gives the average from 0.80 to 1.00 ms after the command. With S6 alone, about 149 mA flows through P3. Multiplying 0.149 A by 0.005 Ω gives 0.000745 V, or +0.745 mV, close to the first reading.

#### Why the voltage falls at 37 ms

S4 sends current from +5 V through tester resistor R5 to TST10. S7 draws current from TST10 through R9 toward −5 V. The two currents nearly cancel at P3, but both resistors keep heating.

> A small return voltage alone cannot prove that all four contacts conduct. The supplier checks [P3 continuity with power disconnected](#p46) before applying a load.

<a id="p29"></a>

### Rev 5 • three numerical studies

Three Python calculations examine how Rev 5 responds when power first arrives or briefly fails. Each calculation covers a different part of the circuit.

#### Voltage surge at the input

The calculation starts with Q1 off. It uses a source that rises in 1 µs, a 1.5 µH lead, 0.165 Ω of total series resistance, simplified diodes and an estimate of the capacitance of C52 over several voltage ranges. It advances in 1 ns steps for 500 µs.

| 12 V model case | Peak at TP1 | Peak line current |
| --- | --- | --- |
| Without C64 | 25.23 V | 20.97 A |
| C64 at 100 µF and 0.60 Ω ESR | 11.62 V | 23.37 A |
| Largest sampled values with C64 | 14.22 V | 36.46 A |

The highest voltage and current in the last row occurred in different cases. C64 reduces the voltage overshoot but can increase the peak charging current. Since the model places no limit on source current, those peaks cannot predict what a specific adapter or connector will carry.

#### Charging current through the output switches

The 108 cases in inrush.csv estimate charging current from the capacitance and the rate of voltage rise. Treating C22 through C26 as a single 32.53 µF load gives about 33 mA at U8 before any external load or extra capacitance. The startup sequence of U5 can change that result. At U11 the estimate for C62 and C68 together is about 9.4 mA.

#### Recovery after a brief loss of input voltage

The Rev 5 Python model uses a 3 A source with 680 µF and a 20 ns time step. For each of eight loads it tests three startup rates and six dip durations. In the 72 cases saved in startup-and-dips.csv, the four simulated voltages stayed within 5% of target for the final 5 ms. The largest calculated inductor current was 6.871 A.

> The model omits detailed protection behavior and individual linear regulators. It reports the negative voltages at internal connections. These results cannot establish the seven socket voltages, noise, thermal safety or recovery from every disturbance.

<a id="p30"></a>

### Rev 5 and Rev B together in LTspice

When one tester switch closes, the extra current can affect other outputs through shared components. To show those changes, LTspice calculates the supply and the tester together. Assigning a fixed voltage to every post would hide them.

#### How the model represents the two boards

Each KiCad netlist identifies the pins that connect to one another on a board. The model combines both netlists, including the supply’s four switching converters, two electronic fuses and three linear regulators. The tester has 13 contacts, 11 switches, 19 resistors and 21 test posts. A live post connects directly to a rail. A switched post connects to the resistors on the load side of a switch. If the voltage drops, those resistors draw less current.

The installed LTspice library lacked exact models of the controllers. In the simplified models, a clock starts each pulse. A comparator ends it when the current reaches a threshold, and feedback adjusts the next pulse. [Appendix C](#p65) compares these approximations with models from Texas Instruments (TI) at seven IC positions. That comparison uses the same short test sequence for both versions.

#### Starting each simulation at 27 °C

Each load profile has a separate 50 ms run. It begins with SW1 on, the capacitors on the supply board discharged and all tester switches open. The 12 V adapter feeds a cable with an estimated 0.10 Ω and 1.5 µH, so the voltage at the jack can fall below 12 V. The model assumes 20 mΩ for each plug contact and 30 mΩ for each closed switch.

| Profile | Switch order | Times | Ideal loads |
| --- | --- | --- | --- |
| Base | S6, S4, S7, S3, S9, S1, S10 | 35 to 41 ms | 13.69 W |
| Analog | S3, S9, S1, S10, S2, S11 | 35 to 40 ms | 15.01 W |
| Digital | Base, then S5 and S8 | 35 to 43 ms | 15.63 W |

To check the wiring, separate LTspice runs use ideal voltages. Their power totals agree with the sum of V²/R for the selected branches. The plots on pages 31 to 38 use the model of both boards together.

> The simulation spaces commands 1 ms apart. The bench procedure requires longer waits and different source limits. LTspice also relaxed its numerical tolerances at some switching edges. Page 38 explains how this affects small differences.

<a id="p31"></a>

### Startup timing for all seven outputs

In the simulation, −15 V enters its target range almost 29 ms before +15 V. An amplifier that uses both rails would have only one supply in range during that interval. Most of the delay comes from U8.

![All three runs start without a load. Both panels use the same time scale and show the voltage at each live post relative to TST3, averaged over 20 µs.](figures/start5.png)

_All three runs start without a load. Both panels use the same time scale and show the voltage at each live post relative to TST3, averaged over 20 µs._

The simulated −15 V output enters its ±5% range at about 5.32 ms and stays there until loading begins. The +15 V output takes 34.05 ms because U3 must raise the internal voltage before U8 gradually charges the output. U5 draws from that rising voltage and reaches the +12 V range at 33.21 ms. U2 draws power before U11, so +3.3 V can appear before the external +5 V.

#### Brief polarity reversal during startup

TST7 and TST9 briefly reach +0.39 V and +0.31 V respectively. Capacitors between the rising bus and the negative outputs can pull both voltages above ground before the inverters start regulating. The clamp diodes limit this excursion in the model. The test engineer needs to check it before connecting sensitive loads.

> These runs start with all tester switches open. Starting with the Base load already connected requires a separate bench test because the board must supply current as the outputs rise.

<a id="p32"></a>

### Inrush current at the input

The adapter model limits charging current to 3 A. Yet when the cable connects, nearly 23 A briefly flows through it. This surge, called inrush, draws on energy already stored in the adapter capacitor.

![In the Base run the upper trace averages 50 ns at a time. The lower panel starts 2.5 ms later and uses 5 µs averages. The winding currents flow in separate loops, so their sum differs from the cable current.](figures/inrush5.png)

_In the Base run the upper trace averages 50 ns at a time. The lower panel starts 2.5 ms later and uses 5 µs averages. The winding currents flow in separate loops, so their sum differs from the cable current._

#### The first few microseconds

The adapter’s 680 µF capacitor starts at 12 V. As it charges C52 and C64 through the cable, the current peaks at 22.98 A about 6.23 µs after connection. Cable inductance slows the rise, and resistance in the cable and capacitors damps the pulse. With the tester switches open, TP1 reaches 11.62 V.

#### Inductor current during startup

After Q1 begins conducting, L3 and L4 reach separate peaks of 6.47 A and 7.43 A. These values come from individual simulation samples. Averaging the waveform hides the peaks. The L4 peak approaches the 7.5 A setting in the controller model, and its size and timing depend strongly on the initial conditions.

> Keep SW1 off and the adapter deenergized when connecting J1. C52 and C64 charge even with SW1 off. See [the two startup events](#p76) for the supplier’s checks and the [input path options](#p77) for ways to reduce stress.

<a id="p33"></a>

### The power drawn by each profile

The two largest steps in each plot come from S1 on +15 V and S10 on −15 V. Each switch connects two 100 Ω resistors in parallel, adding about 4.5 W at the labeled voltage.

![The curves show averages over 10 µs. After each step, the capacitors briefly supply energy until input power rises. For an efficiency calculation, use a level section where the stored energy changes very little.](figures/power5.png)

_The curves show averages over 10 µs. After each step, the capacitors briefly supply energy until input power rises. For an efficiency calculation, use a level section where the stored energy changes very little._

| Profile | J1 (V) | J1 (A) | J1 (W) | J2 (W) | Bank (W) | J2 / J1 |
| --- | --- | --- | --- | --- | --- | --- |
| Base | 11.814 | 1.375 | 16.25 | 13.71 | 13.70 | 84.4% |
| Analog | 11.800 | 1.480 | 17.47 | 15.03 | 15.01 | 86.0% |
| Digital | 11.789 | 1.563 | 18.43 | 15.62 | 15.60 | 84.7% |

The table averages instantaneous power from 49 to 50 ms at the jack (J1), the socket (J2) and the load resistors (Bank). On a negative rail, voltage and current both have negative signs, so their product adds positive power to the total. Dividing J2 power by J1 power gives the efficiency for this interval.

Digital draws the most power. Of the 18.43 W entering J1, 15.62 W reaches J2. The supply accounts for the 2.81 W difference. The tester contacts and switches dissipate another 0.023 W before the power reaches the resistors. Switching and magnetic losses in the hardware could lower the efficiency.

<a id="p34"></a>

### All seven outputs under load

Each cell gives the mean voltage at a live post relative to TST3, followed by the magnitude of the load current in milliamps. A zero means the corresponding load switches are open. Both readings cover 49 to 50 ms.

| Rail and post | Base • V / mA | Analog • V / mA | Digital • V / mA |
| --- | --- | --- | --- |
| +15 • TST1 | +15.063 / 301 | +15.043 / 437 | +15.063 / 301 |
| +12 • TST2 | +11.990 / 80 | +11.990 / 80 | +11.990 / 80 |
| +5 • TST4 | +5.045 / 229 | +5.066 / 0 | +5.028 / 423 |
| +3.3 • TST5 | +3.289 / 149 | +3.300 / 0 | +3.289 / 149 |
| −5 • TST7 | −4.952 / 225 | −4.984 / 0 | −4.926 / 415 |
| −12 • TST8 | −11.990 / 80 | −11.990 / 80 | −11.990 / 80 |
| −15 • TST9 | −14.997 / 300 | −14.978 / 436 | −14.997 / 300 |

All 21 averages from 49 to 50 ms lie within the provisional voltage limits. The largest relative error occurs at TST7 under the Digital load, where the magnitude falls short by 0.074 V, about 1.49% of 5 V before rounding. The contact alone accounts for 0.415 A × 0.020 Ω = 8.3 mV between J2 and TST7.

#### Inductor current and load current

![In the Analog run, L2 and L3 carry pulses for their respective 15 V loads and 12 V regulators. The traces use 20 ns averages.](figures/current5.png)

_In the Analog run, L2 and L3 carry pulses for their respective 15 V loads and 12 V regulators. The traces use 20 ns averages._

In the last millisecond L3 reaches about 1.94 A even though TST9 supplies about 436 mA. The winding stores energy during part of each cycle and releases it during another. The capacitors supply the load between pulses.

<a id="p35"></a>

### Response to a sudden change in load

When a switch closes, a capacitor supplies current before the regulator can respond. Resistance contributes to the abrupt voltage change. As the regulator increases its output, the trace curves back toward its starting level.

![Each trace shows the change from the average over the preceding 200 µs. The command occurs at zero and the contacts close about 1 µs later. The plots use 10 µs averages and different vertical scales.](figures/step5.png)

_Each trace shows the change from the average over the preceding 200 µs. The command occurs at zero and the contacts close about 1 µs later. The plots use 10 µs averages and different vertical scales._

| Example | Before | Extreme | Change |
| --- | --- | --- | --- |
| Base • S10 at 41 ms | −15.033 V | −14.898 V | +135 mV |
| Analog • S2 at 39 ms | +15.062 V | +15.026 V | −36 mV |
| Digital • S8 at 43 ms | −4.952 V | −4.903 V | +49 mV |

The largest change in 22 switch closures came 218 µs after the command to close S10 in Base. The −15 V output moved from −15.033 V to −14.898 V. That change of +135 mV is a sag of about 0.90% because the voltage moved toward zero. The table uses individual samples from the first 0.99 ms. Averaging those samples can hide the peak in the plot.

<a id="p36"></a>

### Interaction between supply rails

Closing S9 connects 150 Ω across −12 V. U6 supplies the extra 80 mA from the raw −15 V rail, so the voltage at TST9 changes even though S10 and S11 remain open.

![In the Base run at 39 ms, each curve shows the change from its own average over the previous 200 µs. Each point averages 10 µs. A positive change brings a negative voltage closer to ground.](figures/cross5.png)

_In the Base run at 39 ms, each curve shows the change from its own average over the previous 200 µs. Each point averages 10 µs. A positive change brings a negative voltage closer to ground._

#### Comparing the two negative outputs

The −12 V output at TST8 changes by +9.6 mV, while TST9 moves by as much as +55.8 mV. U6 adjusts its transistor to keep most of the disturbance off the −12 V output. A circuit connected directly to −15 V experiences the larger change.

| Profile and switch | Loaded rail | Other rail | Change on other rail |
| --- | --- | --- | --- |
| Base • S3 | +12 V | +15 V | −24.3 mV |
| Base • S9 | −12 V | −15 V | +55.8 mV |
| Analog • S9 | −12 V | −15 V | +56.1 mV |
| Digital • S4 | +5 V | −5 V | −1.1 mV |

For each switch command, the last column gives the largest change on the other rail over the next 0.99 ms. The sign tells you which way the voltage moved. A previous load change may still be affecting the reading.

> From 34.5 to 49 ms, all seven posts stayed within ±5% in all three runs. The smallest input magnitudes were 14.71 V at TP6 for U5 and 14.94 V on the raw negative rail for U6. Both exceeded 14.5 V. TP6 was still rising at the start of this interval.

<a id="p37"></a>

### Ripple under the three loads

To see a fraction of a millivolt of ripple on a 15 V output, subtract the average voltage and expand the time scale until you can distinguish successive switching cycles.

![The plot shows TST9 relative to TST3 from 49.940 to 49.980 ms after subtracting each run’s mean. The 20 ns averages show about 19 cycles in 40 µs, consistent with the 484 kHz clock in the U4 model.](figures/ripple5.png)

_The plot shows TST9 relative to TST3 from 49.940 to 49.980 ms after subtracting each run’s mean. The 20 ns averages show about 19 cycles in 40 µs, consistent with the 484 kHz clock in the U4 model._

| Peak to peak | +15 V | +5 V | −5 V | −15 V |
| --- | --- | --- | --- | --- |
| Base • mV | 0.061 | 0.099 | 0.114 | 0.174 |
| Analog • mV | 0.072 | 0.372 | 0.282 | 0.196 |
| Digital • mV | 0.062 | 0.107 | 0.145 | 0.177 |

The plot covers 40 µs. The table covers the full last millisecond and gives the highest voltage minus the lowest at each live post. In Analog, both 5 V outputs show ripple even with their tester switches open.

> The linear regulator models omit internal noise and how well each device rejects disturbances at different frequencies, so they predict almost no ripple on +3.3 V and ±12 V. The other models omit coupling through the board and noise picked up by a probe. The test engineer uses the specified pads, a ground spring and a 20 MHz bandwidth for acceptance measurements.

<a id="p38"></a>

### Limitations of the LTspice model

Ceramic capacitors can lose capacitance under DC voltage. To see how much this affects the predictions, a second Digital run uses half the marked capacitance for the larger ceramics.

![Both traces show how far TST4 moves from its own average over 40 µs. The orange trace assumes that C11 and the larger ceramic capacitors lose half their capacitance. The actual loss requires measurement.](figures/bias5.png)

_Both traces show how far TST4 moves from its own average over 40 µs. The orange trace assumes that C11 and the larger ceramic capacitors lose half their capacitance. The actual loss requires measurement._

The two runs differ by only 0.033 mV in their average +5 V readings. The ripple over the full interval rises from 0.107 to 3.14 mV because changing the capacitance shifts the frequencies the filter suppresses most effectively. A meter that displays the average would miss that change.

#### Numerical accuracy and switching peaks

LTspice 26.2.1 used a numerical method called Gear integration to calculate the circuit in small time steps. Near some switching edges the solver accepted a step with less precision than requested. It relaxed its tolerance 5,505 times in Base, 4,885 in Analog and 5,419 in Digital. All three runs reached 50 ms, but the sharpest peaks remain uncertain.

Reducing the maximum step from 25 to 12.5 ns in Digital changed input power by less than 0.001 W. Three more runs began with charged capacitors, used gentler switching edges and applied trapezoidal integration. The solver relaxed its tolerances 29 times in Base, 23 in Analog and 26 in Digital. J2 power agreed within 0.01 W, while J1 power rose by 0.09 to 0.12 W. These runs check operation under load only.

#### Repeating the LTspice comparison

In [the simulation directory](../simulation/ltspice), keep the include files beside base.cir, analog.cir and digital.cir. Run one file and plot V(tst9,tst3) with V(tst20,tst10) to see when S10 closes. The LTspice error log gives the averages. You can compare profiles.csv, rails.csv and events.csv with the waveform samples before the supplier checks the predictions on hardware. The [Digital load comparison](#p68) shows how the controller model affects the −5 V output.

<a id="p39"></a>

### Options for improving the design

A linear regulator can reduce ripple at an amplifier’s supply pins, but it also releases heat. Before changing the board, the test engineer needs to trace the noise to its source. Each proposed change requires a design review and further testing.

#### Connector design and fault protection

A keyed connector would help prevent a plug from slipping one position out of alignment. A separate return beside each power contact and a labeled breadboard adapter would simplify wiring. Individual current limits, reverse current protection and coordinated shutdown could keep a powered circuit from driving an unpowered chip through its signal pins. Each added series device drops some voltage and must suit the polarity of its rail.

#### Reducing noise in analog circuits

The LT3045 could filter the positive 15 V output and the LT3094 the negative one. Both are 500 mA linear regulators. To give them enough headroom, the converters would have to produce voltages farther from zero. The designer would also need to check the combined loads on each converter.

Dropping an extra 2 V at 0.4 A adds 0.8 W per rail, or 1.6 W inside the enclosure. To compare designs fairly, the engineer measures noise at the amplifier input and the temperature of the hottest junction at the same output power. Synchronizing the converters, moving the return planes closer or shrinking the switching loops might reduce noise with less heat.

#### Cooling the Rev 5 supply

A controller and MOSFET acting as an ideal diode could reduce the loss in D1. At 2 A a 25 mΩ path dissipates 0.10 W, compared with 0.80 W for a diode dropping 0.4 V. The replacement must tolerate cable surges, reversed polarity and startup. The [temperature map](#p74) places the hottest board area near D1, so [compare the input path options](#p77).

For a vented prototype, the enclosure supplier should machine inlet vents low on the case and outlet vents near the lid. The vents must prevent fingers and loose wires from reaching live parts. The supplier should compare both designs under Base, Analog and Digital loads with the same feet and orientation.

Defer finned heat sinks until the supplier [tests both the open board and the enclosed supply](#p56). If needed, the supplier must supply and install the heat sink, insulation and mounting hardware, then repeat the tests. Never join the [tabs of U5 and U6](#p20) with bare metal.

#### Test equipment and calibration

A programmable load lets the engineer repeat the same change in current on several channels. Isolated control, calibrated resistors for measuring current and separate voltage sensing leads add cost, as do wiring, calibration and test time. A timed source can interrupt power for a known interval. A thermal chamber lets the engineer vary the air temperature. Conducted emissions tests check how much noise travels along the leads.

> For a teaching lab, start with safe connections and measurements the instructor can repeat. Before paying for quieter regulators, compare the noise at the supply, along the wiring and at the sensor.

## Chapter 4 • The passive tester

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

## Chapter 5 • Systematic verification

<a id="p45"></a>

### Test sequence and stop conditions

The following steps are for the supplier’s test engineer or a qualified instructor at an equipped bench. As a student, you can use the circuit diagrams to predict the readings in the tables, then compare your predictions with the engineer’s results.

#### Equipment for the test engineer

For startup, use an isolated 12 V bench supply capable of 3 A with adjustable current limiting and monitors for voltage and current. The reverse current test needs a second isolated source with a verified 10 mA limit.

The bench also needs insulating supports, the guarded tester with verified masks, a handheld DMM, secure insulated probes and insulated temperature sensors. Use an oscilloscope with a 20 MHz bandwidth limit and short ground springs. Measurements between two points that can both differ from earth potential require suitably rated differential equipment.

| Stage | What to check | Reason for the order |
| --- | --- | --- |
| Power disconnected | Check each branch and contact. | A wiring error could damage a board as soon as power reaches it. |
| Supply alone | Check protection at low energy and verify startup. | This isolates faults on the supply from problems with the tester return. |
| Tester connected | Check polarity and references at idle. | These readings give a baseline for each load test. |
| Individual and combined loads | Identify which load changes a voltage. | The engineer can distinguish contact losses and shared regulation from an overload. |
| Waveforms and heat | Check for brief disturbances and slow drift. | A DC meter alone can miss both. |

#### Shutdown and discharge before any change in wiring

Before moving any clip, mask, wire or plug, turn off every tester switch and supply switch SW1. Unplug J1 and remove all other sources, including USB. With the meter on DC volts, check TP1 against TP2, TP3 against TP4 and every rail against output ground. Wait until the magnitude of every voltage falls below 0.5 V and the load bank cools. Never short a capacitor to discharge it.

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

Leave the tester disconnected and orient the supply as shown, with the jack on the left. Verify the ground connections before applying power.

![Below the switch, TP2 is the small gold pad on the left and TP1 is on the right. Keep the probe on the marked pad and clear of nearby leads and tabs.](../../rev5_tester_revB/renders/rev5-meter-points.png)

_Below the switch, TP2 is the small gold pad on the left and TP1 is on the right. Keep the probe on the marked pad and clear of nearby leads and tabs._

| Red / black | What it measures | Interpretation |
| --- | --- | --- |
| TP1 / TP2 | After D1 | Live while plugged in, even with SW1 off |
| TP3 / TP4 | Filtered bus | Power available to all four converters |
| TP5 / TP4 | +15V_PRE | Boost output before U8 |
| TP6 / TP4 | +15V_SW | After U8, feeding U5 and FB2 |
| C38.2 / TP4 | −15V_PRE | U6 input at the upper pad of C38 |

#### Resistance checks before startup

After verifying discharge, inspect polarity, solder joints and clearances. Measure from TP4 to each J3 contact, J2.4, J2.7 and TP2. Readings should be near the lead resistance and below 1 Ω. The path to TP2 runs through L5.

Check for shorts across J1, between TP1 and TP2, between TP3 and TP4 and from each output to GND. Use the red lead on a positive output and the black lead on a negative output to keep the clamp diodes from conducting. Capacitors can make readings drift. Investigate any persistent low resistance before applying power.

<a id="p48"></a>

### 3   Reverse current and initial startup

With J1 unplugged, an external source at the +5 V socket (J2.6) could feed power back into the board. First check how well U11 blocks that path. Then check normal startup from J1 with no external loads.

#### Reverse current through the +5 V socket

Keep J1 and the tester disconnected and start with SW1 off. Use only an isolated bench channel set to zero volts with a verified 10 mA limit. Never use a computer as the source. Secure probes on the small pads with power disconnected. Follow the [shutdown procedure](#p45) before moving a clip. Connect the source return to J3 and its positive lead to J2.6.

Raise the voltage slowly to 5.00 V. After five seconds, measure R51 pad 1, C11 pad 1, TP3 and TP5 relative to TP4. Each steady reading should stay below 0.10 V. If stable, repeat at 5.25 V, then repeat both levels with SW1 on. Record peaks separately. LED5 can light and C62 and C68 can charge, so the source current includes more than U11 leakage.

Stop if limiting persists, another rail rises or a converter starts. Return the source to zero, disconnect it and verify discharge. If the isolated source with the required limit is unavailable, mark the test NOT RUN.

#### First startup without the tester

| Action | Expected observation |
| --- | --- |
| Check the loose plug | With the red lead on the center contact and the black lead on the sleeve, verify +12.00 V. Disable the source before connecting it and set the initial limit to 0.30 A. |
| J1 powered, SW1 off | TP1 relative to TP2 should read roughly 11.6 to 12 V after the drop across D1. Expect TP3 relative to TP4 to stay low, probably below 1 V. |
| SW1 on | Expect about 11.5 to 12 V at TP3, +14.8 to +15.5 V at TP5 and nearly the same voltage at TP6 as at TP5. After settling, all seven green LEDs should light and the red LED should stay dark. |
| Inspect every output | With the black lead at J3, record every J2 voltage and compare it with the [pin table](#p5). Monitor current and temperatures for five minutes. Capture the first 500 ms if the equipment allows. |

> Do not raise the current limit to force a stalled supply to start. Limiting can cause repeated restarts. Disconnect power and check for shorts, reversed parts or an unstable source. Identify the cause before continuing.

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

Set the source to 12.00 V with a 2.50 A limit. That setting corresponds to 30 W, so keep measured input strictly below 30 W with room for meter error. Add one load at a time and wait for current to settle without limiting. After five minutes at the full profile, record every output, including unused ones, and TST10 relative to TST3. Investigate any return voltage above about 20 mV in magnitude.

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

![The sockets face right in this top view. Red marks indicate probe tips and black marks indicate local output ground. Verify each pad against the board layout before connecting a probe.](../../rev5_tester_revB/renders/rev5-scope-points.png)

_The sockets face right in this top view. Red marks indicate probe tips and black marks indicate local output ground. Verify each pad against the board layout before connecting a probe._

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

With power disconnected and the board discharged, secure the probe for channel 1 (CH1) at TP3 and the probe for channel 2 (CH2) at the selected live post. Reference both to verified output ground. Use DC coupling, 5 V/div and 100 ms/div. Trigger as TP3 rises through 5 V and retain about a fifth of the screen before the trigger. Check each of the seven outputs separately, first unloaded and then with Base selected under the [combined load limits](#p51). Monitor input power throughout.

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

Begin with cool boards in still air. Record all temperatures in °C and keep heat from the tester away from the supply. Log the ambient temperature and every output voltage and current. Use insulated sensors on the jack, contacts, Q1, D1 and other rectifiers, inductors, PTCs, capacitors, beads, ICs, support bars, switches and guard. Include the case underside, lid and walls. Repeat the ripple measurements while warm.

Set ________   Case __________   Adapter and cable ______________   Board ________

| Minutes | Air | D1 | U2 | U5 | U6 | U8 | U11 | J1 | Lid | Underside | Hottest |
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

## Chapter 6 • Operational amplifier circuits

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

## Appendix A • Project references

<a id="p61"></a>

### Design files and simulations

To trace the +5 V supply, find U1 on the schematic and follow the path through L1, FB1 and U11 to J2.6. The test engineer can check the LTspice prediction by measuring the voltage at J2.6 relative to ground under the same load.

#### Board drawings and assembly files

Appendix D contains the assembly drawing and both KiCad schematics at their original sizes. The Markdown edition links to the same drawings. The folder names in the table start at the root of the project.

| Location | Use |
| --- | --- |
| rev5/kicad and rev5/jlcpcb | These folders contain the schematic, PCB layout, footprints and assembly files. The count of 163 parts excludes hardware and unused pads. |
| rev5/renders | The drawing in assembly-top.svg shows where each part goes. The board views and 3D models in STEP format show how the parts fit together. |
| rev5_tester_revB/kicad | The schematic shows how P2, P3, the switches and the test posts connect to the resistors. LOAD1 through LOAD11 label the switched nodes. TRIM16 through TRIM19 join resistors in series. |
| rev5_tester_revB/mechanical | The mechanical drawings in DXF format specify the supports, guard and switch masks. The supplier must match all three masks to the verified ON direction. |

#### Simulation files and load tables

The plots on [page 27](#p27) and [page 28](#p28) use [digital.cir](../simulation/ltspice/digital.cir) with supply.inc and tester.inc. The [switching samples](figures/ltspice-window.csv) cover 49.940 to 49.960 ms of digital.raw. Plot I(L1), V(p5) and V(tst4,tst3). Subtract 5.065 V and 5.028 V from the two voltages, respectively, to match the axes.

For the return plot, use the tst10 column in [digital-staircase.csv](../simulation/ltspice/digital-staircase.csv). Multiply volts by 1,000 for millivolts. TST3 stays at 0 V in the model. Each time marks the center of a 10 µs interval.

The [LTspice folder](../simulation/ltspice) contains the models of both boards, results and waveforms. Its [manufacturer folder](../simulation/ltspice/manufacturer) contains the comparison in Appendix C. The other Rev 5 studies and their CSV files are in rev5/simulation. For the tester, rev5_tester_revB/verification contains load-sets.csv and three tables covering all switch combinations. In each state number, bit zero represents S1 and bit ten represents S11. A bit set to one means the switch is closed.

<a id="p62"></a>

### Component index

Start with the board name. R1 and R2 on the supply set U1’s feedback ratio. R1 and R2 on the tester form the parallel load that S1 connects to +15 V.

| Rev 5 circuit | References |
| --- | --- |
| Input and detection | J1, SW1, F1, D1, D2, D14, Q1, Q2, U9, U10, R20, R21, R34 through R40, C52, C61, C64, TP1 and TP2 |
| Filter and bus | L5, L6, C1, C53, C54, TP3 and TP4 |
| +5 V buck | U1, L1, R1, R2, R41, R42, C2 through C8 |
| +3.3 V regulator | U2, C11 through C13, C63 |
| +5 V socket | FB1, U11, R47 through R51, C9, C10, C62, C67, C68, D13 |
| +15 V boost | U3, L2, D3, R3 through R6, C14 through C21, C56, TP5 |
| +15 V switch and +12 V regulator | U8, FB2, U5, R15 through R19, R45, C22 through C26, C55, TP6 |
| −15 V and −12 V | U4, L3, D4, FB3, F3, U6, R7 through R10, R46, C27 through C40, C65 |
| −5 V | U7, L4, D7, FB4, F4, R11 through R14, R43, R44, C41 through C51, C66 |
| Clamps and indicators | D5, D6, D8 through D12, LED1 through LED8, R26 through R33 |
| Connectors, holes and unused pads | J2, J3 and H1 through H4. The design leaves the pads for SH1 through SH8, R22 through R25 and C57 through C60 empty. |

#### Rev B tester

| Function | References |
| --- | --- |
| Plugs and posts | P2 and P3, live TST1, TST2, TST4, TST5, TST7 to TST9 and black TST3, TST6, TST10 |
| Loads | S1 through S11 connect to TST11 through TST21. R1 through R15 sit above the board, while R16 through R19 mount directly on its surface. |
| Support system | The feet use H1 to H4, the mask uses H5 to H7 and the guard uses H2, H4, H8 and H9. H10 to H13 hold the resistor supports. |

## Appendix B • Data sheets and tutorials

<a id="p63"></a>

### Power conversion and protection

Start with the pin table and application diagram for the part you want to check. Compare your circuit’s voltages, currents and temperatures with the manufacturer’s test conditions. Use the recommended operating conditions for design. An absolute maximum marks the limit beyond which damage may occur.

#### Converter design

[Texas Instruments (TI) • Buck converter calculations](https://www.ti.com/lit/an/slva477c/slva477c.pdf) and [boost converter calculations](https://www.ti.com/lit/an/slva372d/slva372d.pdf) show how to calculate duty cycle and peak current for L1 and L2.

[TI • Using a buck regulator to produce a negative voltage](https://www.ti.com/lit/an/slva317b/slva317b.pdf) explains why the ground pins of U4 and U7 operate below board ground and how that affects duty cycle and voltage stress.

[Analog Devices • AN88](https://www.analog.com/media/en/technical-documentation/application-notes/an88f.pdf) explains how a cable and a ceramic input capacitor can produce a damaging surge and how to damp it.

#### Component data sheets

[Alpha & Omega • AO4421](https://www.aosmd.com/sites/default/files/res/datasheets/AO4421.pdf) lists the voltage and pulse limits for Q1. [TI • ATL431](https://www.ti.com/lit/ds/symlink/atl431.pdf) describes how the REF, anode and cathode connections control U9 and U10.

[TI • TPS54302](https://www.ti.com/lit/ds/symlink/tps54302.pdf) covers the 400 kHz clock in U1, its response to light loads and its feedback reference. [TI • TPS55340](https://www.ti.com/lit/ds/symlink/tps55340.pdf) explains the diode, timing, compensation and startup circuit for U3.

[TI • TPS54560](https://www.ti.com/lit/ds/symlink/tps54560.pdf) lists the pins, internal enable bias and 0.8 V reference for U4 and U7. The inverting application note above explains how the connections differ in this supply.

[TI • TPS25921A](https://www.ti.com/lit/gpn/TPS25921A) describes the ENUV and OVP thresholds, fault reporting and rise time for U8. For reverse current protection, current limiting and timing in U11, see the 470A variant in the RPW package in [TI • TPS25947 family](https://www.ti.com/lit/ds/symlink/tps25947.pdf).

[STMicroelectronics (ST) • LDL1117](https://www.st.com/resource/en/datasheet/ldl1117.pdf), [ST • L78M](https://www.st.com/resource/en/datasheet/l78m.pdf) and [onsemi • MC79M00](https://www.onsemi.com/pdf/datasheet/mc79m00-d.pdf) specify the pin connections, bypass capacitors and test conditions for the linear regulators. Check the electrical connection of each tab before choosing a heat sink.

<a id="p64"></a>

### Measurement and further study

#### Measuring voltage and temperature

[Fluke • DC voltage with a digital multimeter](https://www.fluke.com/en-us/learn/blog/digital-multimeters/how-to-measure-dc-voltage-with-a-digital-multimeter) describes the COM and V inputs. [Tektronix • Floating measurements and operator protection](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection) explains how a probe ground can introduce a new current path.

[Analog Devices • UG-439, page 4](https://www.analog.com/media/en/technical-documentation/user-guides/ug-439.pdf#page=4) shows how to keep the probe connection short. For grounding and decoupling, see [MT-031](https://www.analog.com/media/en/training-seminars/tutorials/MT-031.pdf) and [MT-101](https://www.analog.com/media/en/training-seminars/tutorials/MT-101.pdf) respectively.

[TI • Semiconductor and IC Package Thermal Metrics](https://www.ti.com/lit/an/spra953d/spra953d.pdf) explains which thermal parameter to use when estimating junction temperature from a reading on top of the package.

#### Amplifier design and simulation

[TI • Handbook of Operational Amplifier Applications](https://www.ti.com/lit/an/sboa092b/sboa092b.pdf) explains how feedback sets gain. The data sheets for [LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf), [TL072](https://www.ti.com/lit/ds/symlink/tl072.pdf) and [LM741](https://www.ti.com/lit/ds/symlink/lm741.pdf) give the package drawings and operating ranges for the three examples.

[Analog Devices • LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) includes software and tutorials. In the return experiment, compare the voltage across the load with the voltage relative to simulator ground.

#### Other power supplies and regulators

[Sunhayato • SRX-42PS](https://shop.sunhayato.co.jp/products/srx-42ps) specifies which outputs the switch selects. [Digilent • Analog Discovery Studio](https://files.digilent.com/datasheets/Analog-Discovery-Studio-Datasheet.pdf#page=2) distinguishes the fixed supplies from the programmable ones. [Analog Devices • MAXREFDES1316](https://www.analog.com/media/en/reference-design-documentation/reference-designs/maxrefdes1316.pdf) describes a breadboard supply that draws power from USB.

[Analog Devices • LT3045](https://www.analog.com/en/products/lt3045.html) and [LT3094](https://www.analog.com/en/products/lt3094.html) give the noise, dropout, capacitance and cooling requirements for a pair of linear regulators that could filter the positive and negative outputs.

> Follow the +12 V branch from tester resistor R4 through S3, P2.8 and J2.8 to U5, U8 and U3 on the supply. Now trace the −12 V branch from tester resistor R12 through S9, P2.2 and J2.2 to U6 and U4. Only the positive branch passes through an electronic fuse. Both draw power before the external ±15 V socket contacts.

## Appendix C • TI model comparison

<a id="p65"></a>

### Manufacturer models and their limits

The 50 ms runs in [Chapter 3](#p30) use simplified controllers. To see how the choice of model affects the results, we ran each load profile twice for 1.2 ms with identical switch timing. One run kept the simplified models. The other used Texas Instruments (TI) models at seven IC positions.

#### Which components use TI models

A transient model describes how a circuit responds over time. Five TI libraries cover all four switching converters, one electronic fuse and two voltage references. The schematic and board layout agree on all 74 IC pin connections, including the exposed pads. The Rev B tester has no ICs. Both simulations use all 19 tester resistors.

| Position | Part family | Model used |
| --- | --- | --- |
| U1 | TPS54302 | [SLVMBL9](https://www.ti.com/lit/zip/SLVMBL9) • synchronous buck, including both switches |
| U3 | TPS55340 | [SLVMD92](https://www.ti.com/lit/zip/SLVMD92) • boost converter with external D3 |
| U4, U7 | TPS54560 | [SLVMCU1](https://www.ti.com/lit/zip/SLVMCU1) • two copies with local references |
| U8 | TPS25921A | [SLVMAE6](https://www.ti.com/lit/zip/SLVMAE6) • eFuse, timing and current limit |
| U9, U10 | ATL431A | [SLVMBJ2](https://www.ti.com/lit/zip/SLVMBJ2) • two precision shunt references |
| U11 | TPS259470A | TI encrypts the [family model](https://www.ti.com/lit/zip/SLVMDJ6) for Cadence PSpice, so this study keeps the original approximation. |
| U2, U5, U6 | LDL1117, L78M12, MC79M12 | We found no suitable public transient models at ST or onsemi, so both runs use the same simplified linear regulators. |

#### Ground connections for the inverters

The TPS54560 model connects its ground pin to simulator zero through 0.001 Ω. On this board that pin belongs on a negative rail. A direct connection would nearly short the rail to zero. The interface converts each board voltage to a voltage relative to the chip’s own return. It then draws the current calculated by the model between the corresponding board pin and that return.

For example, the bus at U4 is near +11 V while its return is near −15 V. The chip sees 26 V across its input. At 0.1 A the input power is 2.6 W whether you calculate it from the board voltages or from the voltage across the chip.

> TI supplies these files for PSpice and has not independently validated the adaptations for LTspice. The [model directory](../simulation/ltspice/manufacturer) explains how to download and verify the files, adapt them and check the pin connections.

<a id="p66"></a>

### Startup of the board and the U8 eFuse

The first simulation begins with the Rev 5 board discharged. A second simulation tests U8 alone with an input voltage that rises at a known rate.

![The upper panel shows the board with all tester switches open, using 5 µs averages. The lower panel shows U8 alone on a different time scale, using 25 µs averages.](figures/ti-start.png)

_The upper panel shows the board with all tester switches open, using 5 µs averages. The lower panel shows U8 alone on a different time scale, using 25 µs averages._

#### Startup with all loads disconnected

At 5 ms the bus reaches 10.4 V and TST9 reads −6.91 V. The +15 V output remains at zero because U8 needs a higher input before it conducts. Two earlier runs stalled near 3.43 ms and 4.04 ms when LTspice could no longer find a solution. The adapted model reached 5 ms as planned, too soon to tell when the outputs settle.

#### Rise time through U8 at TP6

In the separate timing test, TP5 rises to 15.117 V in 1 ms. U8 drives a 39 Ω resistor and a 22 µF capacitor. The divider, current setting and C55 use the Rev 5 values. As the timing capacitor charges, TP6 passes 10% of the final input voltage at 5.03 ms and 90% at 16.99 ms. Subtracting the two times gives about 12 ms for the middle 80% of the rise.

> Only the timing test uses 39 Ω. The three load profiles use the complete Rev B tester and start with charged capacitors, so they cannot establish startup time on the assembled board.

<a id="p67"></a>

### Power at the input, socket and load bank

At 27 °C both models start with charged capacitors and zero current in the inductors. The first switch command comes at 0.200 ms. The rest follow every 25 µs, so the supply may still be responding to one load when the next arrives.

![The TI curves use 1 µs averages. The output capacitors supply current before power at the jack rises. The table compares the simplified models (Ref) and TI models from 1.000 to 1.200 ms. Bank power covers the resistors alone.](figures/ti-watts.png)

_The TI curves use 1 µs averages. The output capacitors supply current before power at the jack rises. The table compares the simplified models (Ref) and TI models from 1.000 to 1.200 ms. Bank power covers the resistors alone._

| Profile | TI J1 (V) | TI J1 (A) | Ref J1 (W) | TI J1 (W) | Ref J2 (W) | TI J2 (W) | TI bank (W) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Base | 11.796 | 1.511 | 17.21 | 17.82 | 13.65 | 13.64 | 13.62 |
| Analog | 11.783 | 1.611 | 18.44 | 18.99 | 14.94 | 14.91 | 14.89 |
| Digital | 11.770 | 1.706 | 19.43 | 20.08 | 15.56 | 15.55 | 15.53 |

Analog puts the largest loads on the two 15 V outputs. The two models differ by about 0.03 W at J2. For the TI run, use the extra digits in the manufacturer folder’s profiles.csv. Subtracting bank power from socket power gives 14.90884 W − 14.89419 W = 0.01465 W, about 15 mW in the contacts and switches.

> In Analog, average input power fell 73 mW between the two halves of the final interval. The capacitors and inductors were still exchanging energy, so the power ratio cannot establish efficiency in steady operation. The 50 ms runs in [Chapter 3](#p30) use different timing.

<a id="p68"></a>

### The −5 V dip under the Digital load

In both Digital runs, S5 receives its command at 0.375 ms and S8 at 0.400 ms. Each switch closes about 1 µs later. S5 adds a load to +5 V and S8 adds one to −5 V while both outputs are still responding to earlier switches.

![The voltages at the live posts use TST3 as the reference. Each point averages 1 µs. An upward movement in the lower panel means the negative voltage is approaching zero.](figures/ti-step.png)

_The voltages at the live posts use TST3 as the reference. Each point averages 1 µs. An upward movement in the lower panel means the negative voltage is approaching zero._

#### Margin at the negative output

The TI model predicts −4.819 V near 0.509 ms. The simplified model predicts −4.868 V near 0.471 ms, about 50 mV farther from zero. The provisional limit of −4.75 V allows the voltage to move 0.250 V toward zero from −5 V. The TI peak is 0.181 V closer to zero than nominal. The remaining margin is 0.250 V − 0.181 V = 0.069 V, or 69 mV.

Reducing the maximum time step from 25 to 12.5 ns changes the TI peak by less than 0.4 mV. The supplier still needs to check the dip on hardware because this comparison leaves component tolerances and fuse temperature unchanged.

> With only 25 µs between commands, responses overlap. The 2% shift criterion applies once the voltage settles. The supplier should record the voltage before the change, the peak and the settled value separately.

<a id="p69"></a>

### Rail voltages and inductor currents

The table gives the mean voltage at each live post relative to TST3 from 1.000 to 1.200 ms in the TI runs. For example, TST7 comes closest to zero under the Digital load.

| Live post | Base (V) | Analog (V) | Digital (V) |
| --- | --- | --- | --- |
| TST1  •  +15 V | +15.037 | +15.015 | +15.035 |
| TST2  •  +12 V | +11.990 | +11.990 | +11.990 |
| TST4  •  +5 V | +5.073 | +5.101 | +5.056 |
| TST5  •  +3.3 V | +3.289 | +3.300 | +3.289 |
| TST7  •  −5 V | −4.945 | −5.039 | −4.918 |
| TST8  •  −12 V | −11.990 | −11.990 | −11.990 |
| TST9  •  −15 V | −14.884 | −14.870 | −14.883 |

![In the Analog run, both models use the same 10 µH inductors. L2 supplies the boost converter and L3 supplies the −15 V inverter. Each point averages 20 ns of winding current.](figures/ti-coils.png)

_In the Analog run, both models use the same 10 µH inductors. L2 supplies the boost converter and L3 supplies the −15 V inverter. Each point averages 20 ns of winding current._

All seven posts stay within the provisional ±5% limits during loading in the TI simulations. In Analog, L3 reaches 2.11 A while the −15 V load draws about 0.43 A. The inverter also supplies U6 and delivers energy to both loads during only part of each cycle.

> LTspice relaxed its numerical tolerance once in Analog and never in Base or Digital. All three runs produced warnings about steep diode curves. LTspice assumed 0 V for the unspecified VSENSE value in U8. The supplier needs to verify the predicted peaks on hardware before drawing conclusions about the limits.

<a id="p70"></a>

### How to distinguish drift from ripple

A slow drift in voltage can make the ripple look larger than it is. The upper trace follows TST9 as it settles. The lower trace expands the last 40 µs so you can see individual switching cycles.

![Both panels show TST9 relative to TST3 under the Digital load, with −14.90 V subtracted. The top panel averages 1 µs per point. The lower panel expands the last 40 µs using 20 ns averages.](figures/ti-drift.png)

_Both panels show TST9 relative to TST3 under the Digital load, with −14.90 V subtracted. The top panel averages 1 µs per point. The lower panel expands the last 40 µs using 20 ns averages._

#### Voltage drift in the last 200 µs

From 1.000 to 1.200 ms, the highest and lowest values differ by 32.48 mV. The average for the second 100 µs is 16.41 mV more negative than for the first 100 µs. The voltage is still returning toward its target, so attributing the full 32.48 mV to switching would overstate the ripple.

#### Why the input power differs

Across all three profiles, the models agree on socket power to within 0.028 W using the unrounded [power data](#p67). At the jack, the TI models draw 0.54 to 0.65 W more. Some of the input power heats the parts and some changes the energy stored in the circuit. A longer run would help separate those effects.

> Follow the instructions in the [model directory](../simulation/ltspice/manufacturer) to prepare the TI libraries. Run ti-digital.cir and ref-digital.cir in LTspice and compare V(tst9,tst3) over the same interval. The three simplified linear regulators cannot predict how much ripple the actual devices reject on +3.3 V or ±12 V.

## Appendix D • Assembly and schematics

<a id="p71"></a>

### Rev 5 assembly locator

[Rev 5 assembly locator](../renders/assembly-top.svg)

<a id="p72"></a>

### Rev 5 supply schematic

[Rev 5 supply schematic](../12v-3a-to-8rail-rev5-schematic.pdf)

<a id="p73"></a>

### Rev B tester schematic

[Rev B tester schematic](../../rev5_tester_revB/kicad/rev5-load-tester-revB-schematic.pdf)

## Appendix E • Rev 5 thermal estimates

<a id="p74"></a>

### Rev 5 temperatures in open air

Under the Digital load, the model puts the hottest area near input diode D1. The board averages about 43 °C and peaks near 62 °C in still air at 25 °C. The adapter and Rev B tester sit far enough away to keep their heat off the supply.

![The map shows calculated board temperatures from the component side. The circle marks the hottest area near D1.](figures/thermal-digital.png)

_The map shows calculated board temperatures from the component side. The circle marks the hottest area near D1._

#### Estimates after temperatures stabilize

| Quantity | Base | Analog | Digital |
| --- | ---: | ---: | ---: |
| Power lost on the supply | 2.53 W | 2.44 W | 2.81 W |
| Average board temperature | 41 °C | 41 °C | 43 °C |
| Hottest area on the board | 57 °C | 60 °C | 62 °C |

The Base and Analog loads give the same rounded average temperature. The peak under the Analog load is 3 °C higher. A single reading near the center of the board can miss a hotter component.

> These [estimates](#p75) cannot establish a continuous rating. The silicon inside a component can run hotter than the board beneath it.

<a id="p75"></a>

### How much heat the board releases

Some of the power entering J1 heats the supply. The rest leaves through J2 and heats the leads and the tester. Subtract the output power from the input power to estimate the heat that the supply must release.

#### Power under the three test loads

The Rev 5 LTspice runs base.cir, analog.cir and digital.cir use a circuit temperature of 27 °C. The thermal calculation uses [average power](../simulation/ltspice/profiles.csv) from 49 to 50 ms and assumes the losses persist under a steady load.

| Power | Base | Analog | Digital |
| --- | ---: | ---: | ---: |
| Input at J1 | 16.245 W | 17.467 W | 18.432 W |
| Output at J2 | 13.713 W | 15.027 W | 15.619 W |
| Loss on the supply | 2.532 W | 2.441 W | 2.812 W |

For the Digital load, 18.4319 W at J1 minus 15.6194 W at J2 gives about 2.81 W. The table rounds each value separately. Use the unrounded values when you check the subtraction.

#### How the heat reaches the room

The thermal model divides the [four-layer board](#p22) into cells about 1.5 mm across. It places estimated losses at component locations and assigns the remaining power to the converters and inductors. Heat spreads through the board and leaves by [convection and radiation](https://www.electronics-cooling.com/2001/02/dont-underestimate-radiation-in-electronic-cooling/).

The model assumes thermal conductivities of 12 W/(m·K) along the board and 0.30 W/(m·K) through it. Airflow, copper coverage and clearance beneath the board affect the result. The model does not predict the temperature inside a semiconductor.

> During the [thermal test](#p56), the supplier must stop if heating accelerates, a supply component reaches 80 °C or a connector or accessible surface reaches 50 °C. Any lower limit takes precedence. Review the [cooling options](#p39) before repeating a failed test.

## Appendix F • Input protection

<a id="p76"></a>

### How much risk does inrush pose?

The 22.98 A peak on [page 32](#p32) calls for a check of the adapter and jack before repeated use. It does not predict a 23 A operating load or establish that D1 will fail. The duration and path of the pulse matter as much as its height.

#### Two events at different times

In the Rev 5 [Base simulation](../simulation/ltspice/base.cir), the adapter has a charged 680 µF reservoir behind a cable modeled as 0.10 Ω and 1.5 µH. The adapter limits the current that replenishes the reservoir. The capacitor can deliver much more through J1, F1 and D1 to C52 and C64, with current returning through GND_IN to the barrel sleeve.

| Event | Peak and time from connection | What carries the current |
| --- | --- | --- |
| Input capacitors charge | 22.98 A at 6.23 µs | J1, F1 and D1, even with Q1 off |
| Converters start | 7.50 A at 3.49 ms | Cable and input path with Q1 conducting |
| Inverters build voltage | 6.47 A at 5.14 ms and 7.43 A at 5.59 ms | L3 and L4 in separate switching loops |

During the first event the simulated cable current exceeds 20 A for about 5.7 µs, 10 A for 32 µs and 3 A for 121 µs. These intervals overlap. Contact bounce could repeat the pulse. A different adapter or lead could change all three durations.

#### What the ratings cover

The [SS54C](https://www.mdddiodes.com/product/schottky-diode-smc-do-214ab-series-ss54c/) has a 175 A nonrepetitive surge rating for an 8.3 ms half sine. That test gives some reassurance for a single cold start. It gives no life estimate for repeated insertions. The [jack drawing](https://atta.szlcsc.com/upload/public/pdf/source/20200812/C720557_2286DFCD6C75B71AF905731F627ABF3A.pdf) gives a 3 A rating. A mechanical cycle count alone cannot establish the contact life under this pulse.

F1 heats too slowly to stop the first pulse. D2 limits voltage, and Q1 controls the downstream bus. Removing C64 would give up damping of [cable ringing](#p29). A [cable and ceramic capacitor](https://www.analog.com/media/en/technical-documentation/application-notes/an88f.pdf) can produce a voltage spike even from a regulated source.

> Follow the [shutdown and discharge rules](#p45). Connect the unpowered adapter first. The supplier should record cable current, TP1 relative to TP2 and TP3 relative to TP4 during controlled startup, then examine contact heating, voltage overshoot and any retries. Never use live plug insertion as the test switch.

<a id="p77"></a>

### Reducing D1 heat and controlling startup

D1 carries every milliampere the supply draws. At 2 A, a forward drop of 0.40 V costs 0.80 W. That heat concentrates at one end of the board. Reducing the voltage drop also gives the converters more input voltage.

#### Options for the input path

A Schottky diode with a lower forward drop could reduce dissipation without a controller. Compare the drop at operating current and temperature, reverse leakage, surge rating and pad dimensions. More copper around both pads helps spread heat. Neither change controls the charging current.

An ideal diode controller and a MOSFET could reduce the example loss to 0.10 W with a 25 mΩ path. Reverse blocking alone leaves startup current to the cable and capacitors. A resistor left in series would add heat continuously. A thermistor that remains warm can offer little protection on a quick restart.

#### How charging time affects input current

On Rev 5, C52 and C64 charge when the adapter supplies voltage to J1, even with SW1 off. The charging current passes through D1. A lower forward drop reduces heat during normal use, but the capacitors must take on the same charge to reach the same voltage.

Consider a controlled rise from 0 to 12 V in 10 ms. With the nominal capacitance of C52 and C64, the average charging current would be 110 µF × 12 V / 10 ms = 132 mA. Halving the rise time would double the average current to 264 mA.

This example covers the two capacitors alone. The average current does not give the peak through J1 or D1. For the simulated pulse and the separate surge when the converters start, see page 76.

#### What to check before choosing a heat sink

The supplier should measure D1 and both inverters under all three loads and check the airflow above and below the board. If the temperatures approach the [stop conditions](#p56), evaluate guarded low and high vents and repeat the measurements before adding fins. A heat sink needs electrical isolation wherever its mounting surface can carry a rail voltage.

> Keep the assembled Rev 5 circuit intact. Never bridge D1. The supplier must verify startup and temperatures before assigning a continuous rating.

## Appendix G • Known limitations and gotchas

[Standalone classroom guide](../known-limitations.md)

<a id="p78"></a>

### Known limitations and gotchas

**Stop if a lead comes loose, a voltage disappears or changes sign, the lights cycle, or you notice rapid heating, odor, smoke or arcing.**

- **Students** should step back, leave the switches and leads alone and alert the teacher.
- **Teachers** should cut power at the source if safe to do so, follow the lab emergency procedure and keep the equipment out of service until the cause is known.

Both boards are prototypes. Before approving a class exercise, the teacher needs the supplier’s [test record for that supply and tester pair](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=22), including the adapter, hardware and limits that apply to the exercise. Keep unresolved checks on hold. A pass covers only the combinations the supplier verified.

The hazards below appear in order of potential harm. The numerical examples are calculations or simulations. The bench limits tell the test engineer when to stop. They do not establish continuous ratings.

#### 1. Hot resistors can burn fingers even after shutdown

The Rev B tester turns the supply’s output power into heat. The Digital profile puts about 15.63 W into the resistors at nominal voltages. Fingers and loose leads can reach the hot parts through the sides of the guard.

On the supply, the [thermal calculation](#p74) estimates 62 °C near input diode D1 in 25 °C still air. It uses losses from the [Rev 5 Digital LTspice model](../simulation/ltspice/digital.cir) and assumes the tester’s heat stays away from the supply.

**Students** should keep hands and wires clear of the resistor bank. Never reach under the guard, check temperature by touch or move either board while it cools.

**Teachers** should leave the boards apart if the supplier has not installed and checked the insulating feet, support bars, guard, spacers, fasteners and matching switch masks. The connectors must carry no board weight. Keep the vents clear. The supplier must verify 4 to 5 mm of clearance under both ends of tester resistors R1 through R15.

The [thermal test](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=20) stops for accelerating heat, 80 °C on a supply component or 50 °C on a connector or accessible case surface. Lower applicable limits take precedence. The resistor bank, guard and adapter each need separate limits. None of these temperatures gives permission to touch a part.

[Guard and support requirements](#p44) · [Calculated tester loads](../../rev5_tester_revB/verification/load-sets.csv)

<a id="p79"></a>

### Power and probe connections

#### 2. OFF leaves the input live, and an output can restart on its own

With the adapter connected, input jack J1, capacitor C64 and test pad TP1 remain live when supply switch SW1 is off. A tester switch disconnects only its own load. The rail post beside it can stay live. The [U8](https://www.ti.com/lit/ds/symlink/tps25921a.pdf) and [U11](https://www.ti.com/lit/ds/symlink/tps25947.pdf) electronic fuses can retry automatically after a fault.

**Never use a dark lamp as permission to rewire.** Before anyone changes a lead, clip, mask or board, the qualified operator must follow the [shutdown and discharge procedure](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=3). That includes disabling the source, unplugging J1, disconnecting all other sources including USB, verifying every listed voltage is below 0.5 V in magnitude and allowing the resistors to cool. Never short an output or capacitor to discharge it.

#### 3. A grounded probe or misplaced meter lead can short a rail

**Supply TP4 is ground. Tester TST4 is +5 V.** The similar names make a dangerous mix-up possible. Most bench oscilloscopes connect their ground clips together through protective earth. A clip on a negative rail can complete a short through another instrument. Grounding both sides of the input filter can bypass the return winding of L5.

Students must leave approved probes in place. Never put a meter in current mode across a socket or use resistance mode on an energized board. Keep protective earth connected.

The test engineer must check every earth path, including USB. Ordinary ground clips belong only on verified output ground. Keep them off TP2, switching nodes, negative rails, the tab of U6 and the exposed pads of U4 and U7. Use a rated differential probe when the reference can float or the return path is uncertain.

[Supply pads](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=2) · [Tester posts](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=4) · [Scope connections](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=17) · [Tektronix grounding guidance](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection)

<a id="p80"></a>

### The tester return and socket polarity

#### 4. All seven voltages can look right with the tester return disconnected

The three black posts have different jobs. TST3 and TST6 sense ground through the nine-pin plug P2. The resistors share TST10 and return current through the four-pin plug P3. A missing P3 can leave every idle voltage looking normal.

Even a near-zero TST10 reading under load can mislead you. Consider only the equal 22 Ω loads on +5 V and −5 V, with an open P3 and no other return path. The two resistors form a series path between the rails. The calculated current is 10 V / 44 Ω, about 227 mA. Their midpoint at TST10 sits at 0 V by symmetry. Unequal loads move that midpoint and change the voltage across each resistor. **Never disconnect P3 under power to demonstrate this.**

The supplier checks the return in two configurations with all power removed and discharge verified. One good P3 contact can hide three bad ones.

| Configuration | Required check |
|---|---|
| [Tester detached](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=5) | Check each P3 pin separately against TST10. TST3, TST6 and TST10 must read open in pairs. Never jumper them together. |
| [Boards mated, before every run](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=10) | Inspect all 13 contacts. Measure from TST10 to TP4, TST3 and TST6. Each reading must be steady, near zero and below 1 Ω after subtracting lead resistance. |

[Rev B resistor paths and switch assignments](#p42)

#### 5. The wrong adapter or a one-pin shift can apply the wrong voltage

Rev 5 requires an isolated, regulated **12 V DC, 3 A** adapter with a 5.5 × 2.1 mm center-positive plug. Keep the 19 V adapter away from Rev 5. Never connect Rev B to Rev 10. The supplier checks both boards face up, with P3 seated in J3 above P2 in J2. Stop for a bent pin, offset row, gap or tilt.

With supply J1 on the left, J2 pin 1 is at the bottom. J2.6 supplies +5 V relative to J2.7, its ground return. Using J2.3 instead of J2.7 puts 10 V across that circuit. J2.9 and J2.1 span 30 V. Check polarity and the full voltage across the device on the unpowered diagram.

[Adapter requirements](#p7) · [Socket pin map](#p5) · [Top views of both boards](#rev-5-supply-top-silkscreen)

<a id="p81"></a>

### External power and tester loads

#### 6. USB and other power sources can drive current through the outputs

A computer can power a controller through USB after the adapter comes out. U11 opposes reverse current on +5 V, but the board can still feed a lower-voltage USB source. Other rails have different protection. A signal wire can feed a chip whose own supply has shut down.

Teachers should trace every source and return, including the USB power wire (VBUS) and instrument grounds. Use one approved power source. Never parallel outputs, connect +5 V to USB power or use a computer to test reverse current. The resistive tester provides no evidence of safe operation with motors, coils or other loads that can return energy.

[+5 V protection and leakage](#p15) · [Power paths between circuits](#p39)

#### 7. The tester can overload the supply

**Never turn on all eleven switches or combine masks.** At nominal values, all switches together draw a calculated 19.72 W. With voltage magnitudes 5% high, ceramic resistances 5% low and chip resistances 1% low, that rises to 22.86 W. The output limit is below 20 W.

| Rev B mask | Switches in the supplier’s test sequence | Nominal load | Cold load at adverse tolerances |
|---|---|---:|---:|
| Base | S6, S4, S7, S3, S9, S1, S10 | 13.69 W | 15.89 W |
| Analog | S3, S9, S1, S10, S2, S11 | 15.01 W | 17.40 W |
| Digital | S6, S4, S7, S3, S9, S1, S10, S5, S8 | 15.63 W | 18.13 W |

The [calculated loads](../../rev5_tester_revB/verification/load-sets.csv) assume an intact return. A mask blocks switch travel but cannot interrupt current. The supplier must verify the ON direction electrically for every switch. ON joins pins 2 and 3. All switches must be OFF between sets. Follow the [bench procedure](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=12) before changing masks. Never add a breadboard load to a tester profile.

<a id="p82"></a>

### Protection and startup limits

#### 8. The fuses and indicator lights cannot enforce the test limits

The +5 V electronic fuse U11 has a typical calculated limit near 1.52 A. The initial external test ceiling on that rail is 0.50 A. A small circuit can fail before protection acts. Red LED8 reports certain faults at U8 on the shared +15 V and +12 V branch. It can stay dark if TP5 loses power. Green lights cannot confirm the voltage at the far end of a lead.

The supplier must meet all of these [power and current limits](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=12) with margin for measurement error.

- Keep measured input below 30 W and total output below 20 W. At 12.00 V, 2.50 A already reaches 30 W.
- Allow at most 500 mA on each 15 V or 5 V rail of either sign, 100 mA on each 12 V rail and 250 mA on +3.3 V.
- Add current magnitudes within each shared pair. Keep each sum below 1 A for +15 V and +12 V, −15 V and −12 V, and +5 V and +3.3 V.

Never increase a current limit to force startup, bypass a fuse or test protection with a short.

[U11 current setting](#p15) · [U8 fault lamp](#p17)

#### 9. A correct meter reading can hide a startup fault or a brief voltage dip

Never hot-plug the adapter. In the Rev 5 [Base LTspice model](../simulation/ltspice/base.cir), the charged adapter capacitor supplies a [22.98 A pulse at 6.23 µs](#p76) through the input path even with Q1 off. That prediction depends on the modeled adapter and cable. The supplier must verify startup with the intended adapter and cable.

The ±12 V regulators need enough input voltage throughout each ripple cycle. A steady meter display can miss the worst point. The supplier’s [oscilloscope check](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=18) requires TP6 above +14.5 V and capacitor C38 pad 2 below −14.5 V, both relative to output ground. A peak of −14.3 V fails.

<a id="p83"></a>

### Load readings and design priorities

#### 10. Opposite currents can hide the load on the tester

For S7, the supplier uses the signed voltage at TST17 minus the signed voltage at TST10, both measured relative to TST3. With −4.99 V and +0.01 V, tester R9 sees −5.00 V. The current magnitude at 22.0 Ω is about 227 mA. The engineer uses the [measured branch resistance](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=6) and accounts for heating.

Equal positive and negative currents can cancel at P3 while both resistors dissipate heat. Add the power drawn from each rail using voltage and current magnitudes. A low return voltage cannot establish total power.

[Signed readings and power calculations](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=12) · [Fault isolation](../output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=21)

#### What I would improve first

I would start with the [tester guard and supports](#p44). Close the side gaps that admit fingers and leads, then verify airflow, clip clearance and temperatures with each mask. Next I would evaluate a keyed connector that keeps P2 and P3 aligned and a way to prevent loading until the return passes an independent check. A zero reading at TST10 alone cannot do that job.

On the supply, I would mark TP4 as ground more prominently and distinguish it from tester TST4. I would measure [D1 heating and input surge](#p77) with the intended adapter before changing the input circuit. These proposals do not change the existing boards or their test limits.


#### Where to find the checks

[Tester hardware](#p44) · [Stop conditions](#p45) · [Return checks](#p49) · [Switch combinations](#p51) · [Scope connections](#p53) · [Temperature limits](#p56)
