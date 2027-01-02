# Rev 10 theory of operation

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

Each center contact connects to TP4. Use the center contact of the selected socket for the circuit return. The sockets share ground and cannot be stacked in series as isolated batteries. A second instrument can create another return path.

The HCTL housing is nominally 3 × 2.54 mm + 0.40 mm = 8.02 mm wide. With 20 mm between centers, the nominal clear space is 11.98 mm. The contacts are recessed. The rectangular housings do not key a jumper to a voltage or polarity.

**Switch off and disconnect every source before changing leads or SW2. Follow the discharge checks in the test manual. A dark light does not establish zero voltage.**

## One 9 V battery or a split supply

A single 9 V battery has two terminals. An amplifier that expects that battery gets its positive supply from J4.3 and its negative supply terminal from J4.2. Leave J4.1 unused. Remove the battery and any other source first.

### What changes when the signal crosses zero

Suppose the signal needs to swing 1 V above and below its resting level. An amplifier powered from 0 V and +9 V cannot normally drive its output to -1 V. A circuit that biases the signal at +4.5 V instead asks for +3.5 V through +5.5 V. Its circuit return stays at J4.2.

Equal resistors across +9 V and GND give 4.5 V at the midpoint with no load. The midpoint moves if the circuit draws current from it. Use a suitable buffer if the experiment needs a low-impedance reference. A signal reference cannot replace a power return.

### Using two polarities

For a circuit designed for ±9 V, J4.3 feeds V+, J4.1 feeds V- and J4.2 connects to signal common. V(J4.3) minus V(J4.1) is +9 V minus -9 V = +18 V. The intended signal can rest at 0 V and swing from -1 V to +1 V if the amplifier permits it.

| Example | Positive supply | Negative supply | Circuit return | Total |
|---|---|---|---|---|
| One battery | J4.3 | J4.2 | J4.2 | 9 V |
| Two batteries in series | J4.3 | J4.1 | J4.2 | 18 V |

Check the exact part and suffix. TI specifies 1.8 V to 5.5 V total for TLV9002. Neither J4 connection suits it. For any amplifier, check the input common-mode range, output swing at the intended load, bypass capacitors and allowable supply transients.

**Never apply 18 V across a circuit intended for one 9 V battery. A regulated supply also differs from a battery in fault current, source resistance, noise and ground connections.**

