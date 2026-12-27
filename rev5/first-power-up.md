# Rev5 · First power and acceptance record

Board ID ______  Date ______  Operator ______  Ambient ______  Source and cable ______

Use an open board on insulating standoffs, current-limited isolated DC supply, dummy loads and a meter. Keep customer equipment, PCs and breadboards disconnected. Unplug and check for residual voltage before handling. SW1 leaves the protected input and C64 live. Never bond the U5 and U6 tabs or the negative exposed pads together.

## Locate the probes

Use the [assembly map](renders/assembly-top.svg) with J1 at left. All six bare probes are on top. Coordinates are mm from the lower-left outline datum, x right, y up. T1 and T2 have labels on the reverse.

| Pad | x, y | Function |
|---|---|---|
| TP1 | 9.55, 54.60 | +12V_D after D1, before Q1 |
| TP2 | 6.95, 54.60 | GND_IN, input reference |
| TP3 | 33.00, 40.00 | +12V_BUS, filtered switched supply |
| TP4 | 36.00, 40.00 | GND, output reference |
| TP5 | 50.80, 44.00 | +15V_PRE, U8 input |
| TP6 | 64.00, 53.30 | +15V_SW, U8 output before FB2 |

Use rated differential probes for floating and switching measurements. Keep protective earth intact. Never attach an earth-grounded scope clip to SW nodes, negative outputs, U6’s tab or U4/U7 local returns. Grounding both sides of L5 can bypass its return winding. See [Tektronix measurement guidance](https://www.tek.com/en/documents/technical-brief/floating-oscilloscope-measurements-and-operator-protection).

## Commission one assembly first

- [ ] **Unpowered.** Inspect polarity, orientation, solder bridges, bare sites and exposed-pad inspection results. Check J1 with a known plug. Center goes to pin 1, sleeve to GND_IN. Verify L5 conducts horizontally on each winding and GND_IN to GND reads low. Rule out sustained shorts across J1, TP3 to TP4 and each rail to ground. Allow capacitors to settle.
- [ ] **USB backfeed screen.** Unplug J1 and discharge the board. With SW1 off, connect a separate isolated, current-limited source to J2.6 and GND. Start at zero and limit current to 10 mA. Ramp to 5.0 V, then 5.25 V if stable. Repeat with SW1 on. LED5 and C62/C68 draw current, so source current alone does not measure reverse leakage. Check R51 pad 1, C11 pad 1, TP3 and TP5. Target less than 0.1 V steady at each after 5 s with no converter activity. Record peaks separately. Stop if the current limit persists, a different rail rises, or any stage switches. Disconnect the test source and discharge. Never use a PC for this test.
- [ ] **Power off at SW1.** Apply 12 V center positive at J1 with a 0.3 A limit and no output loads. TP1 should charge to near the input minus D1. TP3 should remain low. Check for abnormal current and heating.
- [ ] **Power on.** Start with the same limit. Capture TP1, TP3, TP5 and TP6 for at least 500 ms. If startup stalls, disconnect and diagnose before increasing current. A bench supply in current limit can itself cause retry. Verify automatic start using a suitable monitored source after the short screen. Confirm U8 and U11 output ramps and no recurring thermal shutdown. U8 FLT only reports certain U8 conditions.
- [ ] **Measure every contact** relative to J3. Check polarity first. Use ±5% of each nominal voltage as a provisional screening band at J2. A failure needs diagnosis. Use the load’s own tighter limits at its pins before connecting it.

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

- [ ] **Step one load at a time** from zero. R45/R46 are already fitted. Check U5 input and U6 negative input stay above 14.5 V in magnitude at the ripple valleys. Inspect D4 reverse stress, switching spikes, alternating inductor peaks, lead drops, ground offsets and output ripple. Record ripple with short connections and 20 MHz bandwidth, then inspect full-bandwidth transients separately.
- [ ] **Combined loading.** Keep the sum of absolute voltage × current below 20 W, measured input below 30 W, and each shared pair below 1 A (+5/+3.3, +15/+12 and −15/−12). Count all external loads. These screening ceilings apply together. An example is 0.3 A on each ±15, 0.1 A on each ±12, 0.3 A on each ±5 and 0.2 A on +3.3, giving 15.06 W. Begin without extra capacitance. Add 47 µF, then 100 µF on +15 only under instrumentation. Capture U8 and U11 current and temperature.
- [ ] **Recovery.** Command 1, 3, 5, 10, 20 and 50 ms interruptions on a controlled 12 V fixture. Record actual jack voltage, Q1 gate-source, TP3, TP5, TP6 and J2 voltages. Target recovery within 500 ms without persistent cycling, overshoot beyond load limits or repeated U8/U11 retries. Also test slow application and removal within the rated range.
- [ ] **Heat.** Monitor J1, D1, D4/D7, Q1, U1–U8, U11, L1–L6, PTCs, ferrites, C64 and socket contacts. Stop on rising uncontrolled temperature, abnormal smell, oscillation, polarity error or regulation loss. Log at least an hour and to equilibrium before proposing a continuous rating. Check junction estimates and repeat in the enclosure only after open testing passes.
- [ ] **Batch.** Repeat polarity, baseline current, switch, regulated output, backfeed and controlled load checks on each assembly. Reserve a sacrificial board for instrumented fault work. Do not plug in a 19/24 V adapter, bridge outputs or apply blind shorts.

Input current ______  Peak temperatures ______  Restart time ______  Disposition ______
