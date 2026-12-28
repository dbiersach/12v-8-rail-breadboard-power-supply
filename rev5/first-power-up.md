# Rev 5 initial power and acceptance record

Board ID ______  Date ______  Operator ______  Ambient ______  Source and cable ______

This record is for the supplier’s test engineer. Follow the [shutdown and stop conditions](../output/pdf/Theory-of-Operation.md#p45) throughout. Support the open board on insulating standoffs. Use an isolated DC supply with adjustable current limiting, dummy loads and a meter. Keep customer equipment, PCs and breadboards disconnected.

SW1 leaves the input circuit and C64 live. Before handling the board or moving any fixed connection, disconnect all power and verify discharge. Never join the tabs of U5 and U6 or connect the exposed pads of the negative regulators together.

## Probe locations

Orient the board as shown on the [assembly map](renders/assembly-top.svg) with J1 on the left. All six probe pads face up. The coordinates in millimeters start at the lower left of the outline. The x coordinate increases to the right and y increases upward. The reverse side carries the T1 and T2 labels.

| Pad | x, y | Function |
|---|---|---|
| TP1 | 9.55, 54.60 | +12V_D after D1, before Q1 |
| TP2 | 6.95, 54.60 | GND_IN, input reference |
| TP3 | 33.00, 40.00 | +12V_BUS, filtered switched supply |
| TP4 | 36.00, 40.00 | GND, output reference |
| TP5 | 50.80, 44.00 | +15V_PRE, U8 input |
| TP6 | 64.00, 53.30 | +15V_SW, U8 output before FB2 |

Keep protective earth intact. Use rated differential probes for floating and switching measurements. Ordinary oscilloscope ground clips belong only on verified output ground. Never attach them to TP2, SW nodes, negative outputs, the tab of U6 or the local returns of U4 and U7. Grounding both sides of L5 bypasses its return winding. See [Tektronix measurement guidance](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection).

## Checks on the first assembly

- [ ] With power disconnected, inspect polarity, orientation, solder bridges, empty pads and the inspection results for the exposed pads. Use a known plug to verify that the center connects to J1 pin 1 and the sleeve to GND_IN. Check continuity along each horizontal winding of L5 and low resistance between GND_IN and GND. Allow the capacitors to settle before checking for persistent shorts across J1, TP3 to TP4 and each output to ground.
- [ ] For the reverse current test, unplug J1, remove the tester and verify discharge. Leave SW1 off. With a separate isolated source at zero and a verified 10 mA limit, connect positive to J2.6 and the return to J3. Never use a PC. Raise the voltage to 5.0 V. After 5 s check R51 pad 1, C11 pad 1, TP3 and TP5 against TP4. Each steady voltage should stay below 0.1 V. Record peaks separately. If stable, repeat at 5.25 V and then at both levels with SW1 on. LED5, C62 and C68 also draw current, so source current alone cannot establish reverse leakage. Stop if limiting persists, another rail rises or a converter starts. Return the source to zero, disconnect it and verify discharge.
- [ ] With SW1 off and all outputs unloaded, apply 12 V at J1 with the center positive and the current limit at 0.3 A. Expect TP1 to approach the input voltage less the drop across D1, while TP3 stays low. Watch for abnormal current or heating.
- [ ] Switch on at the same limit and capture TP1, TP3, TP5 and TP6 for at least 500 ms. If startup stalls, disconnect power and diagnose the cause before changing the limit. The source itself may cause repeated starts if it limits current. After ruling out shorts, check automatic startup with a monitored source. Verify that the outputs of U8 and U11 rise normally without repeated thermal shutdown. FLT reports only certain faults in U8.
- [ ] Measure each J2 contact relative to J3 and verify its polarity. Investigate any reading outside the provisional ±5% range at J2. Before connecting equipment, verify that the voltage at its pins will meet any tighter requirements.

| J2 from bottom | Nominal | Idle | Loaded | Ripple | Initial individual load ceiling |
|---|---:|---|---|---|---:|
| 1 | −15 V | | | | 0.50 A |
| 2 | −12 V | | | | 0.10 A |
| 3 | −5 V | | | | 0.50 A |
| 4 | GND | | | | return |
| 5 | +3.3 V | | | | 0.25 A |
| 6 | +5 V | | | | 0.50 A |
| 7 | GND | | | | return |
| 8 | +12 V | | | | 0.10 A |
| 9 | +15 V | | | | 0.50 A |

- [ ] Increase one external load at a time from zero. R45 and R46 already draw current. Check that TP6 stays above +14.5 V and C38.2 stays below −14.5 V, even at the ripple peaks nearest zero. Check reverse stress on D4, switching spikes, alternating inductor peaks, lead losses and ground offsets. Measure ripple with short connections and 20 MHz bandwidth. Check transients separately at full bandwidth.
- [ ] Include every external load in the sum of voltage magnitude times current magnitude. Keep that sum below 20 W and measured input below 30 W. Each shared pair (+5/+3.3, +15/+12 and −15/−12) must draw less than 1 A in total magnitude. With separate adjustable loads, 0.3 A on each ±15 V output, 0.1 A on each ±12 V output, 0.3 A on each ±5 V output and 0.2 A on +3.3 V give 15.06 W. The Rev B tester has its own [permitted profiles](../output/pdf/Theory-of-Operation.md#p51). For the instrumented +15 V capacitance test, start without extra capacitance, then test 47 µF and 100 µF in separate runs. Disconnect power and verify discharge before each change. Record current and temperature at U8 and U11.
- [ ] Use a controlled 12 V fixture to interrupt power for 1, 3, 5, 10, 20 and 50 ms. Record the jack voltage, gate voltage relative to the source of Q1, TP3, TP5, TP6 and each J2 output. Check for recovery within 500 ms without cycling, overshoot beyond load limits or repeated restarts of U8 or U11. Also check slow application and removal of power within the rated range.
- [ ] Monitor J1, D1, D4, D7, Q1, U1 through U8, U11, L1 through L6, PTCs, ferrites, C64 and the socket contacts. Follow the [thermal limits](../output/pdf/Theory-of-Operation.md#p56). Stop for uncontrolled heating, abnormal odor, oscillation, incorrect polarity or loss of regulation. Record temperatures for at least an hour and until they stabilize. Check junction temperature estimates before proposing a continuous rating. Repeat in the enclosure only after the board passes in open air.
- [ ] On every assembly check polarity, idle current, switch operation, regulated voltages, reverse current and response to controlled loads. Reserve a separate sacrificial board for instrumented fault studies. Never connect a 19 V or 24 V adapter, bridge outputs or deliberately short them.

Input current ______  Peak temperatures ______  Restart time ______  Disposition ______
