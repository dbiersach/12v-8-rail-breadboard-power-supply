# Rev 10 classroom guide to known limitations

**Student use is on hold.** Rev 10 is a frozen 19 V prototype. The supplier must qualify each complete unit with its adapter, guard, heatsinks and leads. A teacher needs the signed [unit limits and restrictions](output/pdf/Rev10-Bench-Test-Guide.pdf#page=23) before approving any experiment. No continuous load, classroom temperature range or guaranteed fault survival has been established.

**If power disappears, a red light comes on, something smells hot or a lead comes loose, stop.** Keep your hands off the board and wiring. Alert the teacher. Do not press RESET, change the range or reconnect a loose lead. Power can return by itself.

The list ranks hazards by their possible consequences. It does not estimate how often they occur. The numerical examples come from simulations unless identified as calculations or project limits.

## Critical hazards

### 1. A dark board can restart without warning

SW1 leaves the input and auxiliary circuits connected to the adapter. A thermal shutdown can clear as the board cools. With SW1 on and no latched fault, the outputs can return when the last temperature switch releases near 50 °C. The adapter can also retry after an overload. An external circuit can keep a rail live with J1 disconnected.

**Students** should leave the entire setup untouched after a shutdown. **Teachers** should stop the session, isolate every energy source under the lab procedure and keep the unit out of service until the cause is known. A qualified person must verify discharge with the approved fixture before anyone changes wiring, probes or SW2. The supplier procedure requires every listed voltage magnitude below 0.5 V and safe handling temperatures. A dark LED and a time delay cannot confirm either condition.

[Shutdown and reset](manual/Theory-of-Operation.md#shutdown-reset-and-automatic-restart) · [Isolation and discharge requirements](output/pdf/Rev10-Bench-Test-Guide.pdf#page=1)

### 2. The board can be too hot to touch before it shuts down

The four switches sense nearby copper. They can miss a hot converter, exposed metal or an underside heatsink. With the guard modeled at 30 °C ambient and ten 500 mA loads, the hottest board location reaches 59.8 °C while the warmest sensor pad reaches only 47.2 °C. The nominal shutdown setting is 60 °C. This is a stress calculation, not a permitted load.

**Students** should never check temperature by touch or cover the vents. **Teachers** should withdraw a unit with a loose heatsink, damaged bond, missing guard, unstable base or blocked airflow. The supplier must measure accessible surfaces, including underneath. The project uses a provisional 43 °C stop including uncertainty for surfaces students can hold. Lower applicable limits take precedence. A passing sensor test does not qualify touch temperatures.

[Installed heatsink results](simulation/lm76003/installed_sinks.csv) · [Hot spots and sensor readings](simulation/thermal/sensor_sites/README.md) · [Contact limits](output/pdf/Rev10-Bench-Test-Guide.pdf#page=24)

### 3. A second source can damage the supply even when it is off

A USB-powered controller, charged capacitor, external supply or signal source can drive power back through a rail or a connected device. The current monitors look for forward overloads. Reverse current can heat a diode or feed the converter bus without lighting a red LED.

On J6.3, a reversed 5 V source through 1 Ω with Rev 10 off gives a modeled peak of 19.76 mA at a U23 input. [TI specifies 5 mA](https://www.ti.com/lit/ds/symlink/ina210.pdf) for pin voltages outside the stated range. On J6.1, reversed power can put the supply and reference pins of U24 below its local ground. The models cannot predict whether either chip survives.

**Students** must use only the approved setup, including USB and instrument connections. Never join supplies or parallel outputs. **Teachers** should trace every possible source and return before approving the experiment. Quarantine any unit exposed to reverse power, even if its lights appear normal. Never demonstrate this fault on a board.

[J6 monitor fault study](simulation/ltspice/j6_flyback/monitor/README.md) · [Reverse current paths](manual/Theory-of-Operation.md#external-power-and-j6-flyback)

### 4. A grounded instrument can short a negative rail or hide a broken return

All five center contacts share ground. Many bench oscilloscopes connect their probe ground clips to protective earth. A clip on a negative rail can short that rail through a second grounded instrument. A USB cable or scope lead can also carry current around a broken return. The circuit may appear to work until someone removes that cable.

**Students** must leave probe connections as approved. Never defeat protective earth. **Teachers** should identify the return path for every instrument and require an approved differential measurement where necessary. The supplier checks each center return independently with power removed and parallel paths excluded. Never pull a return lead under power to demonstrate this.

[Socket and return checks](output/pdf/Rev10-Bench-Test-Guide.pdf#page=5) · [Tektronix guidance on grounded instruments](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection)

## High risk of equipment damage

### 5. The outer contacts apply twice the voltage printed beside a socket

With J1 on the left and components facing you, pin 3 is positive, pin 2 is common and pin 1 is negative. J4.3 relative to J4.2 is +9 V. J4.3 relative to J4.1 is 18 V. The outer contacts of J2 span 30 V. The sockets do not prevent a jumper from landing on the wrong pin.

**Students** should identify both supply and return on the unpowered wiring diagram. **Teachers** should check the device’s total supply rating and polarity. For a +9 V circuit, J4.3 supplies the circuit and J4.2 carries the return. Leave J4.1 unused. The 19 V adapter belongs to Rev 10 only. Never use the Rev B tester on Rev 10.

[Socket diagram and all five voltage spans](manual/Theory-of-Operation.pdf#page=16)

### 6. SW2 cannot cap instantaneous current or protect every component

SW2 selects one threshold for all ten channels. The nominal static crossings are about 27, 54, 107 and 541 mA for the 25, 50, 100 and 500 mA labels. Current can rise farther during the shutdown delay. A capacitor on the breadboard can discharge into a fault without sending that current through the board’s sensing resistor.

**Students** must never test protection with a short or increase the setting to get past a trip. **Teachers** should approve the lowest verified setting compatible with the experiment and account for stored energy. For example, 47 µF charged to 12 V stores 3.38 mJ. A fragile device can fail before the supply switches off.

[Threshold calculation and ramp model](manual/Theory-of-Operation.md#how-sw2-sets-the-overload-threshold) · [Charging and stored energy](output/pdf/Rev10-Bench-Test-Guide.pdf#page=26)

### 7. The two flyback diodes cover only a closed path at J6

D55 and D56 give a winding a path for current after shutdown while both leads and the corresponding fuse remain intact. A loose lead or open fuse breaks the loop. A spinning motor can generate voltage of the normal polarity and feed energy back. The other sockets do not have this J6 arrangement.

**Students** must keep motors, relay coils, solenoids and other inductive loads off Rev 10. **Teachers** should use equipment designed and qualified for those experiments. A diode at J6 cannot protect every switch or connection on a breadboard.

[Flyback paths and limitations](simulation/ltspice/j6_flyback/README.md)

## Common causes of misleading results

### 8. A small load can trip all ten rails at startup

A discharged capacitor can draw more current during startup than the circuit uses afterward. A single channel can shut down the entire board. At the 25 mA setting, 10 µF alone can cross the threshold on +12 V and all five negative rails. With 10 µF and 20 mA per rail, the ten-rail model predicts five crossings at 50 mA and none at 100 mA. A separate -15 V model crosses at 100 mA with 12 µF and 20 mA under unfavorable conditions. A crossing may or may not latch.

**Students** should report which lights came on and leave the setting alone. **Teachers** should specify the approved startup arrangement, capacitor tolerance, load and SW2 position together. Never use 100 mA as a universal workaround. A load that works after startup can prevent the board from starting when already connected. Delayed demand requires a prewired fixture. Never plug in a live lead.

[Startup cases and model limits](simulation/ltspice/startup/range100/README.md) · [Startup record](output/pdf/Rev10-Bench-Test-Guide.pdf#page=28)

### 9. A green light can stay on with no usable voltage at the load

The ON light draws current upstream of the shunt. A broken jumper or open return can leave the light on. A red light records a forward trip, but losing auxiliary power can erase that record. When all ten outputs disappear, the fault may be on a different socket.

**Students** should report the socket, the affected polarity and the lights they saw. **Teachers** should record the symptoms only when safe and withdraw the unit. The supplier checks both ends of each lead and the return separately. Never use SW3 to diagnose an unknown fault.

[Indicator and test point table](manual/Theory-of-Operation.md#how-to-read-the-two-lights-beside-each-pin)

### 10. Lead resistance, ripple and combined load can invalidate an experiment

At 500 mA, another 10 mΩ in the complete supply and return loop costs 5 mV. That equals the modeled margin left on +3.3 V in one high-resistance load step. Long leads also worsen fast transients. Adding capacitance can reduce the voltage swing but increase startup current.

**Teachers** should specify the approved lead set, per-rail loads, combined power and ambient limit. Ten 500 mA loads are a stress case. A precision op-amp experiment also needs measured ripple and noise over the relevant bandwidth. The adapter’s 4.74 A rating does not establish any output rating.

[Voltage at the experiment](manual/Theory-of-Operation.md#voltage-at-the-experiment) · [Load-step evidence](simulation/ltspice/rail_steps/README.md) · [Unit disposition](output/pdf/Rev10-Bench-Test-Guide.pdf#page=23)

## What I would change in Rev 11

Keep the 185 × 115 mm outline as the starting constraint. These are proposals for evaluation. None is fitted to Rev 10. I would compare each candidate against the frozen board before changing the layout.

| Priority | Proposed change | How to decide |
|---|---|---|
| 1. Prevent an unexpected restart | Evaluate routing the thermal fault into the existing shutdown memory. Require a deliberate reset after cooling. Check whether loss and return of auxiliary power could defeat the lockout. | Reject any design that restarts into an uncleared fault or delays the initial shutdown. Verify all four sensors, loss of input and a held reset. |
| 2. Reduce contact and wiring hazards | Keep the guard and fin clearance. Evaluate a keyed three-wire lead with clear +, COM and negative markings at both ends. Print the outer-pin voltage beside each socket. | Verify that the guard prevents access to hot metal without reducing airflow. Test connector fit, lead resistance and retention. Moving the sensors alone gained about 1 °C in the open-air model. |
| 3. Protect the supply from external energy | Evaluate a small, separately protected experiment interface for loads that can return energy. Test J6 first, including the negative monitor’s local supply. Price the interface separately before considering ten on-board channels. | Require evidence for both polarities, power off, sustained backfeed, fuse heating and winding release. Check voltage drop, noise, ripple and trip accuracy. The [resistor and shunt trial](simulation/ltspice/j6_flyback/monitor/README.md) leaves too little voltage margin. |
| 4. Reduce startup trips without hiding a short | Measure the actual rail rise and latch timing. Evaluate controlled charging only on channels where the measured problem warrants it. Keep the four settings and active overload detection. | Compare tolerance extremes, unequal rail rise, short-circuit energy and false trips. Reject a blanket startup delay or a higher default threshold that weakens protection. |

I would put the first prototype effort into the restart lockout and the guard. They address hazards students cannot reliably detect from the LEDs. I would require an installed cost and a measurable improvement before adding circuitry to every rail.
