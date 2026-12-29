# Rev 6 switching and input studies

Open the .cir files in LTspice 26.2.1 for Windows and run each transient study with the includes in the same directory. The [theory guide](../../manual/Theory-of-Operation.md) explains the design. The decks contain project behavioral models and standard LTspice elements. No licensed manufacturer model files are required. Use the repository terms for project material. Manufacturer data sheets remain with their publishers.

## Switching models

[Supply](supply.inc) uses four peak-current switching stages with approximate oscillator, internal compensation, current ramps and ideal control logic. The TPS54560 return nodes are n15 and n5. The board return TP4 is node 0. Adapter negative TP2 is gin. V(jack,gin) × I(Lcable) gives jack power. The common-mode choke model uses uncoupled leakage estimates. Fuses are fixed resistors. The model reduces Q2 and Q3 to forward conduction and U12 to an enable, ramp and limiter. Both comparators use 1.200 V rising and 1.122 V falling thresholds. The approximate SHDN pull-up and 1 V trip level affect startup time. U8 and U11 use unidirectional ramp models. The linear regulators draw current from their parent rails with idealized setpoints and dropout. Bootstrap operation, noise reduction, parasitic coupling, reverse recovery, loop accuracy, fault latching, hot resistance and thermal shutdown require separate checks.

Each 95 ms run uses Gear integration, a 40 ns maximum step, no waveform compression and 27 °C. UIC skips the DC operating point. The adapter reservoir starts charged, the board starts discharged and SW1 releases after 1 ms. The assumed adapter has 680 µF with 40 mΩ ESR and a source limited to 3.42 A behind 35 mΩ. Unless noted, lead resistance is 100 mΩ and inductance is 1.5 µH. The source ramps to 18.05 V over 100 µs from 80 ms, then returns over 100 µs from 85 ms. Cases starting at 18.05 V stay there.

| Deck | Stimulus |
|---|---|
| [light](light.cir) | Indicators and internal loads only |
| [base](base.cir), [analog](analog.cir), [digital](digital.cir) | Remapped Rev B [fixture](tester.inc) with 20 mΩ contacts, 10 mΩ leads and 30 mΩ switches. No external -3.3 V load. |
| [positive](positive.cir), [negative](negative.cir) | Four loads of one polarity through a shared 35 mΩ return |
| [full](full.cir) | Eight currents rise to 500 mA from 65 to 66 ms. No startup load other than board components. |
| [highline](highline.cir), [lowline](lowline.cir) | Full load at 19.95 V or 18.05 V. Low line uses 45% of the scaled ceramic values. |
| [resistance](resistance.cir) | Low line, 150 mΩ cable and [higher series resistances](resistance.inc), including 95 mΩ L7, 35 mΩ Q2, 50 mΩ U12 and 130 mΩ F4 |

[Results](results.csv) use 94 to 95 ms for steady readings. Voltages are signed relative to TP4. The pp columns give peak-to-peak volts. Idealized regulator outputs can give zero ripple. hp and hn are the least available positive and negative parent voltages at TP6 and n15. lowbus covers 80 to 85 ms. pk1 through pk4 cover 65 to 95 ms. plug and running split the maximum cable current at 1 ms. pulse integrates R56 power in joules over the first millisecond.

For constant-current loads, sum each signed terminal voltage times its signed current. For Rev B, combine active parallel branches with switch resistance, add 50 mΩ per outgoing connection, then solve the shared 35 mΩ return drop. Subtract calculated socket power from simulated average jack power. The final column estimates the average board temperature in open air at 25 °C using 6.5 °C/W. The estimate omits spatial effects and unmodeled switching losses. l7peak covers 0 to 95 ms, postmin measures the lowest input at U12 IN_SYS from 65 to 95 ms and p57 integrates R57 energy through 1 ms.

The [trace sample](full-traces.csv) selects the first point at or after each target time, every 0.1 µs up to 800 µs and then every 25 µs. Use the simulator measurements for extremes. The [plot definitions](plots.csv) document the manual figures. Simulation logs and large raw waveforms stay local.

## Input studies

