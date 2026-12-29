# Rev 7 supplier qualification

Engineering hold. No measurements are recorded. Only the supplier's qualified test engineer may conduct the following tests under an approved test plan.

## Before applying power

Use the [Rev 7 manual](../manual/Theory-of-Operation.pdf) and [assembly requirements](../jlcpcb/README.md). Keep protective earth intact. Use isolated DC equipment, appropriately rated differential probes, a guarded test fixture and a current limit independent of the board.

**Before touching wiring or moving SW2**, turn SW1 and the loads off, deenergize the source, unplug J1 and remove USB and every external source. Verify TP1, C61, C70, AUX5 and the switched input relative to TP2. Check TP3, C64 and every output relative to TP4. Wait for all magnitudes below 0.5 V and a cool load bank. Never discharge by shorting.

Stop on sustained current limiting, unexpected output, oscillation, wrong sign, uncontrolled restart, smoke, thermal cycling under normal load, a board temperature of 60 °C or any lower applicable part limit. Do not rewire under power, apply a blind short or test on live mains.

| Record | Supplier entry |
|---|---|
| Unit, board lot and date | |
| Engineer and test plan | |
| Adapter, lead and plug | |
| Instruments and calibration | |
| Ambient, airflow, guard and supports | |
| Approved limits and uncertainty | |
| Net test, inspection and photos | |

Confirm all polarities, the contact matrix, ground isolation, mounting clearances and shunt sense pickup at both resistor pads. Verify the nine U12 pad vias, U23 pin 2 via and SW2 positions. Confirm U24 through U27 pin 2 connects only to its respective local return. Confirm that SW3 returns freely. Start with SW1 off and the isolated source at 0 V, limited to 0.10 A. Raise it slowly to 19 V and verify AUX5. Stop for sustained limiting or heating. Use a reviewed current budget before enabling the bus.

## Trip qualification by rail and setting

Copy this page for each setting. Use a controlled, current-limited ramp from zero. Establish an independent ceiling and exposure time within component limits before testing. Confirm that known safe loads run and that a fault on each rail sets its own red light and shuts down all eight outputs. The calculated thresholds are estimates. Agree on measured acceptance bands before any release.

| SW2 position | Unit and conditions |
|---|---|
| 25, 50, 100 or 500 mA | |

| J2 | LED | Trip mA | Peak mA | Delay µs | Decay ms | Reset |
|---|---|---|---|---|---|---|
| 9 | LED10 | | | | | |
| 8 | LED11 | | | | | |
| 7 | LED12 | | | | | |
| 6 | LED13 | | | | | |
| 4 | LED14 | | | | | |
| 3 | LED15 | | | | | |
| 2 | LED16 | | | | | |
| 1 | LED17 | | | | | |

Attach current and voltage traces, load slope and integrated fault energy. Record AUX5, V_ZERO and THRESH relative to TP2. Measure sensor supply and REF relative to each pin 2 through startup, inhibit and shutdown. Verify trip repeatability at room temperature and after thermal soak, including the lowest range. Check shared trace resistance, false triggering on capacitive loads and the inhibit delay at each converter. Verify bias margin with multiple fault LEDs and optocouplers on.

With the fixture intact, verify fault retention after removing electronic load demand, holding SW3, releasing SW3, restarting into limited overload and interrupting bias. Confirm a held button cannot energize the outputs. Check brownout, thermal restart and loss of fault memory. Verify D50 through D53 clamp voltage and leakage on a separate limited fixture. Do not reverse power J2.

## Thermal switches and automatic restart

Apply the isolation, stop and discharge rules on page 1. Check each unpowered board against the [pin table](thermal-switches.csv). Confirm U14, U15 and U16 pins 1 and 2 connect to GND_IN, pin 3 to ENABLE, and pins 4, 5 and 6 to THERM_BIAS. Verify the signal path to U12 and the absence of bridges between these nets.

Verify switching temperatures on a separate, guarded, temperature-controlled fixture with the actual sensors before assembly. Keep the power board below its 60 °C stop limit. Track each part to its installation site. Record calibrated temperatures, local bias, ramp rate, dwell, measurement uncertainty and observed hysteresis. Use the [TMP302A data sheet](https://www.ti.com/lit/ds/symlink/tmp302.pdf) for limits. The nominal thresholds are 60 °C rising and 50 °C falling.

| Sensor | Trip °C | Release °C | Bias V | Hyst. °C | Record | Result |
|---|---|---|---|---|---|---|
| U14 | | | | | | |
| U15 | | | | | | |
| U16 | | | | | | |

On the assembled unit use an isolated, current-limited fixture with no external load. With power disconnected fit a controlled open-drain emulator on ENABLE relative to TP2. Connect only after confirming its limits. Use two independently controlled sinks to check overlapping trips. Never drive ENABLE high or bypass a sensor.

With the guard in place, verify that either sink inhibits U12. Release the first sink while the second holds the bus off. After the final release, verify automatic restart with SW1 on and no fault. Confirm SW1 off or a stored overcurrent fault prevents restart. Retain voltage and current traces. This checks the common shutdown path. It cannot establish sensor temperature accuracy.

Record any exclusions and a proposed equivalent test for review. Do not release hardware with missing thermal evidence. Disconnect all sources and verify discharge before removing the fixture.

## Input, loaded output and temperature

Capture J1 current, F1, D2, L7, R56, R57, Q2, SYS_IN, U12, C61, C70, the bus, TP5 and TP6 at startup, controlled interruptions and shutdown. Use an automated protected fixture. Record peak current, voltage, pulse width, energy, ringing, adapter recovery and cable impedance. Compare with component pulse, bias, saturation and thermal limits.

Copy this page for idle, Base, Analog, Digital, four positive, four negative and eight simultaneous loads. Never plug Rev B directly into J2. Verify thirteen cable contacts, both sense nodes, the separate P3 return and eleven branch resistances before using the optional tester. Use independent loads for all eight outputs.

| J2 | Target | Actual V | Load mA | Ripple mV | Valley V | Peak °C |
|---|---|---|---|---|---|---|
| 9 | +15 V | | | | | |
| 8 | +12 V | | | | | |
| 7 | +5 V | | | | | |
| 6 | +3.3 V | | | | | |
| 5 | GND | | | | | |
| 4 | -3.3 V | | | | | |
| 3 | -5 V | | | | | |
| 2 | -12 V | | | | | |
| 1 | -15 V | | | | | |

Measure each pin relative to TP4 and at the load relative to its return. Record J2.5 drop, ripple bandwidth and signed current. At 30 °C in still air, test the assembled unit with its guard. Log both faces, U12, U35, R250, R251, converters, inductors, jacks, shunts and U14 through U16. Stop on any thermal trip. Record equilibrium only if stable. Attach thermal images and contact measurements with uncertainty.

Require eight continuous 500 mA loads, no shutdown and a peak board temperature below 60 °C including uncertainty. A failed run remains on hold. Attach the test duration, equilibrium criterion, input and output power, measured limits, exceptions and signed disposition.
