# Supplier test record for the 19 V Rev 6 prototype

**Blank record. No hardware results.** Use the [test prerequisites and stop conditions](../manual/Theory-of-Operation.md#supplier-tests) before any powered work. The integrator must document the input filter and open-air thermal test plan before full-load tests.

Record the serial number, board revision, parts and lot substitutions, mounting and airflow, adapter and cable identification, ambient temperature, calibrated instruments, test fixture, operator and date. Attach the signed inspection and trace files.

| Check | Required evidence | Result |
|---|---|---|
| Assembly | Slot dimensions, plug reach, contact polarity, solder inspection, filled vias, isolation, hardware and mechanical fit | Pending |
| Input | J1 polarity, F1 derating, SW1 states, initial charge, TP1/TP2, TP3/TP4, shutdown and discharge | Pending |
| Surge and faults | Upstream limiting, interrupted power, TVS voltage, L7 and damping network faults, controlled overload, reverse feed and latch recovery | Pending |
| Cable | Thirteen contact continuity map, separate sense leads, P3 continuity, guards and masks | Pending |
| Dynamic tests | Line steps, asymmetric startup, load steps, prebias, ripple, phase margin and adapter behavior | Pending |
| Thermal | Open-air soak, both board faces, plugs, regulators, inductors, damping resistors, fuses and airflow loss | Pending |
| Delivery | Supplier signs the operating limits, installs hardware and returns full records with the assembled instrument | Pending |

For the interruption check, the supplier uses a controlled fixture with the barrel plug seated. Log the actual source voltage, cable impedance, contact timing, peak current at J1, TP1 relative to TP2, SYS_IN relative to TP2 and TP3 relative to TP4. Verify output recovery after brownout. Compare the 50 ms result with the [matched model](../simulation/ltspice/return.cir). Stop for overstress or unexpected shutdown. Never open a live plug by hand.

Repeat the following table for no external load, each rail, each pair, each permitted Rev B profile, both polarities separately and the simultaneous target. Record signed rail voltage relative to TP4 and at the fixture, DC current, bandwidth, ripple, transient excursion, dwell time and component temperatures. Record jack power, socket power and J2.5 return drop separately.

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
