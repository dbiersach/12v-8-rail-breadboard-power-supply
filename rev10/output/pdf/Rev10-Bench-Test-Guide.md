# Rev 10 bench test guide and unit record

## Unit record and stop conditions

The supplier’s test engineer keeps one record per unit. Complete pages 1, 2 and 25 before page 3. Install all supports. Review pages 4 and 24 to 29 before load tests. Explain skipped checks. A blank never means pass. Student use remains on hold pending qualification.

For advanced tests, use a separate Mean Well GST90A19-P1M (19 V DC, 4.74 A, 90 W) and grounded US cord. Record the ID. The adapter can restart automatically.

| Record | Reading or evidence |
|---|---|
| Unit ID, lot and board revision |   |
| Operator, date and location |   |
| Adapter ID, cord and source ID |   |
| Meters, scope and load IDs |   |
| Calibration and uncertainty |   |
| Approved limits and plan ID |   |
| Support height, gap and ambient |   |

### Isolation and discharge before every change

Turn SW1 and all loads off. Deenergize the isolated DC source. Unplug J1 and disconnect USB, signal sources, batteries and other energy feeds. Keep protective earth intact. No live mains work, powered rewiring, parallel supplies, reverse feeding or blind shorts.

Use the preconnected insulated measurement fixture. Check TP1, C61, C70, AUX5 and the switched input relative to TP2. Check TP3, C64, all ten reservoirs and every socket rail relative to TP4. Check both sides of any open fuse and any external storage. Wait for every magnitude below 0.5 V and cool loads. Never short a capacitor to discharge it.

### Stop and isolate

**Stop for sustained current limiting, a wrong sign, missing or excessive voltage, oscillation, smoke, unexpected restart, unstable contacts, thermal cycling under normal load or abnormal heating. Stop at 60 °C on the board or any lower applicable limit. Never bypass protection.**

Capture any red lights before power removal only if safe. Record the cause and quarantine the unit. Restart requires a reviewed remedy and a fresh unpowered inspection. Thermal shutdown can clear automatically. SW1 alone leaves live circuitry.

**Burn risk. Apply page 24 limits. Disconnect and allow cooling before handling.**

## Incoming inspection and all 15 contacts

Apply page 1. With J1 at left, check polarity and all 417 soldered parts against the BOM and placement list. Verify R55 (5.36 kΩ, 1%, C25973), R118 (23.2 kΩ), R122 (39 Ω, C4311743), R123 (178 Ω, C861166) and C324/C325 (22 µF). Require 0.1% and ±25 ppm/°C for R118, R122 and R123. Check 10 µH C408487 at L1, L4, L9 and L10, 10 µH C408516 at L7 and 15 µH C151872 at L2, L3, L8, L11, L12 and L13. Verify the 19 V DC, 4.74 A legend, J1 center to pin 1, sleeve to GND_IN, F1 continuity, SW1 travel, all SW2 taps and SW3 return.

Check J1 with a 5.5 × 2.5 mm center-positive fixture plug. Secure the board on insulating supports. Keep the solder joints clear. Verify clearance and stability.

Measure from each pin 3 and pin 1 to its listed pad. Record resistance to TP4 separately for every pin 2. Compensate for lead resistance. Check for unintended bridges between adjacent contacts, between sockets and to mounting hardware. Allow capacitors to settle. Investigate ambiguous readings before power.

| Socket | 3 to pad | Ω | 2 to TP4 Ω | 1 to pad | Ω | Bridges? |
|---|---|---|---|---|---|---|
| J2 | TP15 |   |   | TP22 |   |   |
| J3 | TP16 |   |   | TP21 |   |   |
| J4 | TP32 |   |   | TP33 |   |   |
| J5 | TP17 |   |   | TP20 |   |   |
| J6 | TP18 |   |   | TP19 |   |   |

Verify six layers, 185 × 115 mm, four 3.5 mm holes and 20 mm socket spacing. Check epoxy fill and copper caps. Complete page 25 before power.

| Record | Reading or evidence |
|---|---|
| Board net test and fixture ID |   |
| Polarity and switches |   |
| AOI and X-ray evidence |   |
| Epoxy fill and copper cap inspection |   |
| Shunt and local ground checks |   |
| J1 fit and fixture isolation |   |
| Disposition and initials |   |

Inspect D55 and D56 bands on pad 1. Verify F13 and F14 continuity from J6.3 to D55 pin 1 and J6.1 to D56 pin 2.

Inspect U12 pad 25 and U4 and U6 pad 31. Verify isolation of all five negative local returns from hardware. L5 gives a DC path between TP2 and TP4. Check for a separate unintended bypass around the winding.

## Power-up and factory voltage screen

Apply page 1. With power removed, connect the insulated fixture. Leave loads off, SW2 at 25 mA and SW1 off. Start with an isolated DC bench source at 0 V and 0.10 A. Raise it slowly to 19 V. Stop for sustained limiting, output, wrong sign or heat.

**Check TP23 relative to TP29 and bus inhibition. Preconnect insulated U4 and U6 sensors. Apply page 24 stops. Set the approved startup limit before SW1 on. Log idle heat and all ten voltages. Stop for excessive rise.**

| Pin and target | Return pin | Actual V | Green ID / state | Red ID / state | Result |
|---|---|---|---|---|---|
| J2.3   +15 V | J2.2 |   |   |   |   |
| J2.1   -15 V | J2.2 |   |   |   |   |
| J3.3   +12 V | J3.2 |   |   |   |   |
| J3.1   -12 V | J3.2 |   |   |   |   |
| J4.3   +9 V | J4.2 |   |   |   |   |
| J4.1   -9 V | J4.2 |   |   |   |   |
| J5.3   +5 V | J5.2 |   |   |   |   |
| J5.1   -5 V | J5.2 |   |   |   |   |
| J6.3   +3.3 V | J6.2 |   |   |   |   |
| J6.1   -3.3 V | J6.2 |   |   |   |   |

Expect green on and red dark. Check LED8 separately. Hold for a wrong sign, fault, unexpected restart or output beyond ±5%. Isolate per page 1. For advanced testing, repeat this record separately with the adapter only after the polarity and voltage checks on page 22.