The node pch in the decks corresponds to SYS_IN on the [schematic](../../19v-8rail-rev6-schematic.pdf). R56 parallels L7. R57 connects SYS_IN to DAMP_IN (damp in the model) and C70 returns to GND_IN. C61 returns directly from SYS_IN to GND_IN. The nominal model uses 10 µH, 67 mΩ, 220 nF and 10 µF. U12 sees the required local input bypass. Verify effective capacitance and inductance at temperature and bias. The switching studies at low line use 120 nF for C61.

The input-only studies use 19.95 V, 27 °C, Gear integration, a precharged 680 µF source, lumped lead inductance and a simplified TVS. These decks test the passive network separately from the switching converters. Their load approximates the downstream demand. They omit the behavior of a specific adapter, nonlinear choke saturation, connector arcing, frequency-dependent parasitics and the detailed U12 reset sequence.

| Deck and output | Conditions |
|---|---|
| [Cold](cold.cir) and [64 cases](cold.csv) | Empty input, U12 off. First 1 ms, 10 ns maximum step. |
| [Residual](residual.cir) and [64 cases](residual.csv) | Same grid, 9 V initial charge on C61 and C70. |
| [Interruption](interruption.cir) and [14 cases](interruption.csv) | 2.3 A running load. Seven gaps from 5 µs through 50 ms, at 0.3 or 3 µH. Maximum step 100 ns. |
| [Fast](fast.cir) and [12 cases](fast.csv) | 2.98 A load, 1 µs through 2 ms gaps at 0.3 or 3 µH. Maximum step 10 ns. |
| [Bounce](bounce.cir) and [24 cases](bounce.csv) | Three openings with equal open and closed intervals of 1 to 100 µs. Zero or 2.98 A demand. Maximum step 100 ns. |

The cold and residual sweeps combine 30 or 150 mΩ lead resistance, 0.3 or 3 µH lead inductance, 0.3 or 2 nF TVS capacitance and 9.5 or 10.5 Ω for both damping resistors together. Corners 0 and 1 use 110 nF and 4 µF. Corners 2 and 3 use 242 nF and 12 µF. Even corners use 7 µH and odd corners use 12 µH for L7. This sampling does not exhaust independent component tolerances.

During the interruption study, a 10 mΩ contact opens at 20 ms with a 50 mΩ lead and a modeled cable freewheel path. Demand falls from full current at 16.1 V to zero at 15.6 V. The fast and bounce tests assume 30 mΩ leads, 7 µH with 50 mΩ winding resistance, 242 nF, 12 µF, 2 nF TVS capacitance and 9.5 Ω resistors. The fast study opens at 2 ms. Its load ramps from 0.5 to 1.5 ms. Measurements start at the first return and end 500 µs after the last return.

The CSVs use SI units. plug is the peak jack current, vpeak the maximum fused voltage and tvs the peak absolute D2 current. ppeak and energy apply to R56, pk57 and e57 to R57. lpk gives peak absolute choke current. sysmin and sysmax refer to SYS_IN. In fast.csv, fall and fallsys are minima during the gap, and returnpk also includes the opening event.

## Matched reconnection comparison

[Reference circuit](comparison/baseline.cir) isolates the gate-controlled bypass from [the earlier input study](https://github.com/dbiersach/12v-8-rail-breadboard-power-supply/blob/6c98353499460ac6da6287f67d5e0a75a3b47cee/rev6/simulation/ltspice/interruption.cir). It is a comparison only. [Return circuit](return.cir) uses the current board. Both use 50 ns maximum steps, 0.3 µH leads and a 50 ms interruption. From 70 to 70.5 ms the measured simulation peaks are 18.9722 A and 2.79045 A. The [overlay](comparison/reconnect.csv) interpolates saved points on a 5 ns display grid. The [return samples](return-traces.csv) include both resistor currents and the input nodes. The solver step and the display interval are separate quantities.

All 178 swept input cases, two matched runs and ten switching decks completed. The comparison does not establish a safe hot-plug rating. The integrator must verify current, local overvoltage and recovery with the chosen adapter.
