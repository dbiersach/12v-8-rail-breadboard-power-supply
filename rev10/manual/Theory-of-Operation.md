# Rev 10 theory of operation

## One supply for an op-amp lab

Suppose you want to amplify a small signal that swings above and below 0 V. Positive and negative supplies let an operational amplifier (op-amp) reproduce both halves of that signal. Rev 10 puts five pairs of voltages on one board so students can try different breadboard circuits without setting up two bench supplies at each lab station.

The board converts 19 V DC from a single adapter into ten supply rails. A rail is a line that carries one supply voltage. The five sockets provide ±15 V, ±12 V, ±9 V, ±5 V and ±3.3 V. Their center contacts share a common ground.

### Why a ±9 V socket has 18 V between its outer pins

At socket J4, the center contact (J4.2) is the 0 V reference and return. The top contact (J4.3) is +9 V and the bottom contact (J4.1) is -9 V relative to that center. The full span is the top voltage minus the bottom voltage, so +9 V minus (-9 V) gives +18 V.

A repeating variation in the supply voltage is called ripple. Both ripple and random noise can obscure a weak signal. Rev 10 aims to minimize both and keep each rail steady as the load changes. Sixteen heatsinks under the board provide cooling without a fan.

One switch (SW2) selects a nominal trip threshold of 25, 50, 100 or 500 mA for each rail. If a load draws too much current from one rail, the monitor for that rail requests shutdown of all ten rails. A red TRIP light identifies the affected rail.

**Fabrication and student use remain on hold.** No bench measurements establish a continuous current rating, noise floor or ripple limit. The board can restart after cooling. Never feed power into an output socket.