| Record | Reading or evidence |
|---|---|
| Source ID and signed plug V |   |
| J1 V, idle A and AUX5 V |   |
| Startup limit and trace ID |   |
| LED8, switches and final fit |   |
| Discharge and sign-off |   |

**Isolate and discharge per page 1. Return the bench record and photos. Hold failed units.**

## Equipment and load plan

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Use a guarded load bank with independent current and energy limits. Each channel must float as required and accept the intended polarity. Verify common-mode ratings and check isolation from chassis, USB, the source and other channels. Use insulated differential probes. Keep protective earth intact.

For positive loads, the load input goes to pin 3 and returns to pin 2. For negative loads, its positive input goes to pin 2 and its negative input to pin 1. Use only loads specified for that connection. The signed voltmeter always reads the rail relative to pin 2. Never connect an ordinary common-negative load bank across these outputs.

The Rev 5 supply’s Rev B load tester has a different connector layout. The ten-channel procedure uses independent loads. Obtain a factory-assembled, verified fixture if the available equipment cannot connect directly. Never attach loads to probe pads or change a jumper, switch range or probe under power.

### Set acceptance limits before measurements

Enter the experiment’s allowed voltage error, ripple bandwidth and ceiling, transient excursion and recovery time, trip bands, fault exposure, temperature and uncertainty. A blank or unsupported limit leaves that test open. Apply the stricter of the test plan and the part rating.

| Record | Reading or evidence |
|---|---|
| Isolation and fixture evidence |   |
| Current ceiling and time cutoff |   |
| Voltage limits and overshoot |   |
| Ripple limit and bandwidth |   |
| Trip tolerances and ramp rate |   |
| Temperature limits and margins |   |
| Equilibrium and dwell criterion |   |
| Load and return ratings |   |
| Capture files and instruments |   |

## Return paths, contacts and test pads

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Repeat the continuity matrix on page 2 after transport. Verify the external lead ratings, mating size and termination. Require at least 1 A continuous per individual terminated lead. Check the breadboard rating separately. Use one center lead per active cluster. Do not concentrate a possible 2.5 A imbalance on one jumper.

Apply each polarity separately using the guarded load plan, increasing only to the approved magnitude. Record V(load common) minus V(TP4) and the hottest contact rise above ambient. Positive-only current should raise the remote return. Negative-only current should lower it.

| Socket | + load mA | Drop mV | - load mA | Drop mV | Rise °C | Result |
|---|---|---|---|---|---|---|
| J2 |   |   |   |   |   |   |
| J3 |   |   |   |   |   |   |
| J4 |   |   |   |   |   |   |
| J5 |   |   |   |   |   |   |
| J6 |   |   |   |   |   |   |

Repeat with the positive and negative loads matched. An apparently small return drop does not prove continuity. Open both electronic loads and isolate before checking the physical path. Compare contact drop and wire drop separately. Stop for heating, intermittent contact or movement.

### Fixture loading and traceability

Compare each of the 33 probe pads with the map and continuity record. Confirm TP2 to TP29. Check openings, plating, lack of paste, probe spacing and contact pressure. Check that attaching the monitor does not shift THRESH or alter startup timing.

| Record | Reading or evidence |
|---|---|
| Lead lot and contact dimensions |   |
| Matched-load return results |   |
| Probe fit and open checks |   |
| Baseline versus fixture |   |
| Discharge, deviations and result |   |

## Bias, startup and line variation

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Repeat page 3 before loading. In the fixed guarded fixture, capture SW1 off, startup, idle, turn-off and loss of input. Reference inlet to TP2, logic to TP29 and bus to TP4. Record delay, ringing and extrema. Use rated differential probes. Preserve protective earth.

| Location | Reference | Idle V | Min V | Max V | Timing / trace |
|---|---|---|---|---|---|
| TP1 fused |   |   |   |   |   |
| C61 / C70 |   |   |   |   |   |
| Q2 source / drain |   |   |   |   |   |
| U12 output |   |   |   |   |   |
| TP3 bus |   |   |   |   |   |
| TP5 / TP6 |   |   |   |   |   |
| TP23 AUX5 |   |   |   |   |   |
| TP24 V_ZERO |   |   |   |   |   |
| TP25 THRESH |   |   |   |   |   |
| TP26 RESET_N |   |   |   |   |   |
| TP27 KILL |   |   |   |   |   |
| TP28 ENABLE |   |   |   |   |   |

Use separate captures for paired entries. Near 5.00 V AUX5, expect TP24 near 0.996 V. Verify supervisor delay and clean startup. Check that SW1 off leaves bias present while the bus decays. Compare the bench source and GST90A19-P1M after isolation per page 1.

| Record | Reading or evidence |
|---|---|
| J1 peak A, time and energy |   |
| Q2 gate, L7, R56 and R57 |   |
| U12 limit, startup and evidence |   |

## Controlled dips and recovery

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Use a programmable isolated DC source or a qualified interruption fixture. Use approved voltage and timing bounds only. Never make contact bounce by hand. Begin unloaded. Repeat with an approved load only after reviewing peak and pulse energy. Stop immediately for collapse or thermal cycling.

Capture J1, SYS_IN, U12, TP3 and the ten rails together where possible. Measure L7 peak current, D2 clamp voltage, gate discharge, peak resistor voltage and duration. For R56 and R57 integrate measured voltage squared divided by the actual resistance over the pulse. Compare with the repetitive pulse curves.

| Event | Input V | Min bus V | Peak A | Width µs | Trace / result |
|---|---|---|---|---|---|
| Cold connection |   |   |   |   |   |
| SW1 turn-on |   |   |   |   |   |
| Approved line dip |   |   |   |   |   |
| Input interruption |   |   |   |   |   |
| Residual charge |   |   |   |   |   |
| Restoration |   |   |   |   |   |
| SW1 turn-off |   |   |   |   |   |
| Source removal |   |   |   |   |   |

R55 sets U12 near 3.36 A. Its latch and the adapter’s automatic retry can behave differently. Use a programmable DC source for dips. Never force a fault, interrupt mains or set 4.74 A as a board test limit. Stop for sustained limiting, cycling or lost regulation.

| Record | Reading or evidence |
|---|---|
| Source resistance and cable |   |
| Adapter ID and isolation |   |
| R56 / R57 pulse energy |   |
| D2, L7 and Q2 margin |   |
| Result and exceptions |   |

