# Supplier test record for the 19 V Rev 6 prototype

**Blank record. No hardware results.** Use the [test prerequisites and stop conditions](../manual/Theory-of-Operation.md#supplier-tests) before any powered work. The integrator must document the input filter and open-air thermal test plan before full-load tests.

## Assembly and electrical checks

Record the serial number, board revision, parts and lot substitutions, mounting and airflow, adapter and cable identification, ambient temperature, calibrated instruments, test fixture, operator and date. Attach the signed inspection and trace files.

| Check | Required evidence | Result |
|---|---|---|
| Assembly | Slot dimensions, plug reach, contact polarity, solder inspection, filled vias, isolation, hardware and mechanical fit | Pending |
| Input | J1 polarity, F1 derating, SW1 states, initial charge, TP1/TP2, TP3/TP4, shutdown and discharge | Pending |
| Surge and faults | Upstream limiting, interrupted power, TVS voltage, L7 and damping network faults, controlled overload, reverse feed and latch recovery | Pending |
| Output leads | Nine identified leads, J2.5 return drop at 2 A, retention and polarity | Pending |
| Optional Rev B cable | Thirteen contact continuity map, separate sense leads, P3 continuity, guards and masks | Pending |
| Dynamic tests | Line steps, asymmetric startup, load steps, prebias, ripple, phase margin and adapter behavior | Pending |
| Thermal | Open-air soak, both board faces, plugs, regulators, inductors, damping resistors, fuses, pads, fin base and all three temperature switches | Pending |
| Delivery | Supplier signs the operating limits, installs hardware and returns full records with the assembled instrument | Pending |

For the interruption check, the supplier uses a controlled fixture with the barrel plug seated. Log the actual source voltage, cable impedance, contact timing, peak current at J1, TP1 relative to TP2, SYS_IN relative to TP2 and TP3 relative to TP4. Verify output recovery after brownout. Compare the 50 ms result with the [matched model](../simulation/ltspice/return.cir). Stop for overstress or unexpected shutdown. Never open a live plug by hand.

## Thermal qualification

With power disconnected, the supplier checks electrical isolation between the heat sink and every rail, the fin clearance, thermal contact and fastener load. Qualify the final guarded assembly at 30 °C in still air. Use calibrated thermocouples under the plate where optical access is blocked. Record both ambient and surface temperatures at one-minute intervals until drift is under 1 °C over 15 minutes. Apply the manual's stop conditions throughout.

| Full-load criterion | Required evidence | Result |
|---|---|---|
| 500 mA on each of eight outputs | Signed voltages, ripple, cable drop and stable regulation at minimum, nominal and maximum line | Pending |
| Below 60 °C at every PCB point | Hot-spot map and sensor offsets, no thermal cycling or fan | Pending |
| Accessible parts below 50 °C | Guard, sink, connector and support readings | Pending |
| Nominal efficiency at least 88% | Synchronized jack and socket power | Pending |
| Loss at most 6 W and mean rise at most 3.5 °C/W | Steady input minus output and area-weighted PCB temperature rise | Pending |
| Backup thermal shutdown | Controlled local heating of each sensor separately, isolated low-power fixture, trip and restart thresholds with SHDN and bus traces | Pending |

A thermal trip fails a normal operating test. For the separate sensor test, the supplier must keep accessible areas guarded and stop on any unexpected behavior. Verify loss of sensor bias, an open output and a short to ground by analysis and unpowered checks before planning controlled fault tests. Verify recovery cannot damage an attached load.

## Measurements by load

Repeat the following table for no external load, each rail, each pair, each permitted Rev B profile if the optional tester is supplied, both polarities separately and the simultaneous target. Record signed rail voltage relative to TP4 and at the fixture, DC current, bandwidth, ripple, transient excursion, dwell time and component temperatures. Record jack power, socket power and J2.5 return drop separately.

| Pin | Nominal | Board V | Load V | Current A | Ripple mV | °C |
|---|---|---|---|---|---|---|
| 9 | +15 | | | | | |
| 8 | +12 | | | | | |
| 7 | +5 | | | | | |
| 6 | +3.3 | | | | | |
| 5 | GND | | | | | |
| 4 | -3.3 | | | | | |
| 3 | -5 | | | | | |
| 2 | -12 | | | | | |
| 1 | -15 | | | | | |

The supplier must identify any exclusions, lower operating limits and corrective actions. An untested condition stays unapproved.

| Record | Supplier entry |
|---|---|
| Unit and configuration | |
| Load, line and ambient | |
| Stabilization interval | |
| Data and photo references | |
| Limits, exceptions and disposition | |
| Engineer, signature and date | |