[Component, pin and signal labels](#component-pin-and-signal-labels) · [Top silkscreen](#top-silkscreen) · [Bottom silkscreen](#bottom-silkscreen) · [Socket voltages](#five-sockets-for-ten-supply-rails) · [Classroom limits](../known-limitations.md)

<a id="how-to-read-component-and-pad-labels"></a>

## Component, pin and signal labels

A reference designator is a part label. The letters tell you the type and the number identifies the individual part. F1 is a fuse, L7 is an inductor, SW1 is a switch and TP23 is a test point.

A dot selects one contact. J4.3 means pin 3 of connector J4. A wire name such as U4_FB identifies the feedback connection of U4. Read the full label because the same letters can mean different things on a part, a pin or a wire.

[Schematic](../19v-10rail-rev10-schematic.pdf) · [Front and rear markings](../renders/layers.pdf#page=9) · [Probe pad map](../renders/probe-map.pdf) · [Parts list](../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv)

| Label | Meaning | Example or use on Rev 10 |
|---|---|---|
| 1x3 | One row of three contacts | Each output socket has two supply contacts and a center return. |
| 2N7002 | Transistor part number | Q3, Q5 and Q6 are N-channel switching transistors. |
| 3V3 | 3.3 volts | The V marks the decimal point. -3V3_REG is the negative 3.3 V regulator node. |
| A | Ampere | 4.74 A is the adapter rating. A in a diode symbol means anode. |
| A, A1, A2 | Anode | A1 and A2 are the two anodes of D40. K is their common cathode. |
| A, B, C, D | Switch contacts | On SW2 these identify the 25, 50, 100 and 500 mA positions in order. SW3 uses A and B. |
| A to V | Drawing coordinates | Letters on the sheet border and numbers 1 to 23 locate symbols. They have no electrical connection. |
| ADAPTER | External power source | J1 accepts 19 V direct current. The center contact is positive. |
| AGND | Analog ground | Reference for sensitive circuitry. On U4 it follows -15V_REG, not the socket center. |
| AUTO | Automatic | THERMAL AUTO RESET means the outputs can return after cooling without a button press. |
| AUX | Auxiliary | A separate supply runs the protection circuitry. AUX5 is its regulated 5 V output. |
| AUX5 | Auxiliary 5 V supply | Feeds the protection circuits even with SW1 off while input power is present. See TP23. |
| AUXOFF | Auxiliary path control | U11 can signal a second power path to turn off. Pin 3 is unused here. |
| AUX_RAW | Unregulated auxiliary feed | From D46 to R250, ahead of the 5 V regulator. |
| B | Revision letter | Rev B in the warning refers to the Rev 5 load tester. Do not mate it with Rev 10. |
| B3U-1000P | Pushbutton part number | SW3 is the momentary reset switch. |
| BAS70H | Schottky diode part number | D50 through D54 limit negative excursions at the comparator inputs. |
| BAT54C | Dual Schottky diode | D40 through D44 combine pairs of stored faults onto TRIP. |
| BAT54WS | Schottky diode | D45 links the reset signal to the shutdown circuit. |
| BGATE, B_GATE | Blocking transistor gate | U12 pin 3 drives the gate of Q2. BGATE is the wire name and B_GATE is the pin name. |
| BIAS | Bias supply | Power for internal circuitry. U4 and U6 connect this pin to their own local returns. |
| BIAS_D | Bias feed after a diode | D17 feeds R70 at this point. |
| BIAS_L | Lower bias divider node | Junction of R72 and R73 in the temperature switch supply. |
| BIAS_M | Middle bias divider node | Junction of R70 and R71 in the same supply. |
| BLOCK | Reset inhibit path | R236 and D45 hold ENABLE low during reset. |
| BOOT | Bootstrap supply | A capacitor between BOOT and SW powers the upper switch driver. U4_BOOT belongs to U4. |
| BUS | Shared supply line | +19V_BUS feeds the converters after input protection and filtering. |
| C | Capacitor | C324 stores charge on the positive 3.3 V branch. |
| C | Collector or degrees Celsius | C on an optocoupler is the collector. The note 60 C means 60 °C. |
| CB | Bootstrap capacitor pin | U1 pin 6 connects to the bootstrap capacitor. See BOOT. |
| CENTER + | Center positive | The adapter plug has positive voltage on the inner contact relative to its sleeve. |
| CL | Clamp node | +3V3_CL joins R203, F13 and D55. The negative rail uses -3V3_CL. |
| CLK1, CLK2 | Clock inputs | A rising edge on RESET_N clocks zero into the two memory channels. |
| CLR1, CLR2 | Clear inputs | A low level clears a memory channel. Rev 10 holds these pins high. |
| COM, COM1, COM2 | Common switch contacts | COM is the moving contact of SW1. SW2 ties COM1 and COM2 to THRESH. |
| CTL | Control | SW_CTL connects SW1 to R59 in the enable path. |
| D | Diode | D55 is the positive J6 flyback diode. Some other D parts suppress voltage spikes. |
| D | Drain | D on a field-effect transistor is the drain. On Q2 it connects to HV_IN. |
| D1, D2 | Data inputs | Inside U30 these are tied low. D2 beside a diode symbol identifies a different part. |
| DAMP_IN | Input damping branch | Junction of R57 and C70. This branch reduces input ringing. |
| DC | Direct current | 19 V DC identifies the adapter output at J1. |
| DC-005-5A-2.5 | Jack part number | J1 accepts a 5.5 × 2.5 mm plug. |
| DISCONNECT | Remove all sources | Before rewiring, isolate all sources and verify discharge. SW1 alone leaves circuits live. |
| DIV | Divider | ZERO_DIV is the voltage set by two resistors before U36 buffers it. |
| DROP | Voltage drop network | Junction of R250 and R251 in the auxiliary regulator feed. |
| DRV | Driver output | U12 drives Q3 to help turn off Q2 during a reverse input condition. |
| DVDT | Voltage change per unit time | Also written dV/dt. A capacitor on this pin controls how quickly the output voltage rises. |
| E | Emitter | The output transistor of an optocoupler has a collector C and an emitter E. |
| E.D.A. | Electronic design automation | KiCad E.D.A. in the title block identifies the design software. |
| EL357N-B | Optocoupler part number | U40 through U49 use light to transfer shutdown commands between local references. |
| EN, ENABLE | Enable | EN controls one converter. ENABLE controls the input switch U12 and appears at TP28. |
| ENUV | Enable and undervoltage | U8 and U11 use this pin to set the minimum input for operation. |
| EP | Exposed pad | Metal pad beneath a chip. U4 pad 31 connects to -15V_REG, so it is electrically live. |
| F | Fuse | F1 is the 4 A input fuse. The 1 identifies the fuse. Its rating is printed separately. |
| F | Farad | A capacitance unit after a number. See nF and uF. |
| FB | Ferrite bead | FB13 reduces high-frequency noise in the positive 3.3 V branch. |
| FB | Feedback | A regulator compares this input with its reference. U2_FB names that connection on U2. |
| FILTER | Noise reduction network | The input filter uses inductors and capacitors to reduce switching noise. |
| FL1 to FL10 | Fault lamp connections | Each links a resistor to a red indicator. FL1 connects R220 to LED10. |
| FLT | Fault indication | U8_FLT operates LED8 beside FLT on the board. A bar above FLT means a low level signals a fault. |
| FLT | Filtered rail suffix | +12V_FLT is between FB11 and F11. Here FLT identifies filtered power, not a fault signal. |
| FQ1 to FQ10 | Stored fault outputs | FQ1 is the first memory output. It feeds the trip circuit and the red lamp resistor. |
| FUSED | After the input fuse | +19V_FUSED is on the protected side of F1. TP1 connects here. |
| G | Gate | The control terminal of a field-effect transistor. Q2 pin 4 is its gate. |
| GND | Ground or common return | All five socket centers share TP4. A chip’s GND pin can instead use its own local reference. |
| GND_IN | Input return | J1 sleeve, TP2 and TP29 share this node. L5 connects it to the output return GND. |
| GST90A19-P1M | Adapter model | The specified Mean Well adapter provides 19 V DC at up to 4.74 A. |
| H | Mounting hole | H1 through H4 take the four corner supports. These holes are not test points. |
| H | Henry | Unit of inductance. For example, 10uH means 10 microhenries. |
| HS | Heatsink | HS1 through HS16 are bonded to the underside in a four-by-four grid. |
| HV_IN | High-voltage input node | The board’s name for the connection from Q2 to U12 pins 1 and 2. |
| HYST | Hysteresis | The difference between trip and release temperatures. The nominal gap here is 10 °C. |
| Hz | Hertz | One cycle per second. See kHz and MHz. |
| Id | Identifier | Id 1/1 in the schematic title block means sheet 1 of 1. |
| ILIM, ILM | Current limit setting | A resistor sets the protection threshold. R55 connects to U12_ILM at U12 pin 10. |
| IMON | Current monitor output | U12 pin 13 can report current. Rev 10 leaves it disconnected. |
| IN, INPUT | Input | VIN and IN identify incoming power on many chips. +19V_IN is the jack side of F1. |
| IN+, IN- | Signal input pair | Plus and minus mark the noninverting and inverting inputs. The numbers in IN1+ through IN4- select a comparator. |
| INA214C | Current monitor | U20 through U27, U51 and U52 measure the small voltage across each shunt. |
| IN_SYS | System input pin | U12 pin 5 connects to SYS_IN on the source side of Q2. |
| ITIMER | Overcurrent timer | U11 pin 10 sets the response interval for excess current. No external timing capacitor is fitted. |
| J | Jack or connector | J1 is the adapter inlet. J2 through J6 are output sockets. J4.3 means pin 3 of J4. |
| J2 to J6 | Socket suffix on a wire | +9V_J4 reaches J4 pin 3. Its return is J4 pin 2. The suffix identifies the socket. |
| K | Cathode | K identifies the cathode of a diode or of the light source inside an optocoupler. |
| k | Kilo, one thousand | On a resistor, 10k means 10,000 ohms. The lowercase k matters. |
| kHz | Kilohertz | 500 kHz means 500,000 switching cycles per second. |
| KiCad | Design software | The name in the title block. The .kicad_sch file contains the schematic. |
| KILL | Shutdown control | Q6 pulls this line low to turn on the optocouplers that disable the converters. See TP27. |
| L | Inductor or choke | L7 is the 10 µH input choke. It opposes sudden changes in current. L5 is a two-winding choke. |
| LC | Inductor and capacitor filter | +19V_LC connects L6, C54 and L5 in the input filter. |
| LDO_IN | Low-dropout regulator input | The supply entering U35 pin 1. U35 produces AUX5. |
| LED | Light-emitting diode | LED4 is the green +3.3 V light. LED13 is its red trip light. LED4_A names the green diode’s anode. |
| LIM0 to LIM4 | Current-limited feeds | Each feeds a pair of optocouplers through a resistor. LIM0 connects R240 to U40. |
| LM76003RNPR | Switching regulator | U4 and U6 generate -15 V and -12 V using their own local returns. |
| LMR51420XFDDCR | Switching regulator | The eight converters other than U4 and U6 use this device. |
| M | Mega, one million | 1M on R235 means one million ohms. Lowercase m means one thousandth. |
| m | Milli, one thousandth | The m in mA and mR divides the base unit by 1,000. |
| mA | Milliampere | TRIP mA gives the nominal per-rail setting on SW2. 100 mA equals 0.1 A. |
| MAX811L | Reset supervisor | U34 controls the reset delay and accepts the manual reset request. |
| MHz | Megahertz | 100 MHz means 100 million cycles per second. The ferrite bead rating uses this frequency. |
| MID | Midpoint | U4_MID is the junction of R138 and R139 in the feedback network. |
| mm | Millimeter | The bare board measures 185 × 115 mm. The plug dimensions also use millimeters. |
| MODE | Operating mode | On U12 this selects fault behavior. On the converters it selects how they switch. |
| MON5 to MON8, MON10 | Monitor signals | Negative-channel signals before the input protection resistors. MON5 leaves U24 and feeds R260. |
| mR | Milliohm | 50mR means 0.050 Ω. At 0.5 A that resistor drops 25 mV. |
| MR_N | Manual reset, active low | SW3 pulls this input of U34 low through the PUSH connection. |
| N | Active-low suffix | An ending such as _N in RESET_N means the signal takes effect at a low voltage. |
| NC | No connection | A pin that has no assigned circuit function. Follow the device drawing for each NC pin. |
| nF | Nanofarad | 100nF is 0.1 µF. These are two ways to mark the same capacitance. |
| NQ1, NQ2 | Inverted memory outputs | Each is the opposite of its corresponding Q output. These pins are unused here. |
| OC1 to OC10 | Overcurrent signals | A low level requests a trip. OC1 monitors +15 V and OC10 monitors -9 V. |
| OFF | Off position | SW1 holds the main supply off. J1 and the auxiliary supply can remain live. |
| ON | On position or indicator | SW1 requests power. A green ON light indicates local voltage, even if a lead has broken. |
| OPA333 | Operational amplifier | U36 buffers the reference voltage for the current monitors. |
| OPEN AIR | Cooling by natural airflow | Keep fin channels clear. The spaces between heatsinks let air circulate. |
| OPT0 to OPT4 | Optocoupler pair links | OPT0 joins the light sources inside U40 and U41 in series. These links carry shutdown current. |
| OS102011MA1QN1 | Slide switch part number | SW1 controls the main supply through SW_CTL. |
| OUT, OUT1 to OUT4 | Output | OUT may be a power pin or a signal. OUT1 through OUT4 are comparator outputs. |
| OUT on a rail | Output stage | +3V3_OUT is on the converter side of R203. The socket is farther along at +3V3_J6. |
| OUTPUT | Supply delivered to a load | POSITIVE OUTPUT PROTECTION refers to the switches on +15 V and +5 V. |
| OV | Overvoltage | U12_OV names the connection to U12’s overvoltage protection input. |
| OVLO | Overvoltage lockout | U11 turns the protected path off when its voltage exceeds the selected limit. |
| OVP | Overvoltage protection | The protection input on U8 and U12. The connected divider sets the threshold. |
| PGND | Power ground | Return for switching current. On U4, PGND is -15V_REG. It is not a socket ground. |
| PGOOD | Power good | A status output. Its presence on a symbol does not mean the board uses it. |
| PGTH | Power-good threshold | U12 compares this input with an internal reference for PGOOD. Pin 15 connects to GND_IN. |
| PRE | Before protection | +15V_PRE reaches U8 before its electronic switch. TP5 is on this node. |
| PRE1, PRE2 | Preset inputs | A low overcurrent signal sets the corresponding memory output high and records the fault. |
| PUSH | Pushbutton signal | SW3 connects PUSH to GND_IN to request a reset from U34. |
| PVIN | Power input voltage | Input to the power stage of U4 and U6. Their PVIN pins connect to +19V_BUS. |
| Q | Transistor | Q2 is the input blocking transistor. G, D and S mean gate, drain and source. |
| Q1, Q2 | Stored logic outputs | Inside U30 they hold the first two fault states. Q2 beside a separate transistor identifies that part. |
| R | Resistor | R203 is a current-sensing resistor. Its value is 50mR, or 0.050 Ω. |
| R in a value | Ohms | 10R means 10 Ω. On a bead, 220R@100MHz specifies impedance at 100 MHz. |
| RAW | Unregulated supply | AUX_RAW names the auxiliary feed before the series resistors and regulator. |
| REF | Reference input | On an INA214C, REF sets the output for zero current. It connects to V_ZERO. |
| REG | Regulated node | +9V_REG is the converter reservoir before the output filter. -9V_REG is also U18’s local return. |
| RESET | Reset control | SW3 requests a reset of stored trips. Thermal restart can occur without pressing it. |
| RESET_N | Reset signal, active low | U34 drives this line. Its rising edge clears the stored faults when the fault inputs allow it. |
| REV | Revision | REV 10 identifies this board and its matching schematic. |
| RT | Timing resistor pin | A resistor can set switching frequency. U4 and U6 leave RT open for the default frequency. |
| S | Source | The source terminal of a field-effect transistor. Q2’s source pins connect to SYS_IN. |
| SENSE1 to SENSE10 | Comparator input signals | Each represents current on one rail. SENSE5 is the protected signal after R260. |
| SET0, SET1 | Temperature selection pins | The connections on U14, U15, U16 and U19 select a nominal 60 °C trip. |
| SET25 to SET500 | Trip selector taps | SET25, SET50, SET100 and SET500 feed SW2. The numbers refer to milliamperes. |
| SHDN | Shutdown input | Pulling U12 pin 12 low disables the main path. Its board connection is ENABLE. |
| SHUTDOWN | Power inhibition | A shutdown request stops the main supply. Stored charge and auxiliary power can remain. |
| SLEEVE | Outer jack contact | J1 pin 2 is the adapter return. TIP is the positive contact. |
| SLEW | Voltage rise control | U11_SLEW and U12_SLEW connect to DVDT pins to control startup rise time. |
| SMBJ22CA | Surge suppressor | D2 is the bidirectional suppressor across the fused adapter input. |
| SMBJ5.0A | Surge suppressor | D13 limits voltage spikes on the +5 V branch. |
| SN74HC74 | Dual memory chip | Two clocked storage elements per chip hold the trip indications. |
| SS | Soft start | The SS pin controls how quickly power rises. U8_SS is the soft-start connection on U8. |
| SS14D07VG4 | Selector part number | SW2 selects one of four current settings for all ten monitors. |
| SS34 | Schottky diode | A part number. D55 and D56 use this diode for flyback protection at J6. |
| SS/TRK | Soft start and tracking | U4 and U6 use their internal startup ramps with pin 11 left open. |
| SW | Switch | SW1 controls the main supply, SW2 selects the trip range and SW3 requests reset. |
| SW on a converter | Switching node | U4_SW carries pulses between U4 and its inductor. Its voltage changes rapidly. |
| SW on a supply | Switched supply | +19V_SW leaves U12. +15V_SW leaves U8. Both feed filters. |
| SW_CTL | Switch control | SW1 pulls this line to GND_IN in the OFF position. |
| SWITCH | Jack switch contact | J1 pin 3 is the jack’s switched contact. It connects to GND_IN on this board. |
| SYNC | Synchronization | An external clock can set the switching rhythm on a converter that uses this input. |
| SYNC/MODE | Synchronization and mode | U4 and U6 tie this pin to VCC to select forced switching. |
| SYS | System | The input path uses both SYS_IN as a wire name and IN_SYS as a pin name. |
| SYS_IN | System input | The supply node after L7. It connects to U12’s IN_SYS pin. |
| THERM | Thermal | Identifies the temperature switch circuit in the name THERM_BIAS. |
| THERMAL AUTO RESET | Restart after cooling | The supply can restart when the last hot switch releases and no fault remains latched. |
| THERM_BIAS | Temperature sensor supply | Feeds the four temperature switches. Their signals can disable U12. |
| THRESH | Trip threshold | SW2 selects the voltage at TP25. All ten current channels use it. |
| TIP | Center jack contact | The positive adapter connection on J1 pin 1. The sleeve carries the return. |
| TLV1704A | Four comparators | U28, U29 and U39 compare the current signals with THRESH. |
| TMP302ADRLR | Temperature switch | U14, U15, U16 and U19 can each stop the main supply when hot. |
| TP | Test point | TP23 is the AUX5 probe pad. V(TP23) minus V(TP29) is nominally +5 V. TP29 is on GND_IN. |
| TPS25921ADR | Electronic fuse | U8 protects the positive 15 V path. Its fault output drives LED8. |
| TPS259470ARPWR | Electronic fuse | U11 protects the positive 5 V path. |
| TPS26630RGER | Electronic fuse | U12 limits current in the main input path and controls Q2. |
| TPS7B6950-Q1 | Voltage regulator | U35 generates the 5 V auxiliary supply. |
| TRIP | Overload shutdown request | A stored fault drives Q5 and Q6 through TRIP. The red lights identify affected channels. |
| TRK | Tracking | Part of SS/TRK. The rise of one supply can follow a reference where a tracking circuit is fitted. |
| U | Integrated circuit or module | U12 is an electronic fuse. U40 is an optocoupler. U12.10 means pin 10 of U12. |
| uF | Microfarad (µF) | 22uF means 22 microfarads. The schematic uses u in place of µ. |
| uH | Microhenry (µH) | 10uH on L7 is its inductance. One microhenry is one millionth of a henry. |
| UV | Undervoltage | U11_UV is the voltage sensing connection to U11’s ENUV input. |
| UVLO | Undervoltage lockout | U12 inhibits operation when the input falls below its selected threshold. |
| V | Volt | Voltage is a difference between two points. +3.3 V at J6.3 uses J6.2 as its reference. |
| V+, V- | Supply pins | Positive and negative power connections on a chip. On U36, V- connects to GND_IN. |
| VCC | Positive supply or bias | On U30 this is AUX5. On U4 the pin supplies internal circuitry relative to -15V_REG. |
| VEE | Lower supply pin | The comparator chips connect VEE to GND_IN. |
| VIN | Input voltage | The supply pin of a converter. U1 receives its power from +19V_BUS. |
| VS | Supply voltage | The VS pin of each temperature switch connects to THERM_BIAS. |
| V_ZERO | Zero-current reference | U36 buffers this voltage at TP24. It is about 0.996 V when AUX5 is 5.000 V. |
| W | Watt | Unit of power. The 1W marking gives a resistor’s power rating. |
| x | By or times | 185 x 115 mm gives the board dimensions. 5.5 x 2.5 gives the plug diameters in millimeters. |
| XR10N06S | Transistor part number | Q2 is the N-channel transistor in the reverse blocking circuit. |
| ZERO_DIV | Zero-reference divider | R252 and R253 set the input to U36, which drives V_ZERO. |

## Top silkscreen

The power jack (J1) sits on the left. Follow the right edge from J2 at the top to J6 at the bottom. The TRIP mA scale runs along the lower edge.

![Rev 10 top silkscreen with the power jack pads on the left and sockets J2 through J6 on the right](../renders/rev10-2d-top.png)

## Bottom silkscreen

Viewed from below, the five sets of socket pads are on the left and J1 is on the right. The drawing shows the board before heatsink installation.

![Rev 10 bottom silkscreen with the adapter rating, ground marking and airflow reminder](../renders/rev10-2d-bottom.png)

## Five sockets for ten supply rails

Read the component side with the power jack on the left. Each three-position socket has positive voltage at the top, ground in the middle and negative voltage at the bottom. Pin 3 is at the top. Pin 1 is the square pad at the bottom.

![KiCad component view with J1 at left and J2 through J6 at right](../renders/rev10-3d-top.png)

| Socket | Top, pin 3 | Middle, pin 2 | Bottom, pin 1 | Outer span |
|---|---|---|---|---|
| J2 | +15 V | GND | -15 V | 30 V |
| J3 | +12 V | GND | -12 V | 24 V |
| J4 | +9 V | GND | -9 V | 18 V |
| J5 | +5 V | GND | -5 V | 10 V |
| J6 | +3.3 V | GND | -3.3 V | 6.6 V |

**Engineering hold. The 500 mA positions are design targets. The board can restart after cooling. Keep the prototype out of student use until qualification is complete.**

**Burn risk even at idle near U4 and U6. Never feed a socket from another supply. See page 13.**

## How to read the two lights beside each pin

Look across the row of the signed voltage. The green ON light sits closest to the voltage label. The red TRIP light sits farther left. Each socket has two such rows and a ground contact between them. LED8 near U8 indicates a separate +15 V protection fault.

| Socket pin | Target | Return | Green ON | Red TRIP | Raw pad | Output pad |
|---|---|---|---|---|---|---|
| J2.3 | +15 V | J2.2 | LED7 | LED10 | TP7 | TP15 |
| J2.1 | -15 V | J2.2 | LED1 | LED17 | TP14 | TP22 |
| J3.3 | +12 V | J3.2 | LED6 | LED11 | TP8 | TP16 |
| J3.1 | -12 V | J3.2 | LED2 | LED16 | TP13 | TP21 |
| J4.3 | +9 V | J4.2 | LED20 | LED18 | TP30 | TP32 |
| J4.1 | -9 V | J4.2 | LED21 | LED19 | TP31 | TP33 |
| J5.3 | +5 V | J5.2 | LED5 | LED12 | TP9 | TP17 |
| J5.1 | -5 V | J5.2 | LED3 | LED15 | TP12 | TP20 |
| J6.3 | +3.3 V | J6.2 | LED4 | LED13 | TP10 | TP18 |
| J6.1 | -3.3 V | J6.2 | LED9 | LED14 | TP11 | TP19 |

### Why a green light cannot verify the connection

Each green LED draws current before the 0.050 Ω sensing resistor. A broken jumper, a loose contact or an open shunt can leave the lamp lit while the experiment has no supply. A red light records a forward overload. Multiple red lights can latch during one event.

### Five return contacts share one electrical node

All five pin 2 contacts share TP4. Use the center contact of the selected socket as the return. Never stack the outputs in series. A second instrument can complete an unintended return path and hide a broken lead.

The HCTL housing is nominally 3 × 2.54 mm + 0.40 mm = 8.02 mm wide. With 20 mm between centers, the nominal clear space is 11.98 mm. The contacts are recessed. The rectangular housings do not key a jumper to a voltage or polarity.

**Switch off and disconnect every source before changing leads or SW2. Follow the discharge checks in the test manual. A dark light does not establish zero voltage.**

## Voltage between socket pins

Read J4 with the components facing you and the power jack on the left. The +9 V and -9 V labels each refer to the center pin. The voltage across your circuit depends on which two pins it spans.

### A circuit that needs +9 V

The positive input connects to J4.3. The circuit return connects to J4.2. Leave J4.1 unused. The circuit sees V(J4.3) minus V(J4.2), or +9 V minus 0 V = +9 V.

### An amplifier that needs ±9 V

The positive supply input uses J4.3, the negative supply input uses J4.1 and the signal common uses J4.2. The voltage from the negative supply pin to the positive supply pin spans +9 V minus (-9 V) = 18 V. Check the amplifier’s total supply rating before approving the circuit.

| Socket | Top to center | Bottom to center | Top to bottom |
|---|---|---|---|
| J2 | +15 V | -15 V | 30 V |
| J3 | +12 V | -12 V | 24 V |
| J4 | +9 V | -9 V | 18 V |
| J5 | +5 V | -5 V | 10 V |
| J6 | +3.3 V | -3.3 V | 6.6 V |

**The bottom contact is a live negative rail. Using it as the return for a +9 V circuit applies 18 V. A grounded probe clip there can also short the rail through another instrument. Keep protective earth intact.**

These examples explain polarity. Student use remains on hold. The supplier verifies each return separately with all sources disconnected and discharge confirmed. See test guide pages 1, 2 and 5.

[Tektronix    /    Ground references and operator protection](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection)

## From the 19 V jack to the converter bus

Use the Mean Well GST90A19-P1M, rated 19 V DC, 4.74 A, 90 W. Its 5.5 × 2.5 mm center-positive plug feeds F1 through J1.1. J1.2 and J1.3 return to GND_IN. Keep the 19 V adapter away from Rev 5.

The grounded US cord connects a NEMA 5-15P plug to the IEC C14 inlet through a C13 connector. The DC negative terminal has no internal bond to protective earth. An instrument can create that bond. Keep protective earth intact.

Mean Well specifies ±4% at the plug, or 18.24 to 19.76 V. At 19 V, the plugtyp.cir model with BIAS allowance draws about 2.56 A with all ten rails at 500 mA. The 4.74 A rating describes what the adapter can supply. Rev 10 limits the current separately.

### The first microseconds

F1 is a 4 A fuse. D2 clamps brief excursions. L5 is a 4 A choke. The adapter rating does not raise these limits. A fault upstream of U12 bypasses its current limit. The adapter can retry automatically during overload. Disconnect power and verify discharge before inspection.

L7 opposes a rapid change in current. At 19 V across 10 µH, the initial slope is 1.9 A/µs. R56 across L7 damps ringing. R57 stays in series with C70. For an empty 10 µF capacitor behind 10 Ω, the first estimate is 1.9 A and a time constant of 100 µs. Other branches draw current too.

### Reverse blocking and startup

Q2 and Q3 work with U12 to control reverse conduction. R52 through R54 establish the voltage window. R55 sets the nominal U12 limit at 18 / 5.36 = 3.36 A with resistance in kΩ. The auxiliary load bypasses U12. U12 can latch off. Loss of adapter power can clear a stored trip.

With SW1 on, valid input and the shutdown requests released, U12 charges the bus. The model assumes 2 µA into 100 nF at C69 and a voltage gain of 25. This gives 0.5 V/ms, or about 38 ms for 19 V after enable. L6, L5 and the bus capacitors filter switching current.

### Where to put the reference lead

Measure TP1 relative to TP2 and TP3 relative to TP4. The return winding of L5 joins the output side to the input side at DC. The winding develops a voltage during current changes. A common probe ground across the two sides would bypass it.

**SW1 leaves parts of the input live. Remove J1 and all other sources and verify discharge before handling. Start unloaded. A weak source can stall with loads connected.**

[Mean Well • GST90A19-P1M ratings, protection and plug drawing](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF)

[TI • TPS26630RGER input protection and current setting](https://www.ti.com/lit/ds/symlink/tps2663.pdf)

## What each converter regulates

A buck converter turns its switch on and off to control average inductor current. The inductor carries current between switching events. The output capacitors supply fast load changes. Feedback senses the reservoir before the bead, protection device, shunt and jumper.

| Output | IC | Coil | Bead | Protection | Shunt | Setpoint V |
|---|---|---|---|---|---|---|
| +15 V | U3 | L2 | FB10 | U8 + FB2 | R200 | +15.071 |
| -15 V | U4 | L3 | FB17 | F17 | R207 | -15.110 |
| +12 V | U5 | L8 | FB11 | F11 | R201 | +11.996 |
| -12 V | U6 | L11 | FB16 | F16 | R206 | -12.072 |
| +9 V | U17 | L12 | FB18 | F18 | R208 | +9.012 |
| -9 V | U18 | L13 | FB19 | F19 | R209 | -9.012 |
| +5 V | U1 | L1 | FB12 | U11 | R202 | +4.992 |
| -5 V | U7 | L4 | FB15 | F15 | R205 | -4.992 |
| +3.3 V | U2 | L9 | FB13 | F13 | R203 | +3.329 |
| -3.3 V | U13 | L10 | FB14 | F14 | R204 | -3.338 |

### The two 9 V feedback dividers

U17 and U18 use LMR51420XFDDCR. R142 and R147 are 10 kΩ. The upper legs R143 + R144 and R148 + R149 each total 140.2 kΩ. With a 0.600 V feedback reference, the magnitude is 0.600 V × (1 + 140.2 kΩ / 10 kΩ) = 9.012 V. This is a nominal divider calculation.

TP30 and TP31 reach the reservoirs. FB18 and FB19 attenuate switching noise. F18 and F19 are 1 A fuses. R208 and R209 feed TP32 and TP33 on the socket side. A shunt drops 25 mV at 500 mA. Fuse, bead and conductor resistance add to that drop.

On J4 the 78 mΩ fuse, 25 mΩ bead, 50 mΩ shunt and 20 mΩ path drop 86.5 mV at 500 mA. J6 allows 59 mΩ for traces and contacts, excluding fuse and leads. R118 and R117 set +3.329 V. C324 and C325 add 22 µF each before F13 and F14.

### Why U13 draws current at idle

R123 (178 Ω) and R122 (39 Ω) run in series from GND to TP11. U13 pin 4 senses their junction. The target is -0.600 V × (1 + 178 / 39) = -3.338 V. The divider draws 15.4 mA before R204, so the shunt measures the external load. The pair dissipates about 51 mW. Both resistors allow ±25 ppm/°C. R123 is Yageo RT0603BRD07178RL (C861166).

[TI • LMR51420 switching regulator](https://www.ti.com/lit/ds/symlink/lmr51420.pdf)

[TI • LM76003RNPR for the -12 V and -15 V paths](https://www.ti.com/lit/ds/symlink/lm76003.pdf)

## Why the negative stages need local grounds

U18 holds the board return about 9 V above its own ground. Its inductor L13 connects the switch node to the board return. The negative reservoir therefore sits near -9 V relative to TP4. U18 pin 1, R147 pin 2 and the emitter of U49 share -9V_REG.

### Voltage stress

When the bus is +19 V and the local ground is -9.012 V, U18 sees 28.012 V. At a hypothetical +19.95 V bus the span rises to 28.962 V before ripple and overshoot. Compare captured peaks against the 36 V recommended input limit. Check C312 and C313 at the actual voltage across them.

The -12 V and -15 V converters use the 60 V LM76003RNPR. Their exposed pads sit on separate negative reservoirs. U6 pad 31 connects to -12V_REG and U4 pad 31 to -15V_REG. Conductive cooling hardware or probe clips can short these nodes.

### Current stress at the same delivered load

For an ideal inverting converter, the load receives inductor current during only part of each cycle. At a 19 V bus and 9 V magnitude, the duty fraction is about 9 / (19 + 9) = 0.321. A 500 mA load needs about 0.500 A / (1 - 0.321) = 0.737 A average inductor current.

For L13 at 500 kHz and 15 µH, the ideal ripple is 19 V × 0.321 / (15 µH × 500 kHz) = 0.81 A peak to peak. The estimated peak is 1.14 A. Repeat the calculation at minimum inductance and frequency. Verify hot saturation current, peak switch current and minimum on and off times.

### Ten converter inductors

L1, L4, L9 and L10 use Sunlord MWSA1004S-100MT (10 µH, C408487, 30 mΩ maximum). L2, L3, L8, L11, L12 and L13 use MWSA1004S-150MT (15 µH, C151872, 45 mΩ maximum). Both values use the same pads. L7 is a separate MWSA1205S-100MT input choke (10 µH, C408516, 22 mΩ maximum).

L3 carries the most current. At 18.67 V on the bus and 502 mA including local loads, the -15 V converter needs 0.96 A RMS and 1.47 A peak by calculation. Winding loss is about 42 mW. The manufacturer’s DC heating curve excludes switching losses. L4 carries the most current among the 10 µH converter parts, about 0.68 A RMS. Check all ten temperatures on the open board.

[Sunlord • MWSA-S series, pages 130, 136 and 155](https://www.sunlordinc.com/uploads/files/20230303/MWSA-S%C2%A0series%C2%A0of%C2%A0SMD%C2%A0Power%C2%A0Inductor.pdf)

### What the calculation leaves open

Capacitance can fall under DC bias. Ripple valleys, loop stability, current limit, startup with precharged outputs and reverse paths through clamps require measurement. A nominal capacitor label alone cannot establish any of those margins.

**Keep negative local grounds separate. Use rated differential inputs. Never lift protective earth or clip an earthed ground lead to a negative reservoir.**

[TI • Working with inverting buck-boost converters](https://www.ti.com/lit/an/snva856b/snva856b.pdf)

## How SW2 sets the overload threshold

A shunt is a small resistor in series with the load. At 25 mA, each 0.050 Ω shunt develops only 1.25 mV. A 60 µV error would shift the indicated current by 1.2 mA. Sense the voltage at the two resistor lands and compare it with the monitor pins.

R252 and R253 divide AUX5 by 5.02. U36 buffers the resulting 0.996 V at 5.000 V bias. Each INA214CIDCKR adds 100 times the shunt drop to V_ZERO. A 500 mA load gives about 0.996 V + 100 × 0.025 V = 3.496 V. TP24 measures V_ZERO relative to TP29.

### A range label is the intended load

SW2 selects a tap on R230 through R234. R235 pulls THRESH toward V_ZERO if the wiper opens. TP25 measures the threshold. The nominal static crossing in amperes is (THRESH minus V_ZERO) / (100 × 0.050 Ω). The crossing lies above the label to allow normal operation.

| SW2 | TP25 V | Static mA | Modeled ramp mA |
|---|---|---|---|
| 25 mA | 1.131 | 27.1 | 28.4 to 28.5 |
| 50 mA | 1.266 | 54.1 | 56.7 to 56.9 |
| 100 mA | 1.531 | 107.0 | 112.3 to 112.7 |
| 500 mA | 3.699 | 540.6 | 567.1 to 568.6 |

In trip.cir the demand rises from 80% to 130% of the switch label in 50 µs. Monitor delay lets current rise farther before shutdown. The ramp values describe the model. They are not acceptance bands or hard current ceilings.

### Negative channel example

Current on J4.1 flows from the socket toward U18. U52 pin 4 senses the socket side. Pins 5 and 2 sit on the regulator side of R209. Pin 3 connects to AUX5. Its supply span approaches 14 V. U52 pin 2 and U18 pin 1 differ by the drop across the intervening filter and fuse.

R264 and D54 limit a negative excursion at U39. Check clamp voltage, leakage, startup, loss of bias and REF margin over temperature. Reverse feed can escape forward sensing. Do not connect a second supply to a rail.

[TI • INA214C shunt monitor, including DCK pin assignments](https://www.ti.com/lit/ds/symlink/ina210.pdf)

## Shutdown, reset and automatic restart

D46 and the two 47 Ω resistors R250 and R251 feed U35 ahead of the switched bus. AUX5 powers the monitors, comparators, memory and fault lights while the main converters are off. Loss of AUX5 can erase a stored fault.

### Follow an overload on the negative 9 V pin

If U52 drives the protected sense voltage above THRESH, U39 pulls OC10 low. U50 stores the fault and drives LED19 through R229. D44 raises TRIP. Q5 pulls ENABLE low at U12. Q6 sinks current through five pairs of optocouplers. U49 pulls U18 enable toward -9V_REG.

A single trip requests shutdown of all ten converters. The optocouplers translate the logic to different local voltages. They do not isolate one output socket from another. The capacitors can continue to supply energy after a fault.

### Before resetting a fault

**Record the red lights. Turn SW1 off, disconnect every source and verify discharge before correcting the fault. Do not reset into an unknown load. A controlled bench test may retain AUX5 only with an intact guarded fixture and no wiring changes.**

SW3 pulls the manual reset input of U34 low. D45 and R236 inhibit U12. Releasing SW3 starts the reset delay. A rising RESET_N edge clocks zeros into the memory. If the fault remains, the affected channel can trip again.

### A thermal trip behaves differently

U14, U15, U16 and U19 can each pull ENABLE low. The TMP302ADRLR connections select a nominal 60 °C trip with 10 °C hysteresis. With SW1 on and no stored fault, the supply can restart when the last sensor releases near 50 °C. A hot component can exceed its limit before a sensor trips.

With all ten loads at 500 mA, the plugtyp.cir estimate with BIAS allowance gives 48.686 W at J1 minus 43.955 W delivered, or 4.731 W on the PCB. U4 and U6 dissipate about 0.796 W and 0.696 W excluding winding losses. Switching continues at idle.

U19 sits 3.3 mm from U5. U15 and U16 sense nearby copper. Measure U4 and U6 directly as well. Both can run hotter than the thermal switches.

U12 carries about 2.56 A at full load. Its internal switch dissipates roughly 2.56² × 0.031 = 0.203 W. Nine vias under pad 25 conduct heat to the inner planes and back copper. U14 monitors nearby copper. Its temperature can differ from the hottest point.

**A 60 °C shutdown cannot prevent a contact burn. Isolate the supply and let it cool before handling. Treat the underside as a hot surface.**

[TI • TLV1704 comparator](https://www.ti.com/lit/ds/symlink/tlv1704.pdf)

[TI • TMP302A temperature settings](https://www.ti.com/lit/ds/symlink/tmp302.pdf)

## Electrical estimates for Rev 10

These Rev 10 LTspice reference cases use simplified fixed losses. See page 11 for the LM76003 heat estimate. Ten 500 mA loads request 44.3 W at nominal voltage and draw 43.95 W in plugtyp.cir. The three plug cases target 18.24, 19.00 and 19.76 V at J1. Full starts with 19 V before cable loss.

| LTspice deck | J1 A | J1 W | Out W | Min bus V | J4.3 V | J4.1 V |
|---|---|---|---|---|---|---|
| idle.cir | 0.068 | 1.296 | 0.000 | 18.680 | 9.012 | -9.012 |
| pair.cir | 0.558 | 10.560 | 8.913 | 17.894 | 8.913 | -8.913 |
| full.cir | 2.551 | 47.589 | 43.955 | 17.331 | 8.913 | -8.913 |
| lowline.cir | 2.742 | 47.726 | 43.955 | 17.044 | 8.913 | -8.913 |
| stress.cir | 2.742 | 47.726 | 43.955 | 17.044 | 8.913 | -8.913 |
| loss.cir | 2.847 | 49.482 | 43.955 | 16.943 | 8.913 | -8.913 |
| dip.cir | 2.686 | 49.342 | 43.955 | 16.943 | 8.913 | -8.913 |
| upper.cir | 2.421 | 47.503 | 43.955 | 19.304 | 8.913 | -8.913 |
| plugmin.cir | 2.611 | 47.631 | 43.955 | 17.895 | 8.913 | -8.913 |
| plugtyp.cir | 2.503 | 47.557 | 43.955 | 18.670 | 8.913 | -8.913 |
| plugmax.cir | 2.403 | 47.492 | 43.955 | 19.444 | 8.913 | -8.913 |

The averaged models use 27 °C, a 1 µs maximum step and a 275 ms window. Loads rise from 251 to 252 ms. The table uses 274 to 275 ms averages relative to TP4 and the bus minimum from 250 to 275 ms. J6 uses a 10 mΩ return. Other pairs use 35 mΩ. The normal source dips from 19 V to 18.05 V at 260 ms and recovers at 265 ms.

Idle has no load. Pair loads J4 alone. Other rows load all ten rails at 500 mA. The source model caps recharge at 4.74 A. It omits the actual overload timer and automatic retries. A 500 mA imbalance shifts the remote return by 5 mV at J6 and 17.5 mV elsewhere.

In asymmetry/fitted.cir, C148 and C149 couple a bus dip to TP11. J6.1 moves from -3.33791 to -3.33823 V relative to TP4. Return drop extends the excursion to -3.34323 V at the load. Check both polarities on pages 11 and 12 of the test guide.

### How much input current is available at low line

Lowline and stress use 18.05 V, a 0.20 Ω cable and half the scaled capacitance. Stress reduces the U12 limit by allowing 10% low device response and 2% high R55. The modeled limit is 2.963 A. Demand is 2.738 A, leaving 225 mA. The control case at 2.68 A loses +15 V, +12 V and +9 V.

Loss adds 1.5 W and uses 53 mΩ for U12. Reference margin falls to 120 mA. Including the BIAS allowance leaves only 57 mA. During recovery U12 approaches its limit for 1.550 ms in dip.cir and 0.405 ms in full.cir in the reference model.

**Apply loads only after startup. The 40 trip cases use a separate model. The supplier must measure voltage, ripple, protection and temperature before assigning a rating.**

## Test points and fault isolation

Use the component-side probe map and the test manual. Fit insulated differential probes only after all power is removed and discharge is verified. Probe pads are for sensing. Use the sockets for loads.

| Pads | Reference | What to check |
|---|---|---|
| TP1 | TP2 | Fused inlet before the damping network |
| TP3 | TP4 | Switched and filtered bus |
| TP5, TP6 | TP4 | Input and output of +15 V electronic fuse U8 |
| TP7 to TP14, TP30, TP31 | TP4 | Converter reservoirs in the output table |
| TP15 to TP22, TP32, TP33 | TP4 | Socket side of each shunt |
| TP23, TP24, TP25 | TP29 | AUX5, V_ZERO and THRESH |
| TP26, TP27, TP28 | TP29 | RESET_N, KILL and ENABLE |
| TP29 | TP2 | Input return continuity with power removed |

### When both 9 V lights go dark

Check the recorded red lights first. A fault on another socket can shut down J4. If TP1 is present but TP3 is absent, inspect AUX5, the reset interval and ENABLE before suspecting two converters. A thermal trip can clear while the meter is settling.

### When only one 9 V output is missing

For +9 V compare TP30, both sides of FB18 and F18, both R208 lands, TP32 and J4.3. For -9 V follow TP31, FB19, F19, R209, TP33 and J4.1. Compare the signed voltage at the load with the socket reading using its own return. A missing ground can leave unloaded readings plausible.

The six-layer PCB uses 2 oz outer and 1 oz inner copper. Layers 2, 3 and 4 separate GND_IN from GND. Layer 5 distributes +19V_BUS and GND_IN. Confirm the stack and return paths with the fabricator.

[HCTL • PM254-1-03-W-8.5 mechanical drawing](https://datasheet.lcsc.com/datasheet/pdf/257354a5e367715fc15840c0c48ae88f.pdf)

[Analog Devices • MAX811 reset supervisor](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf)

## Temperatures with 16 heatsinks

U14, U15, U16 and U19 respond to the temperature at their own locations. A hot spot can lie beyond the area each switch monitors. The table compares the peak on each face with the warmest sensor pad average. All cases include the 16 underside heatsinks and regulator bias current.

| Cooling and ambient | Load | Front peak | Rear peak | Sensor pad |
|---|---|---|---|---|
| Open air, 25 °C | Idle | 45.2 °C | 36.8 °C | 31.7 °C |
| Open air, 25 °C | Four at 50 mA | 44.2 °C | 36.7 °C | 31.6 °C |
| Open air, 25 °C | Ten at 500 mA | 49.1 °C | 40.1 °C | 36.3 °C |
| Guard, 30 °C | Idle | 53.5 °C | 45.2 °C | 40.1 °C |
| Guard, 30 °C | Ten at 500 mA | 59.8 °C | 51.3 °C | 47.2 °C |

### How much heat can the switches miss?

In the guarded full-load model, the front reaches 59.8 °C while the hottest sensor pad reaches 47.2 °C. That 12.6 °C difference is large enough for a hot spot to go undetected. The switches have a nominal 60 °C threshold. They can release near 50 °C and permit an automatic restart.

With an extra 0.5 W of simulated loss at U4 in the guarded full-load case, the board reaches 72.8 °C while the warmest sensor pad reaches 48.0 °C. Moving the sensors to the candidate sites raises that reading to 49.0 °C. This calculation illustrates a localized fault. Never reproduce it on hardware.

### What the temperatures mean

The four light loads are ±15 V and ±3.3 V. The 0.5 mm thermal grid uses the fitted copper, vias and simulated losses. The LM76003 model adds a 7 mA bias allowance. A change in converter loss can make the idle case warmer than a light load. Guard airflow and bond resistance remain assumptions.

These are steady PCB estimates. They do not predict the temperature of a chip junction, a fin or the outside of a guard. The supplier must measure those surfaces and verify the installed cooling path on each unit.

**Check idle first. Stop at 60 °C on the board, at the provisional 43 °C limit for surfaces students can hold including uncertainty, or at any lower applicable limit. See test guide pages 21 and 24.**

[Installed array](../simulation/lm76003/installed_sinks.csv) · [Sensor locations and local heating](../simulation/thermal/sensor_sites/README.md)

## Mounting and rear clearance

![Underside of the frozen Rev 10 board with J1 on the right and 16 heatsinks.](../renders/rev10-3d-bottom.png)

The supplier checks the 417 soldered parts, including eight through-hole positions, before attaching the 16 XSD188-541 heatsinks. The four rows and four columns have 27 mm center spacing. The 20 mm bases leave 7 mm channels for airflow.

Each heatsink uses a 20 × 20 mm electrically insulating thermal bond, nominally 0.25 mm thick. With the 15.3 mm heatsinks and 35 mm M3 standoffs, the nominal clearance to the insulating base is 19.45 mm. The supplier measures the actual minimum at the fins, the longest soldered lead and the guard.

**The supplier installs the base, washers, fasteners, nonslip feet and ventilated guard. Keep loose metal out of the assembly. A loose heatsink, damaged bond or blocked channel takes the unit out of service.**

[Mounting requirements](../mechanical/open-board.md) · [Heatsink positions](../mechanical/heatsink-positions.csv) · [Supplier inspection](../output/pdf/Rev10-Bench-Test-Guide.pdf#page=25)

## External power and J6 flyback

**Never feed a socket from a second supply, powered USB device or signal source. Never parallel outputs. A disconnected J1 cannot stop another source from driving the board. Treat these cases as simulations only.**

### A coil needs a closed path

When a converter turns off, current in a connected winding continues in the same direction. The voltage across the winding reverses. At J6 the appropriate diode can conduct until the winding releases its stored energy. The loop includes the corresponding fuse and both external leads.

| Winding | Current path during flyback |
|---|---|
| Positive side | J6.2 to D55, F13 and J6.3, then through the winding to J6.2 |
| Negative side | J6.1 to F14, D56 and J6.2, then through the winding to J6.1 |

An open lead or fuse breaks this path. D23 and D24 clamp the converter reservoirs. D55 and D56 serve J6 only. A spinning motor can return power with the normal polarity and leave the flyback diode off. Do not use the board for motors, relays or coils.

### Why the overload lamp can stay dark

The monitors detect forward current. A source driving current backward may never raise the sense voltage above the trip threshold. In a single-channel switching approximation, 250 mA fed into J6.3 raises a source-only 200 µF bus from 19.0 to 19.6 V in about 3 ms. Other loads change that result. U8 and U11 cannot isolate all ten rails.

### The two monitors have different ground references

U23 pin 2 uses GND_IN. With Rev 10 off, a reversed 5 V source through 1 Ω at J6.3 produces a modeled peak of 19.76 mA at a sense pin. TI allows excursions beyond the voltage range only with pin current limited to 5 mA. A 100 mH winding starting at 480 mA gives 4.87 mA at 27 °C, leaving little margin.

U24 pin 2 follows the negative rail at R204 pin 1. Driving J6.1 positive can lift that reference above AUX5 and V_ZERO. With both nodes held at board ground, the model gives -0.462 V at the supply and REF pins relative to pin 2. Sense resistors cannot correct that reversal.

The generic INA214 model cannot establish survival. Some temperature and negative-rail cases use input clamps alone because the full simulation stalled. The supplier must review these faults separately.

[J6 monitor fault models](../simulation/ltspice/j6_flyback/monitor/README.md) · [Startup and reverse feed](../simulation/ltspice/startup/README.md)

[TI INA214    /    Absolute maximum ratings, section 5.1](https://www.ti.com/lit/ds/symlink/ina210.pdf)

## Charging current and nuisance trips

SW2 sets one threshold for all ten monitors. Any channel can request shutdown of the entire board. A load capacitor draws real current while charging, even if the circuit needs almost no current afterward. The trip circuit cannot distinguish a charging pulse from an overload of the same shape.

### Why a +12 V load can trip the 25 mA setting

A 10 µF capacitor charging by 12 V in 4 ms draws 30 mA on average. The Rev 10 charge_p12_10u_0m_1u.cir model gives a 31.9 mA peak at R201 and almost 4 ms above threshold. The nominal static crossing is 27.1 mA. Tested separately in simulation, all five negative rails also cross with 10 µF alone.

### How much the range changes startup

Each row gives the number of channels above threshold out of ten. Every rail has the listed capacitance to its own center return and the same steady demand. The averaged model keeps the converters on to count crossings. Hardware may stop at the first request.

| Capacitance per rail | Steady load per rail | 50 mA range | 100 mA range |
|---|---|---|---|
| 1 µF | 20 mA | 0 | 0 |
| 10 µF | 20 mA | 5 | 0 |
| 10 µF | 40 mA | 5 | 0 |
| 10 µF | 80 mA | 10 | 1 |
| 22 µF | 0 mA | 7 | 5 |

A nominal 10 µF part can reach 12 µF at +20% tolerance. In u4_half_12u_20m.cir, the separate -15 V switching model with reduced internal capacitance and precharge crosses the 100 mA setting for 5.54 µs total at 20 mA. The model cannot tell us whether the latch responds.

### Why raising the setting can cause damage

A higher setting also allows more fault current before shutdown. A capacitor beyond the shunt can release energy directly into a short. For example, 47 µF at 12 V stores 3.38 mJ. The trip circuit cannot interrupt that local path. Never short a rail or raise SW2 to clear a trip.

**The teacher must specify an approved range, load and lead set. The supplier records charging, trip timing and actual latch response on test guide pages 26 to 28. A startup result alone cannot establish fault protection.**

[25 mA charging cases](../simulation/ltspice/startup/charging.csv) · [50 and 100 mA comparisons](../simulation/ltspice/startup/range100/README.md)

## Voltage at the experiment

The converter regulates a point on the board. The circuit on the breadboard sees the difference between the voltage at the end of the supply lead and the voltage at the end of its return. Resistance in both leads matters. A shared return also carries the imbalance between the two sides of a split load.

### Why J6 has little room for extra resistance

On the positive side, current flows through R203 and F13 to J6.3. On the negative side, it flows from J6.1 through F14 and R204. The center return is J6.2. TP18 and TP19 are on the socket sides of the fuses. C324 and C325 add 22 µF each on the converter sides of the shunts.

The nominal J6 switching models predict a drop of about 110 mV in voltage magnitude when demand rises from 25 to 500 mA. In the higher-resistance cases the rails approach zero as closely as +3.140 V and -3.145 V. The provisional 5% lower limit is 3.135 V in magnitude.

Another 10 mΩ anywhere in a 500 mA loop costs 5 mV. That equals the entire modeled positive margin in this case. Contact heating, a long lead or a damaged return can change the result. Measure at both the socket and the load. A green light cannot establish correct delivery.

### Why a circuit can run but fail to start

As bus voltage falls, a converter delivering constant power draws more input current. With ten constant-current loads at turn-on, the weak-source model reaches regulation at 400 mA each. At 450 and 500 mA each, the bus averages only 13.71 and 11.34 V over 271 to 275 ms. None of these cases establishes a loaded-start rating.

**Begin with demand disabled in an approved, prewired fixture. Enable only approved loads after regulation. Never connect a live lead. Equipment that cannot delay its demand needs a separately verified start profile.**

### What remains unmeasured

The switching estimates omit some converter noise, pickup and coupling. The supplier must record lead resistance, ripple bandwidth, noise floor, overshoot, recovery and temperature for each allowed configuration. A stable unloaded voltage cannot establish those limits.

[J6 load steps](../simulation/ltspice/j6_flyback/README.md) · [Weak-source cases](../simulation/ltspice/startup/results.csv) · [Known limitations for the classroom](../known-limitations.md)