## Reservoirs, shunts and measurement errors

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Record one approved load condition. Use TP4 as reference for raw and output pads. Measure directly across each shunt with the positive probe on pin 1 for positive rails and pin 2 for negative rails. Compare with the differential reading across INA214C pins 4 and 5.

| Rail | Pads, raw / out | Raw V | Out V | Shunt mV | IC mV | Error µV |
|---|---|---|---|---|---|---|
| J2.3   +15 V | TP7 / TP15 |   |   |   |   |   |
| J2.1   -15 V | TP14 / TP22 |   |   |   |   |   |
| J3.3   +12 V | TP8 / TP16 |   |   |   |   |   |
| J3.1   -12 V | TP13 / TP21 |   |   |   |   |   |
| J4.3   +9 V | TP30 / TP32 |   |   |   |   |   |
| J4.1   -9 V | TP31 / TP33 |   |   |   |   |   |
| J5.3   +5 V | TP9 / TP17 |   |   |   |   |   |
| J5.1   -5 V | TP12 / TP20 |   |   |   |   |   |
| J6.3   +3.3 V | TP10 / TP18 |   |   |   |   |   |
| J6.1   -3.3 V | TP11 / TP19 |   |   |   |   |   |

At 100 mA the ideal drop is +5 mV. At 500 mA it is +25 mV. Log instrument zero and shunt tolerance. A 50 µV discrepancy corresponds to 1 mA. Check copper pickup, thermoelectric error, loading and offset before attributing a discrepancy to the amplifier.

Measure each monitor’s pin 3 and pin 1 relative to its own pin 2 during startup, inhibit, reset and shutdown. Check supply, reference, input and output bounds. Log all five negative clamp inputs over temperature with an isolated, energy-limited fixture. Do not force a voltage into a socket.

| Record | Reading or evidence |
|---|---|
| Load, zero and uncertainty |   |
| Negative span and REF margins |   |
| Clamp and temperature records |   |
| Discharge and result |   |

## Unloaded output baseline

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Keep electronic demand at zero. Check all ten readings and the five returns. Repeat on each range and attach the four traces.

Save a copy for each load step. Start unloaded, then increase demand in small steps under the independent limits on page 4. Select SW2 only with power removed. Never force a target through a trip. Measure the signed socket voltage against its center pin and the load against the remote return.

| Socket | mA | Pin V | Load V | mV p-p | Valley V | Peak °C |
|---|---|---|---|---|---|---|
| J2.3   +15 V |   |   |   |   |   |   |
| J2.1   -15 V |   |   |   |   |   |   |
| J3.3   +12 V |   |   |   |   |   |   |
| J3.1   -12 V |   |   |   |   |   |   |
| J4.3   +9 V |   |   |   |   |   |   |
| J4.1   -9 V |   |   |   |   |   |   |
| J5.3   +5 V |   |   |   |   |   |   |
| J5.1   -5 V |   |   |   |   |   |   |
| J6.3   +3.3 V |   |   |   |   |   |   |
| J6.1   -3.3 V |   |   |   |   |   |   |

Use a short differential probe connection. Record bandwidth, coupling, probe attenuation and noise floor. Report the signed voltage closest to zero as the valley. Capture overshoot separately. Calculate socket watts as the sum of signed volts times signed load amperes. Use positive current leaving the board.

| Record | Reading or evidence |
|---|---|
| SW2, load ID and dwell |   |
| J1 V, A, W and socket W |   |
| Bandwidth, overshoot, recovery |   |
| Trace IDs and disposition |   |

## The 9 V socket under load

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Load J4.3 and J4.1 independently, then together. Use J4.2 for the return. Leave the other sockets unloaded. Compare the two signs and log the 18 V outer span at idle.

Save a copy for each load step. Start unloaded, then increase demand in small steps under the independent limits on page 4. Select SW2 only with power removed. Never force a target through a trip. Measure the signed socket voltage against its center pin and the load against the remote return.

| Socket | mA | Pin V | Load V | mV p-p | Valley V | Peak °C |
|---|---|---|---|---|---|---|
| J2.3   +15 V |   |   |   |   |   |   |
| J2.1   -15 V |   |   |   |   |   |   |
| J3.3   +12 V |   |   |   |   |   |   |
| J3.1   -12 V |   |   |   |   |   |   |
| J4.3   +9 V |   |   |   |   |   |   |
| J4.1   -9 V |   |   |   |   |   |   |
| J5.3   +5 V |   |   |   |   |   |   |
| J5.1   -5 V |   |   |   |   |   |   |
| J6.3   +3.3 V |   |   |   |   |   |   |
| J6.1   -3.3 V |   |   |   |   |   |   |

Use a short differential probe connection. Record bandwidth, coupling, probe attenuation and noise floor. Report the signed voltage closest to zero as the valley. Capture overshoot separately. Calculate socket watts as the sum of signed volts times signed load amperes. Use positive current leaving the board.

| Record | Reading or evidence |
|---|---|
| SW2, load ID and dwell |   |
| J1 V, A, W and socket W |   |
| Bandwidth, overshoot, recovery |   |
| Trace IDs and disposition |   |

## Five positive loads

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Load each pin 3 through its own pin 2. Leave pin 1 open. Log all return drops. During the approved page 7 dip, capture J6.1 relative to J6.2 and TP11 relative to TP4. Record the pre-dip mean, minimum and difference. The model predicts -3.343 V minimum relative to J6.2. Report any swing below the noise floor as unresolved.

Save a copy for each load step. Start unloaded, then increase demand in small steps under the independent limits on page 4. Select SW2 only with power removed. Never force a target through a trip. Measure the signed socket voltage against its center pin and the load against the remote return.

| Socket | mA | Pin V | Load V | mV p-p | Valley V | Peak °C |
|---|---|---|---|---|---|---|
| J2.3   +15 V |   |   |   |   |   |   |
| J2.1   -15 V |   |   |   |   |   |   |
| J3.3   +12 V |   |   |   |   |   |   |
| J3.1   -12 V |   |   |   |   |   |   |
| J4.3   +9 V |   |   |   |   |   |   |
| J4.1   -9 V |   |   |   |   |   |   |
| J5.3   +5 V |   |   |   |   |   |   |
| J5.1   -5 V |   |   |   |   |   |   |
| J6.3   +3.3 V |   |   |   |   |   |   |
| J6.1   -3.3 V |   |   |   |   |   |   |

