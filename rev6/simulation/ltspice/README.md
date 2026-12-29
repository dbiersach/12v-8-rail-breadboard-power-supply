# Rev 6 switching and input studies

Open the .cir files in LTspice 26.2.1 for Windows and run each transient study with the includes in the same directory. The [theory guide](../../manual/Theory-of-Operation.md) explains the design. The decks contain project behavioral models and standard LTspice elements. No licensed manufacturer model files are required. Use the repository terms for project material. Manufacturer data sheets remain with their publishers.

## Switching models

[Supply](supply.inc) uses four peak-current switching stages with approximate oscillator, internal compensation, current ramps and ideal control logic. The TPS54560 return nodes are n15 and n5. The board return TP4 is node 0. Adapter negative TP2 is gin. V(jack,gin) × I(Lcable) gives jack power. The common-mode choke model uses uncoupled leakage estimates. Fuses are fixed resistors. The model reduces Q2 and Q3 to forward conduction and U12 to an enable, ramp and limiter. The approximate SHDN pull-up and 1 V trip level affect startup time. U8 and U11 use unidirectional ramp models. The linear regulators draw current from their parent rails with idealized setpoints and dropout. Bootstrap operation, noise reduction, parasitic coupling, reverse recovery, loop accuracy, fault latching, hot resistance and thermal shutdown require separate checks.

Each 95 ms run uses Gear integration, a 40 ns maximum step, no waveform compression and 27 °C. UIC skips the DC operating point. The adapter reservoir starts charged, the board starts discharged and SW1 releases after 1 ms. The assumed adapter has 680 µF with 40 mΩ ESR and a source limited to 3.42 A behind 35 mΩ. Unless noted, lead resistance is 100 mΩ and inductance is 1.5 µH. The source ramps to 18.05 V over 100 µs from 80 ms, then returns over 100 µs from 85 ms. Cases starting at 18.05 V stay there.

| Deck | Stimulus |
|---|---|
| [light](light.cir) | Indicators and internal loads only |
| [base](base.cir), [analog](analog.cir), [digital](digital.cir) | Remapped Rev B [fixture](tester.inc) with 20 mΩ contacts, 10 mΩ leads and 30 mΩ switches. No external -3.3 V load. |
| [positive](positive.cir), [negative](negative.cir) | Four loads of one polarity through a shared 35 mΩ return |
| [full](full.cir) | Eight currents rise to 500 mA from 65 to 66 ms. No startup load other than board components. |
| [highline](highline.cir), [lowline](lowline.cir) | Full load at 19.95 V or 18.05 V. Low line uses 45% of the scaled ceramic values. |
| [resistance](resistance.cir) | Low line, 150 mΩ cable and [higher series resistances](resistance.inc), including 50 mΩ Q1, 35 mΩ Q2, 50 mΩ U12 and 130 mΩ F4 |

[Results](results.csv) use 94 to 95 ms for steady readings. Voltages are signed relative to TP4. The pp columns give peak-to-peak volts. Idealized regulator outputs can give zero ripple. hp and hn are the least available positive and negative parent voltages at TP6 and n15. lowbus covers 80 to 85 ms. pk1 through pk4 cover 65 to 95 ms. plug and running split the maximum cable current at 1 ms. pulse integrates R56 power in joules over the first millisecond.

For constant-current loads, sum each signed terminal voltage times its signed current. For Rev B, combine active parallel branches with switch resistance, add 50 mΩ per outgoing connection, then solve the shared 35 mΩ return drop. Subtract calculated socket power from simulated average jack power. The final four columns apply the thermal estimates in the guide. They omit spatial effects and switching losses missing from the model.

The [trace sample](full-traces.csv) selects the first point at or after each target time, every 1 µs up to 800 µs and then every 25 µs. Use the simulator measurements for extremes. The [plot definitions](plots.csv) document the manual figures. Simulation logs and large raw waveforms stay local.

## Input studies

The [cold](cold.cir) and [residual](residual.cir) studies use Gear, 10 ns maximum steps, 27 °C, 19.95 V, a precharged source and U12 off. Each 1 ms run sweeps cable resistance, inductance, capacitor factor, R56 tolerance and estimated TVS capacitance over 32 combinations. Residual applies a deliberately adverse 9 V initial source-to-gate bias. It is a sensitivity test with an imposed initial condition.

The [interruption](interruption.cir) study uses a 250 ns maximum step, 50 mΩ cable and a 10 mΩ switch with a freewheel path to represent an interrupted source. The estimated load rises to 2.3 A between 15 and 16 ms. It falls to zero as the precharge node drops from 16.1 to 15.6 V. At 20 ms the switch opens for 5 µs to 50 ms. Each measurement spans 500 µs from reconnection. The adapter impedance, contact dynamics, residual charge and load cutoff are assumptions.

The [cold](cold.csv), [residual](residual.csv) and [interruption](interruption.csv) tables use SI base units. plug is the maximum cable current, vpeak the fused voltage, tvs the maximum absolute D2 current, ppeak the peak R56 power and energy the integral of R56 power. Each of the 78 input cases and 10 switching decks completed. No simulated peak is a guaranteed hardware bound.