[TI • Single-supply op amp design](https://www.ti.com/lit/an/slyt189/slyt189.pdf)

[TI • TLV9002 supply limits](https://www.ti.com/lit/ds/symlink/tlv9002.pdf)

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

On J4, 78 mΩ for the fuse, 25 mΩ for the bead, 50 mΩ for the shunt and a 20 mΩ path allowance give 173 mΩ. A 500 mA load drops 86.5 mV before control error. The J6 flyback model allows 59 mΩ for the path between shunt and load, excluding the fuse and the external lead. R118 sets +3.329 V with R117. C324 and C325 add 22 µF each before F13 and F14.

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

## Full load without heatsinks

![Rev 10 thermal estimate with 500 mA per rail and 25 °C air. The rear view has J1 at right.](../verification/thermal/lm76003-full.png)

TI Figure 32 gives forced-PWM buck efficiency. The model interpolates loss at the inverting stages’ local voltages and winding currents. The BIAS case adds a 7 mA supply adjustment. Both use 0.5 mm cells and 8 W/(m²·K) per face. Neither sets a guaranteed temperature.

| At 25 °C | Curve front | BIAS front | BIAS rear | Warmest sensor pad |
|---|---|---|---|---|
| No load | 45.7 °C | 50.1 °C | 42.0 °C | 36.7 °C |
| Four at 50 mA | 45.2 °C | 49.3 °C | 41.9 °C | 36.7 °C |
| Ten at 500 mA | 53.2 °C | 57.6 °C | 49.3 °C | 44.0 °C |

The four light loads are ±15 V and ±3.3 V. At 30 °C ambient the full-load BIAS estimate reaches 62.6 °C. These are PCB temperatures. Verify component, junction and contact limits separately. The 45 °C goal does not set the safety limits.

**The supplier must check U4 and U6 at idle before loading. Stop at the page 24 contact limit or any lower limit. Keep the board out of student use.**

[Surface maps](../verification/thermal/Rev10-LM76003-surfaces.pdf) and [model assumptions](../simulation/lm76003/README.md).

## Mounting and rear clearance

![Underside viewed with J1 on the right. Check the actual lead projection and clearances on each board.](../renders/rev10-3d-bottom.png)

The supplier fits 16 XSD188-541 heatsinks on 27 mm centers with insulating thermal bonds. Inspect jack, switch and socket joints for bridges and loose metal. Keep fins and mounting holes clear.

The supplier installs four 35 mm M3 standoffs in the 3.5 mm corner holes on a stable insulating bench. The supplier fits insulating washers and verifies that the hardware clears all conductors. Measure the gap between the bench and the lowest lead.

The exposed board can be hot while the thermal switches remain below their trip temperatures. A metal tool or loose wire can short a live circuit. Disconnect power and verify discharge before moving leads.

**Check the supplier record on page 25 before power. Apply pages 21 and 24 of the test guide before considering student access.**

[Mounting requirements](../mechanical/open-board.md) and [test guide](../output/pdf/Rev10-Bench-Test-Guide.pdf).

## External loads, stored energy and startup

**Use one source per circuit. Never parallel outputs or feed an output from a battery, another supply, a powered USB board or a signal source. Remove all power and verify discharge before changing wiring.**

### Where reverse current goes

With forced PWM, reverse inductor current can charge the input bus. In a single-channel switching approximation, 250 mA applied back into J6.3 raises a source-only 200 µF bus from 19.0 to 19.6 V in about 3 ms. Other board loads and protection can change the result. Never reproduce this fault on a board.

U8 does not give J2.3 guaranteed reverse isolation. U11 on J5.3 cannot isolate the other nine rails. A reverse shunt signal may never cross the positive overload threshold. Input protection cannot discharge every output.

### Capacitors draw current during startup

A 10 µF load charging by 12 V in 4 ms draws 30 mA on average. In the Rev 10 startup model the peak through R201 is 31.9 mA. Compare it with the measured 25 mA range threshold and delay. A small steady load can trip during charging.

A capacitor downstream of a shunt can deliver a large pulse directly into a fault. For example, 47 µF at 12 V stores 3.38 mJ. The shunt, fuse and input shutdown cannot interrupt a local discharge path. Never test with a direct short.

### Start without external demand

With ten constant-current loads present from turn-on, the weak-source model reaches regulation at 400 mA each. At 450 and 500 mA the bus averages only 13.71 and 11.34 V over 271 to 275 ms. Falling bus voltage increases input current for the same output power. A resistive load draws less as voltage falls.

**No loaded-start rating applies. Start unloaded and enable only approved loads after regulation. The supplier records capacitance and startup limits on pages 26 and 27 of the test guide.**

### J6 flyback and the 25 mA setting

D55 and D56 provide a path for winding current at J6 when the converters turn off. D55 conducts from J6.2 through F13 to J6.3. D56 conducts from J6.1 through F14 to J6.2. The winding must remain connected at both ends. D23 and D24 clamp the converter reservoirs. A matching external voltage can feed the board. A reversed supply can heat the diode before the fuse opens, or hold it on below the fuse rating.

In the 25 mA setting, a discharged 10 µF load alone crosses the modeled threshold on +12 V and all five negative rails. The longest crossing lasts about 4 ms on +12 V. A 1 µF capacitor on each output with 20 mA per rail stays below threshold in the nominal model. The supplier must verify each load and lead combination.

[J6 protection study](../simulation/ltspice/j6_flyback/README.md) and [startup and reverse-current models](../simulation/ltspice/startup/README.md) and [J6 regulation](../simulation/ltspice/switching/resistance/README.md).