Use a short differential probe connection. Record bandwidth, coupling, probe attenuation and noise floor. Report the signed voltage closest to zero as the valley. Capture overshoot separately. Calculate socket watts as the sum of signed volts times signed load amperes. Use positive current leaving the board.

| Record | Reading or evidence |
|---|---|
| SW2, load ID and dwell |   |
| J1 V, A, W and socket W |   |
| J6.1 mean, min V and Δ mV |   |
| Trace IDs, noise and result |   |

## Five negative loads

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Use the polarity and isolated connections on page 4. Load each pin 1 through its own pin 2. Monitor the unloaded positive outputs. Log J6.1 relative to J6.2 and the remote return. Check the least negative voltage and the drop from TP11 to TP19. At 500 mA, negative.cir predicts about -3.219 V relative to J6.2 in steady state.

Save a copy for each load step. Start unloaded, then increase demand in small steps under the independent limits on page 4. Select SW2 only with power removed. Never force a target through a trip. Measure the signed socket voltage against its center pin and the load against the remote return.

| Socket | mA | Pin V | Load V | mV p-p | Valley V | Peak °C |
|---|---|---|---|---|---|---|
| J2.3   +15 V |   |   |   |   |   |   |
| J2.1   -15 V |   |   |   |   |   |   |
| J3.3   +12 V |   |   |   |   |   |   |
| J3.1   -12 V |   |   |   |   |   |   |
| J4.3   +9 V |   |   |   |   |   |   |
| J4.1   -9 V |   |   |   |   |   |   |
| J5.3   +5 V |   |   |   |   |   |   |
| J5.1   -5 V |   |   |   |   |   |   |
| J6.3   +3.3 V |   |   |   |   |   |   |
| J6.1   -3.3 V |   |   |   |   |   |   |

Use a short differential probe connection. Record bandwidth, coupling, probe attenuation and noise floor. Report the signed voltage closest to zero as the valley. Capture overshoot separately. Calculate socket watts as the sum of signed volts times signed load amperes. Use positive current leaving the board.

| Record | Reading or evidence |
|---|---|
| SW2, load ID and dwell |   |
| J1 V, A, W and socket W |   |
| Bandwidth, overshoot, recovery |   |
| Trace IDs and disposition |   |

## Ten simultaneous loads

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

With power removed, select 500 mA. Test 19 V at J1 first. Record 400 and 500 mA per rail separately. Use the bench source for approved 18.24 and 19.76 V plug tests. The 18.05 V model before cable loss is a separate stress case. See page 22 for the paired adapter.

Save a copy for each load step. Start unloaded, then increase demand in small steps under the independent limits on page 4. Select SW2 only with power removed. Never force a target through a trip. Measure the signed socket voltage against its center pin and the load against the remote return.

| Socket | mA | Pin V | Load V | mV p-p | Valley V | Peak °C |
|---|---|---|---|---|---|---|
| J2.3   +15 V |   |   |   |   |   |   |
| J2.1   -15 V |   |   |   |   |   |   |
| J3.3   +12 V |   |   |   |   |   |   |
| J3.1   -12 V |   |   |   |   |   |   |
| J4.3   +9 V |   |   |   |   |   |   |
| J4.1   -9 V |   |   |   |   |   |   |
| J5.3   +5 V |   |   |   |   |   |   |
| J5.1   -5 V |   |   |   |   |   |   |
| J6.3   +3.3 V |   |   |   |   |   |   |
| J6.1   -3.3 V |   |   |   |   |   |   |

Use a short differential probe connection. Record bandwidth, coupling, probe attenuation and noise floor. Report the signed voltage closest to zero as the valley. Capture overshoot separately. Calculate socket watts as the sum of signed volts times signed load amperes. Use positive current leaving the board.

| Record | Reading or evidence |
|---|---|
| Source V, lead Ω, SW2, dwell |   |
| J1 V, A, W and socket W |   |
| TP3 min V and recovery time |   |
| Scope settings, traces, result |   |

## Load steps and cross-regulation

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

With connections fixed, step one electronic demand between approved values. Capture both signs of that pair and all idle outputs. Repeat one rail at a time. Attach before and after waveforms.

Save a copy for each load step. Start unloaded, then increase demand in small steps under the independent limits on page 4. Select SW2 only with power removed. Never force a target through a trip. Measure the signed socket voltage against its center pin and the load against the remote return.

| Socket | mA | Pin V | Load V | mV p-p | Valley V | Peak °C |
|---|---|---|---|---|---|---|
| J2.3   +15 V |   |   |   |   |   |   |
| J2.1   -15 V |   |   |   |   |   |   |
| J3.3   +12 V |   |   |   |   |   |   |
| J3.1   -12 V |   |   |   |   |   |   |
| J4.3   +9 V |   |   |   |   |   |   |
| J4.1   -9 V |   |   |   |   |   |   |
| J5.3   +5 V |   |   |   |   |   |   |
| J5.1   -5 V |   |   |   |   |   |   |
| J6.3   +3.3 V |   |   |   |   |   |   |
| J6.1   -3.3 V |   |   |   |   |   |   |

Use a short differential probe connection. Record bandwidth, coupling, probe attenuation and noise floor. Report the signed voltage closest to zero as the valley. Capture overshoot separately. Calculate socket watts as the sum of signed volts times signed load amperes. Use positive current leaving the board.

| Record | Reading or evidence |
|---|---|
| SW2, load ID and dwell |   |
| J1 V, A, W and socket W |   |
| Bandwidth, overshoot, recovery |   |
| Trace IDs and disposition |   |

## 25 mA overload and reset checks

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Select 25 mA with all sources removed. Verify the selected tap. At 5.00 V AUX5 the nominal THRESH is 1.131 V relative to TP29. Check the safe operating load first. See page 26 for capacitive loads. Use an independently limited ramp on one rail at a time. Keep the other demands at zero.

Set the ceiling and timeout from the approved plan before starting. End demand at the first trip or the ceiling. If the unit fails to trip, stop and record the failure. Never use the simulated trip current as a required test current. Record the actual red light, time to inhibit, energy and reset result.

