# Known limitations and gotchas for the Rev 5 supply and Rev B load tester

**Stop if a lead comes loose, a voltage disappears or changes sign, the lights cycle, or you notice rapid heating, odor, smoke or arcing.**

- **Students** should step back, leave the switches and leads alone and alert the teacher.
- **Teachers** should cut power at the source if safe to do so, follow the lab emergency procedure and keep the equipment out of service until the cause is known.

Both boards are prototypes. Before approving a class exercise, the teacher needs the supplier’s [test record for that supply and tester pair](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=22), including the adapter, hardware and limits that apply to the exercise. Keep unresolved checks on hold. A pass covers only the combinations the supplier verified.

The hazards below appear in order of potential harm. The numerical examples are calculations or simulations. The bench limits tell the test engineer when to stop. They do not establish continuous ratings.

## Critical hazards

### 1. Hot resistors can burn fingers even after shutdown

The Rev B tester turns the supply’s output power into heat. The Digital profile puts about 15.63 W into the resistors at nominal voltages. Fingers and loose leads can reach the hot parts through the sides of the guard.

On the supply, the [thermal calculation](manual/Theory-of-Operation.md#p74) estimates 62 °C near input diode D1 in 25 °C still air. It uses losses from the [Rev 5 Digital LTspice model](simulation/ltspice/digital.cir) and assumes the tester’s heat stays away from the supply.

**Students** should keep hands and wires clear of the resistor bank. Never reach under the guard, check temperature by touch or move either board while it cools.

**Teachers** should leave the boards apart if the supplier has not installed and checked the insulating feet, support bars, guard, spacers, fasteners and matching switch masks. The connectors must carry no board weight. Keep the vents clear. The supplier must verify 4 to 5 mm of clearance under both ends of tester resistors R1 through R15.

The [thermal test](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=20) stops for accelerating heat, 80 °C on a supply component or 50 °C on a connector or accessible case surface. Lower applicable limits take precedence. The resistor bank, guard and adapter each need separate limits. None of these temperatures gives permission to touch a part.

[Guard and support requirements](manual/Theory-of-Operation.md#p44) · [Calculated tester loads](../rev5_tester_revB/verification/load-sets.csv)

### 2. OFF leaves the input live, and an output can restart on its own

With the adapter connected, input jack J1, capacitor C64 and test pad TP1 remain live when supply switch SW1 is off. A tester switch disconnects only its own load. The rail post beside it can stay live. The [U8](https://www.ti.com/lit/ds/symlink/tps25921a.pdf) and [U11](https://www.ti.com/lit/ds/symlink/tps25947.pdf) electronic fuses can retry automatically after a fault.

**Never use a dark lamp as permission to rewire.** Before anyone changes a lead, clip, mask or board, the qualified operator must follow the [shutdown and discharge procedure](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=3). That includes disabling the source, unplugging J1, disconnecting all other sources including USB, verifying every listed voltage is below 0.5 V in magnitude and allowing the resistors to cool. Never short an output or capacitor to discharge it.

### 3. A grounded probe or misplaced meter lead can short a rail

**Supply TP4 is ground. Tester TST4 is +5 V.** The similar names make a dangerous mix-up possible. Most bench oscilloscopes connect their ground clips together through protective earth. A clip on a negative rail can complete a short through another instrument. Grounding both sides of the input filter can bypass the return winding of L5.

Students must leave approved probes in place. Never put a meter in current mode across a socket or use resistance mode on an energized board. Keep protective earth connected.

The test engineer must check every earth path, including USB. Ordinary ground clips belong only on verified output ground. Keep them off TP2, switching nodes, negative rails, the tab of U6 and the exposed pads of U4 and U7. Use a rated differential probe when the reference can float or the return path is uncertain.

[Supply pads](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=2) · [Tester posts](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=4) · [Scope connections](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=17) · [Tektronix grounding guidance](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection)

### 4. All seven voltages can look right with the tester return disconnected

The three black posts have different jobs. TST3 and TST6 sense ground through the nine-pin plug P2. The resistors share TST10 and return current through the four-pin plug P3. A missing P3 can leave every idle voltage looking normal.

Even a near-zero TST10 reading under load can mislead you. Consider only the equal 22 Ω loads on +5 V and −5 V, with an open P3 and no other return path. The two resistors form a series path between the rails. The calculated current is 10 V / 44 Ω, about 227 mA. Their midpoint at TST10 sits at 0 V by symmetry. Unequal loads move that midpoint and change the voltage across each resistor. **Never disconnect P3 under power to demonstrate this.**

The supplier checks the return in two configurations with all power removed and discharge verified. One good P3 contact can hide three bad ones.

| Configuration | Required check |
|---|---|
| [Tester detached](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=5) | Check each P3 pin separately against TST10. TST3, TST6 and TST10 must read open in pairs. Never jumper them together. |
| [Boards mated, before every run](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=10) | Inspect all 13 contacts. Measure from TST10 to TP4, TST3 and TST6. Each reading must be steady, near zero and below 1 Ω after subtracting lead resistance. |

[Rev B resistor paths and switch assignments](manual/Theory-of-Operation.md#p42)

## High risk of equipment damage

### 5. The wrong adapter or a one-pin shift can apply the wrong voltage

Rev 5 requires an isolated, regulated **12 V DC, 3 A** adapter with a 5.5 × 2.1 mm center-positive plug. Keep the 19 V adapter away from Rev 5. Never connect Rev B to Rev 10. The supplier checks both boards face up, with P3 seated in J3 above P2 in J2. Stop for a bent pin, offset row, gap or tilt.

With supply J1 on the left, J2 pin 1 is at the bottom. J2.6 supplies +5 V relative to J2.7, its ground return. Using J2.3 instead of J2.7 puts 10 V across that circuit. J2.9 and J2.1 span 30 V. Check polarity and the full voltage across the device on the unpowered diagram.

[Adapter requirements](manual/Theory-of-Operation.md#p7) · [Socket pin map](manual/Theory-of-Operation.md#p5) · [Top views of both boards](manual/Theory-of-Operation.md#rev-5-supply-top-silkscreen)

### 6. USB and other power sources can drive current through the outputs

A computer can power a controller through USB after the adapter comes out. U11 opposes reverse current on +5 V, but the board can still feed a lower-voltage USB source. Other rails have different protection. A signal wire can feed a chip whose own supply has shut down.

Teachers should trace every source and return, including the USB power wire (VBUS) and instrument grounds. Use one approved power source. Never parallel outputs, connect +5 V to USB power or use a computer to test reverse current. The resistive tester provides no evidence of safe operation with motors, coils or other loads that can return energy.

[+5 V protection and leakage](manual/Theory-of-Operation.md#p15) · [Power paths between circuits](manual/Theory-of-Operation.md#p39)

### 7. The tester can overload the supply

**Never turn on all eleven switches or combine masks.** At nominal values, all switches together draw a calculated 19.72 W. With voltage magnitudes 5% high, ceramic resistances 5% low and chip resistances 1% low, that rises to 22.86 W. The output limit is below 20 W.

| Rev B mask | Switches in the supplier’s test sequence | Nominal load | Cold load at adverse tolerances |
|---|---|---:|---:|
| Base | S6, S4, S7, S3, S9, S1, S10 | 13.69 W | 15.89 W |
| Analog | S3, S9, S1, S10, S2, S11 | 15.01 W | 17.40 W |
| Digital | S6, S4, S7, S3, S9, S1, S10, S5, S8 | 15.63 W | 18.13 W |

The [calculated loads](../rev5_tester_revB/verification/load-sets.csv) assume an intact return. A mask blocks switch travel but cannot interrupt current. The supplier must verify the ON direction electrically for every switch. ON joins pins 2 and 3. All switches must be OFF between sets. Follow the [bench procedure](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=12) before changing masks. Never add a breadboard load to a tester profile.

### 8. The fuses and indicator lights cannot enforce the test limits

The +5 V electronic fuse U11 has a typical calculated limit near 1.52 A. The initial external test ceiling on that rail is 0.50 A. A small circuit can fail before protection acts. Red LED8 reports certain faults at U8 on the shared +15 V and +12 V branch. It can stay dark if TP5 loses power. Green lights cannot confirm the voltage at the far end of a lead.

The supplier must meet all of these [power and current limits](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=12) with margin for measurement error.

- Keep measured input below 30 W and total output below 20 W. At 12.00 V, 2.50 A already reaches 30 W.
- Allow at most 500 mA on each 15 V or 5 V rail of either sign, 100 mA on each 12 V rail and 250 mA on +3.3 V.
- Add current magnitudes within each shared pair. Keep each sum below 1 A for +15 V and +12 V, −15 V and −12 V, and +5 V and +3.3 V.

Never increase a current limit to force startup, bypass a fuse or test protection with a short.

[U11 current setting](manual/Theory-of-Operation.md#p15) · [U8 fault lamp](manual/Theory-of-Operation.md#p17)

## Readings that can hide a problem

### 9. A correct meter reading can hide a startup fault or a brief voltage dip

Never hot-plug the adapter. In the Rev 5 [Base LTspice model](simulation/ltspice/base.cir), the charged adapter capacitor supplies a [22.98 A pulse at 6.23 µs](manual/Theory-of-Operation.md#p76) through the input path even with Q1 off. That prediction depends on the modeled adapter and cable. The supplier must verify startup with the intended adapter and cable.

The ±12 V regulators need enough input voltage throughout each ripple cycle. A steady meter display can miss the worst point. The supplier’s [oscilloscope check](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=18) requires TP6 above +14.5 V and capacitor C38 pad 2 below −14.5 V, both relative to output ground. A peak of −14.3 V fails.

### 10. Opposite currents can hide the load on the tester

For S7, the supplier uses the signed voltage at TST17 minus the signed voltage at TST10, both measured relative to TST3. With −4.99 V and +0.01 V, tester R9 sees −5.00 V. The current magnitude at 22.0 Ω is about 227 mA. The engineer uses the [measured branch resistance](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=6) and accounts for heating.

Equal positive and negative currents can cancel at P3 while both resistors dissipate heat. Add the power drawn from each rail using voltage and current magnitudes. A low return voltage cannot establish total power.

[Signed readings and power calculations](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=12) · [Fault isolation](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf#page=21)

## What I would improve first

I would start with the [tester guard and supports](manual/Theory-of-Operation.md#p44). Close the side gaps that admit fingers and leads, then verify airflow, clip clearance and temperatures with each mask. Next I would evaluate a keyed connector that keeps P2 and P3 aligned and a way to prevent loading until the return passes an independent check. A zero reading at TST10 alone cannot do that job.

On the supply, I would mark TP4 as ground more prominently and distinguish it from tester TST4. I would measure [D1 heating and input surge](manual/Theory-of-Operation.md#p77) with the intended adapter before changing the input circuit. These proposals do not change the existing boards or their test limits.