| Pin | Expect | Trip mA | Red seen | Delay µs | Energy mJ | Reset |
|---|---|---|---|---|---|---|
| J2.3 | LED10 |   |   |   |   |   |
| J2.1 | LED17 |   |   |   |   |   |
| J3.3 | LED11 |   |   |   |   |   |
| J3.1 | LED16 |   |   |   |   |   |
| J4.3 | LED18 |   |   |   |   |   |
| J4.1 | LED19 |   |   |   |   |   |
| J5.3 | LED12 |   |   |   |   |   |
| J5.1 | LED15 |   |   |   |   |   |
| J6.3 | LED13 |   |   |   |   |   |
| J6.1 | LED14 |   |   |   |   |   |

Verify all ten outputs decay and the correct red light remains on with AUX5 present. Remove load demand electronically. With the guarded fixture unchanged, check SW3 hold and release, then restore zero demand. Integrate voltage times current to the end of the decay. Repeat at the approved warm condition.

| Record | Reading or evidence |
|---|---|
| V_ZERO, THRESH and AUX5 |   |
| Ramp rate, ceiling and timeout |   |
| All-rail decay and repeatability |   |
| Warm results and trace IDs |   |

## 50 mA overload and reset checks

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Select 50 mA with all sources removed. Verify the selected tap. At 5.00 V AUX5 the nominal THRESH is 1.266 V relative to TP29. Check the safe operating load first. See page 26 for capacitive loads. Use an independently limited ramp on one rail at a time. Keep the other demands at zero.

Set the ceiling and timeout from the approved plan before starting. End demand at the first trip or the ceiling. If the unit fails to trip, stop and record the failure. Never use the simulated trip current as a required test current. Record the actual red light, time to inhibit, energy and reset result.

| Pin | Expect | Trip mA | Red seen | Delay µs | Energy mJ | Reset |
|---|---|---|---|---|---|---|
| J2.3 | LED10 |   |   |   |   |   |
| J2.1 | LED17 |   |   |   |   |   |
| J3.3 | LED11 |   |   |   |   |   |
| J3.1 | LED16 |   |   |   |   |   |
| J4.3 | LED18 |   |   |   |   |   |
| J4.1 | LED19 |   |   |   |   |   |
| J5.3 | LED12 |   |   |   |   |   |
| J5.1 | LED15 |   |   |   |   |   |
| J6.3 | LED13 |   |   |   |   |   |
| J6.1 | LED14 |   |   |   |   |   |

Verify all ten outputs decay and the correct red light remains on with AUX5 present. Remove load demand electronically. With the guarded fixture unchanged, check SW3 hold and release, then restore zero demand. Integrate voltage times current to the end of the decay. Repeat at the approved warm condition.

| Record | Reading or evidence |
|---|---|
| V_ZERO, THRESH and AUX5 |   |
| Ramp rate, ceiling and timeout |   |
| All-rail decay and repeatability |   |
| Warm results and trace IDs |   |

## 100 mA overload and reset checks

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Select 100 mA with all sources removed. Verify the selected tap. At 5.00 V AUX5 the nominal THRESH is 1.531 V relative to TP29. Check the safe operating load first. See page 26 for capacitive loads. Use an independently limited ramp on one rail at a time. Keep the other demands at zero.

Set the ceiling and timeout from the approved plan before starting. End demand at the first trip or the ceiling. If the unit fails to trip, stop and record the failure. Never use the simulated trip current as a required test current. Record the actual red light, time to inhibit, energy and reset result.

| Pin | Expect | Trip mA | Red seen | Delay µs | Energy mJ | Reset |
|---|---|---|---|---|---|---|
| J2.3 | LED10 |   |   |   |   |   |
| J2.1 | LED17 |   |   |   |   |   |
| J3.3 | LED11 |   |   |   |   |   |
| J3.1 | LED16 |   |   |   |   |   |
| J4.3 | LED18 |   |   |   |   |   |
| J4.1 | LED19 |   |   |   |   |   |
| J5.3 | LED12 |   |   |   |   |   |
| J5.1 | LED15 |   |   |   |   |   |
| J6.3 | LED13 |   |   |   |   |   |
| J6.1 | LED14 |   |   |   |   |   |

Verify all ten outputs decay and the correct red light remains on with AUX5 present. Remove load demand electronically. With the guarded fixture unchanged, check SW3 hold and release, then restore zero demand. Integrate voltage times current to the end of the decay. Repeat at the approved warm condition.

| Record | Reading or evidence |
|---|---|
| V_ZERO, THRESH and AUX5 |   |
| Ramp rate, ceiling and timeout |   |
| All-rail decay and repeatability |   |
| Warm results and trace IDs |   |

## 500 mA overload and reset checks

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Select 500 mA with all sources removed. Verify the selected tap. At 5.00 V AUX5 the nominal THRESH is 3.699 V relative to TP29. Check the safe operating load first. See page 26 for capacitive loads. Use an independently limited ramp on one rail at a time. Keep the other demands at zero.

Set the ceiling and timeout from the approved plan before starting. End demand at the first trip or the ceiling. If the unit fails to trip, stop and record the failure. Never use the simulated trip current as a required test current. Record the actual red light, time to inhibit, energy and reset result.

| Pin | Expect | Trip mA | Red seen | Delay µs | Energy mJ | Reset |
|---|---|---|---|---|---|---|
| J2.3 | LED10 |   |   |   |   |   |
| J2.1 | LED17 |   |   |   |   |   |
| J3.3 | LED11 |   |   |   |   |   |
| J3.1 | LED16 |   |   |   |   |   |
| J4.3 | LED18 |   |   |   |   |   |
| J4.1 | LED19 |   |   |   |   |   |
| J5.3 | LED12 |   |   |   |   |   |
| J5.1 | LED15 |   |   |   |   |   |
| J6.3 | LED13 |   |   |   |   |   |
| J6.1 | LED14 |   |   |   |   |   |

Verify all ten outputs decay and the correct red light remains on with AUX5 present. Remove load demand electronically. With the guarded fixture unchanged, check SW3 hold and release, then restore zero demand. Integrate voltage times current to the end of the decay. Repeat at the approved warm condition.

| Record | Reading or evidence |
|---|---|
| V_ZERO, THRESH and AUX5 |   |
| Ramp rate, ceiling and timeout |   |
| All-rail decay and repeatability |   |
| Warm results and trace IDs |   |

## Fault retention and restart behavior

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Use the prewired electronic load and independent limits from the completed trip test. Record all ten outputs, red indicators, TP23 through TP28 and U12. Test the following states separately. Use the supervised control fixture only. Do not change any connections with AUX5 present.

| Action | Expected behavior | Observed / trace |
|---|---|---|
| Clear load demand | Red memory stays set with AUX5 |   |
| SW1 off, AUX5 on | Bus stays off and memory remains |   |
| Hold SW3 | No energized outputs |   |
| Release with load off | Reset delay then recovery if enabled |   |
| Limited fault persists | Retrip or continued inhibit |   |
| Bias interruption | Memory may clear on restoration |   |
| Two limited events | Identify any latched channels |   |
| Thermal inhibit active | Reset cannot override thermal stop |   |

Use a second limited event only under a reviewed energy budget. Record pulse current in the five optocoupler strings, bias droop, U35 dissipation, R250 and R251 temperatures and each local enable transition. Do not repeatedly reset into a fault.

| Record | Reading or evidence |
|---|---|
| Delay and event sequence |   |
| AUX5 low and maximum draw |   |
| U35 and resistor temperatures |   |
| LED and inhibit evidence |   |
| Discharge and result |   |

## Temperature switches and automatic restart

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

With power removed check U14, U15, U16 and U19. Pins 1 and 2 connect to GND_IN, pin 3 to ENABLE, pins 4 through 6 to THERM_BIAS. Check for bridges. The nominal rising threshold is 60 °C and release is near 50 °C. Measure actual thresholds separately on a calibrated temperature fixture.

Never overheat the assembled board to force a trip or desolder a switch. Use separately supplied representative sensors for threshold characterization if necessary and record that limitation. If the fixture is unavailable, leave this check open.

| Sensor | Trip °C | Release °C | Bias V | Hyst. °C | Error °C | Trace |
|---|---|---|---|---|---|---|
| U14 |   |   |   |   |   |   |
| U15 |   |   |   |   |   |   |
| U16 |   |   |   |   |   |   |
| U19 |   |   |   |   |   |   |

U14 monitors the input, U19 sits near U5, U15 near U6 and U16 near U4. Check C90 through C93. With power removed attach an insulated probe to C90 pad 1. Measure THERM_BIAS relative to TP2. Expect about 2.33 V. Compare each switch with the adjacent converter.

### Common shutdown path

Use a supplier-prepared, isolated, current-limited open-drain fixture verified for ENABLE relative to TP2. Install it with all power removed. Leave loads off. Never drive ENABLE high. Verify that either of two independent sinks inhibits the bus and that releasing only one keeps the bus off.

After final release, expect automatic restart only with SW1 on, valid input and no latched fault. Repeat with SW1 off and a stored trip. This checks the shutdown path separately from the sensor thresholds.

| Record | Reading or evidence |
|---|---|
| Fixture ID and approved limits |   |
| First and second sink |   |
| Overlap and final release |   |
| Restart blocked by SW1 / trip |   |
| Sensor evidence and limitations |   |
| Discharge and result |   |

## Temperature rise under sustained load

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Use the GST90A19-P1M, guard, base and all 16 heatsinks in still air. Check idle first, then 50 mA on ±15 V and ±3.3 V. Start at room temperature. Require approval before 30 °C or heavier loads.

**Stop at 60 °C on the board including uncertainty, any lower limit, a page 24 contact limit, thermal cycling, loss of regulation or unsafe rise. A trip under normal load fails the test.**

| Location | Start °C | Peak °C | Final °C | Limit °C | Evidence |
|---|---|---|---|---|---|
| Ambient / both faces |   |   |   |   |   |
| J1, F1, D2, L7 |   |   |   |   |   |
| Q2, U12, L5, L6 |   |   |   |   |   |
| R56, R57, C70 |   |   |   |   |   |
| R250, R251, U35 |   |   |   |   |   |
| U14, U15, U16, U19 |   |   |   |   |   |
| L2 (+15 V) |   |   |   |   |   |
| L3 (-15 V) |   |   |   |   |   |
| L8 (+12 V) |   |   |   |   |   |
| L11 (-12 V) |   |   |   |   |   |
| L12 (+9 V) |   |   |   |   |   |
| L13 (-9 V) |   |   |   |   |   |
| L1 (+5 V) |   |   |   |   |   |
| L4 (-5 V) |   |   |   |   |   |
| L9 (+3.3 V) |   |   |   |   |   |
| L10 (-3.3 V) |   |   |   |   |   |
| U5, U3, U7 |   |   |   |   |   |
| U4 and U6, log both |   |   |   |   |   |
| Shunts and fuses |   |   |   |   |   |
| Sockets and leads |   |   |   |   |   |
| Standoffs and adapter case |   |   |   |   |   |

Map both faces. Compare U4, U6, U5, U12, U17, U18 and nearby copper with the four switches. Log fins and guard on page 29. Check junctions and coils below 125 °C. Isolate and cool before inspection.

| Record | Reading or evidence |
|---|---|
| Load profile and duration |   |
| Power balance and stability |   |
| Worst margin with uncertainty |   |
| Thermal images and disposition |   |

## The paired Mean Well adapter

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Verify the factory bench record and adapter ID. Check the grounded US cord, 5.5 × 2.5 mm plug and strain relief. Keep the adapter closed. Measure only on the DC side.

Isolate per page 1. At an insulated fixture verify center positive and 18.24 to 19.76 V. Isolate again. Repeat page 3 on the adapter without a voltage ramp. Isolate before selecting 500 mA. Start at idle.

### Compare the adapter and bench source

Repeat proven load levels in small steps under page 4 limits. Measure TP3 relative to TP4. Attach page 13 for each load.

| Each rail | J1 DC V | J1 A | J1 W | TP3 min V | Trace or result |
|---|---|---|---|---|---|
| Idle |   |   |   |   |   |
| 100 mA |   |   |   |   |   |
| 400 mA |   |   |   |   |   |
| 500 mA |   |   |   |   |   |
| Warm steady load |   |   |   |   |   |

Expect about 2.56 A at J1 with 19.00 V and ten 500 mA loads in plugtyp.cir with BIAS allowance. Apply the approved limits. Log case, J1 and F1 temperatures on page 21. Compare startup and noise with the bench source.

**Stop for wrong polarity, steady plug voltage outside 18.24 to 19.76 V, cycling, abnormal heat or an unexpected restart. Isolate per page 1. Never force the adapter into overload.**

| Record | Reading or evidence |
|---|---|
| Board, adapter and cord IDs |   |
| Plug polarity and contact fit |   |
| Startup and ripple comparison |   |
| Thermal data and recovery |   |
| Discharge, limits and result |   |

[Mean Well • GST90A19-P1M specifications and derating](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF)

## Disposition and operating limits

Complete pages 24 to 29 before classroom approval. Separate factory checks from qualification. Link pages 28 and 29 to the startup and thermal records. Record the adapter, cables, mounting and room limits. Each unit needs its own evidence.

| Evidence | Record ID | Pass / fail / open | Restrictions |
|---|---|---|---|
| Factory, pages 1 to 3 and 25 |   |   |   |
| Fixture and returns, pages 4 to 5 |   |   |   |
| Input and signal path, pages 6 to 8 |   |   |   |
| Load profiles, pages 9 to 14 |   |   |   |
| All 40 trips, pages 15 to 18 |   |   |   |
| Fault retention, page 19 |   |   |   |
| Temperature switches, page 20 |   |   |   |
| Thermal soak, page 21 |   |   |   |
| Paired adapter, page 22 |   |   |   |
| Inrush and start, pages 26, 27 |   |   |   |

Do not assign a continuous load without stable regulation and temperature at the actual simultaneous load, approved margins and repeatable protection. List the maximum per-rail current and combined watts separately. Record the lowest permitted input and adapter model. Any missing safety evidence keeps classroom use on hold.

| Record | Reading or evidence |
|---|---|
| Qualified loads by socket |   |
| Combined limit and restrictions |   |
| Adapter and operating conditions |   |
| Unresolved work and report IDs |   |
| Unit ID, name and date |   |
| Disposition and signature |   |

**Isolate the unit, verify discharge and retain all readings, traces and photographs. Keep a failed unit out of service.**

## Student access and contact temperatures

**Both faces are exposed. Never check temperature by touch. Withhold student use until contact, short-circuit and stability risks pass review.**

Isolate per page 1. Check the standoffs, insulating base, feet, fasteners, guard and clearance under fins and leads. Check for sliding, tipping, loose metal and accidental bridges. Identify reachable surfaces from all sides, including underneath. Hold the unit if risks remain.

Fit insulated sensors before power. During the approved page 21 sequence, record ambient, the highest approved room temperature and cooldown. Keep hands and tools clear. Never move probes or leads under power.

**Use 43 °C including uncertainty as a provisional project stop for surfaces students can hold. Apply any lower applicable limit. Stop and isolate if a limit is reached, a support moves or heating continues unsafely. Record peak temperatures for each accessible material and likely contact time.**

| Location | Material | Peak °C | Error ±°C | Limit °C | Evidence |
|---|---|---|---|---|---|
| Top components and PCB |   |   |   |   |   |
| Rear PCB and leads |   |   |   |   |   |
| Jack and plug body |   |   |   |   |   |
| J2 through J6 and leads |   |   |   |   |   |
| Controls and fasteners |   |   |   |   |   |
| Adapter and cord |   |   |   |   |   |

For uncoated metal, EN ISO 13732-1 gives burn thresholds of 51 °C at one minute and 48 °C at ten minutes. Contact duration and material matter. The 43 °C project screen alone cannot establish compliance. The responsible engineer must approve the applicable limits and both units.

| Record | Reading or evidence |
|---|---|
| Mounting and reach check |   |
| Load, ambient and cooldown |   |
| Restrictions and sign-off |   |

[DGUV Rule 109-605 • Table 5, contact burn thresholds](https://publikationen.dguv.de/widgets/pdf/download/article/3866#page=69)

## Underside and fixture inspection

**Apply page 1. Isolate, discharge and allow cooling. Keep the unit unpowered until the inspection passes. Attach the photos and inspection records. View the rear with J1 on the right.**

| Record | Reading or evidence |
|---|---|
| Unit and inspection date |   |
| Inspector and process ID |   |
| PCB lot and artwork revision |   |
| Drill and plating report |   |
| Optical and X-ray records |   |

Before bonding heatsinks, check all eight through-hole joints, rear mask and four 3.5 mm mounting holes. Compare the 409 surface-mount parts with the placement file. Attach underside photos and inspection reports. Measure the minimum clearance from the longest lead to the insulated fixture.

| Area | Joint | Mask | Gap mm | Isolation | Result | Photo |
|---|---|---|---|---|---|---|
| J1 and plated slots |   |   |   |   |   |   |
| SW1 and SW2 |   |   |   |   |   |   |
| J2 through J6 |   |   |   |   |   |   |
| H1 through H4 |   |   |   |   |   |   |

Check the supplier records for filled and capped vias. Inspect for bridges, loose metal, damage and solder projections. Verify clearance from all conductors to the fixture. Do not pierce the mask or apply high voltage to the assembled electronics.

Verify 16 XSD188-541 units on 27 mm centers, insulating bonds and clear channels. Record minimum fin clearance to the base. Hold for any loose sink, damaged bond or blocked socket before page 3.

| Record | Reading or evidence |
|---|---|
| Minimum gap and fixture ID |   |
| Attachment file references |   |
| Exceptions and resolution |   |
| Disposition, signature and date |   |

## Capacitive loads and stored energy

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Complete pages 1 to 5, 24 and 25. Obtain an approved energy ceiling, current limit, time limit and discharge plan. Use the isolated bench supply. Do not connect a precharged load or switch a capacitor onto a powered output.

Begin with no added capacitance. With power removed, fit one approved discharged capacitor across the selected output and its center return. Check voltage rating, polarity and ESR. Start with the smallest approved value. Record the current waveform, trip, delay and any restart. Stop at the first trip or limit. Isolate and verify discharge between cases.

The +12 V model predicts 31.9 mA peak with 10 µF. All five negative rails can also cross the 25 mA threshold. Record the actual latch state separately on page 28. Never raise the range to override a failure. Document the approved lead and capacitance limits.

| Record | Reading or evidence |
|---|---|
| Unit, fixture, polarity and range |   |
| Energy, current, time and heat limits |   |

| Rail / pin | µF | ESR Ω | Peak mA | Trip / ms | Trace ID | Result |
|---|---|---|---|---|---|---|
| Baseline |   |   |   |   |   |   |
| Trial 1 |   |   |   |   |   |   |
| Trial 2 |   |   |   |   |   |   |
| Trial 3 |   |   |   |   |   |   |
| Trial 4 |   |   |   |   |   |   |

**A charged capacitor can discharge into a fault without passing through the shunt. Never short the output. Include the stored energy of the board, fixture and external load in the fault review.**

| Record | Reading or evidence |
|---|---|
| Verified discharge and approved limits |   |
| Engineer, date and disposition |   |

## Starting with demand present

**Before changing leads, probes, fixtures or SW2, isolate and verify discharge on page 1. Keep clear of both faces during powered checks. Stop at the first unsafe condition.**

Apply pages 1 to 6, 21, 24 to 26. Use an isolated current-limited programmable DC source. Preconnect a protected fixture that cannot source current into any output. Preserve protective earth. Require approval of limits and automatic cutoff before each trial.

Establish unloaded startup first. Apply approved loads after regulation as a control. For a separate loaded start, isolate and discharge, then set a small approved demand on the fixture before power. Compare resistive and constant-current loads. Record all signed socket voltages, returns, U12 current, TP3 relative to TP4 and time to regulation.

**Stop on a stalled bus, sustained limiting, wrong sign, missing rail, trip, retry, excessive temperature or timeout. Do not repeat a failed start. Never use a lower input limit or add demand to force a stall.**

| Record | Reading or evidence |
|---|---|
| Unit, source, fixture and approved load sets |   |
| Cutoff, timeout, current and heat limits |   |

| Load set | J1 V | Bus V | U12 A | Time ms | Trace ID | Result |
|---|---|---|---|---|---|---|
| Idle |   |   |   |   |   |   |
| Delayed |   |   |   |   |   |   |
| Resistive |   |   |   |   |   |   |
| Regulated |   |   |   |   |   |   |

With demand at turn-on, the weak-source model stalls at 450 and 500 mA per rail. Even 400 mA is unqualified. Record the start profile on page 28. Delayed loading cannot qualify a loaded start.

| Record | Reading or evidence |
|---|---|
| Permitted startup conditions and limits |   |
| Discharge verified, engineer and date |   |

## Startup current and the trip latch

**Use this sheet for an approved case on pages 26 or 27. Apply page 1 before every change. Do not reproduce a fault simulation, raise SW2 to clear a trip, hot-plug a load or force a second start.**

Use the existing guarded fixture and approved limits. Connect rated differential probes only while isolated and discharged. Use the socket center for the signed rail, TP29 for TP24 and TP25, and TP4 for TP3. Keep protective earth intact. A load that can feed the board is unsuitable.

| Case | Value and units |
|---|---|
| Unit, case ID, page and engineer |   |
| Rail, return and lead set ID |   |
| SW2 setting and load profile |   |
| Measured µF, ESR and initial V |   |
| Cutoff limits and approval ID |   |

### Separate the request from the outcome

Attach time-aligned traces for shunt current, the protected comparator input, TP25, TP3 and the signed output. Record the peak and total time above threshold separately from any red LED, loss of regulation or latch. If a signal is inaccessible, mark it open. Keep the fixture unchanged.

| Signal or event | Measured value and units | Trace or photo ID |
|---|---|---|
| TP24 and TP25 relative to TP29 |   |   |
| Peak current and sense voltage |   |   |
| Time above the measured TP25 |   |   |
| Trip light and latch state |   |   |
| TP3 and output decay or recovery |   |   |
| Disposition and restrictions |   |   |

The Rev 10 model gives five crossings at 50 mA and none at 100 mA with 10 µF and 20 mA per rail. A separate -15 V case at 12 µF and 20 mA exceeds the 100 mA threshold for 5.54 µs. These are examples, never acceptance limits or requests to reproduce the conditions.

**Stop on the first trip, restart, stalled bus, missing rail or other limit. Isolate per page 1. Preserve the evidence and hold the unit for review. No automatic retry or reset into a fault.**

[Rev 10 startup evidence](../../simulation/ltspice/startup/range100/README.md)

## Guard, heatsinks and fault review

**Apply pages 1, 21, 24 and 25. Use their approved sequence only. Stop at 60 °C on the board, 43 °C including uncertainty on surfaces a student can hold, or any lower applicable limit. Isolate and allow cooling.**

Record guard, airflow and load for each approved condition. Compare the hot spot and sensor pad at the same time. Attach the map and cooldown record. Never force overheating or remove the guard under power.

| Installed assembly | Reading or evidence |
|---|---|
| Unit, operator and condition ID |   |
| Ambient, load set and duration |   |
| Guard, bond lot and attachment ID |   |
| Minimum fin gap and lead gap |   |

| Location | Peak °C | ± °C | Limit °C | Evidence and result |
|---|---|---|---|---|
| Hottest front location |   |   |   |   |
| U4 and U6 vicinity |   |   |   |   |
| Warmest switch area |   |   |   |   |
| Rear mask and hottest fin |   |   |   |   |
| Guard and accessible base |   |   |   |   |
| Sockets, leads and controls |   |   |   |   |

### J6 and the limits of this test

Check D55, D56, F13 and F14 on page 2 and J6.2 continuity without parallel paths on page 5. Never test with a motor, coil, external source at a socket, reverse feed or a direct short.

Record the engineering review of U23 input current, U24 supply and REF reversal, and fuse and diode heating. Mark unresolved risks open. Any separate fault investigation requires its own approved procedure. Hold student use while safety evidence is missing.

| Review | Record ID or decision |
|---|---|
| J6 evidence and open risks |   |
| Restrictions and page 23 decision |   |
| Responsible engineer and date |   |

[Thermal study](../../simulation/thermal/sensor_sites/README.md) · [Monitor fault study](../../simulation/ltspice/j6_flyback/monitor/README.md)
