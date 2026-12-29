# Rev 6 fanless supply studies

Open the .cir files in LTspice 26.2.1 for Windows and run each transient study with the includes in the same directory. The [theory guide](../../manual/Theory-of-Operation.md) explains the design. The decks contain project behavioral models and standard LTspice elements. No licensed manufacturer model files are required. Use the repository terms for project material. Manufacturer data sheets remain with their publishers.

## Startup and loading

[Supply](supply.inc) represents eight converters as averaged current sources with a 5 µs control lag and a nominal 4.5 ms internal ramp. Each input draws output power plus estimated conduction and switching losses. The inverters scale the estimated inductor current by 1 + |Vout| / Vbus. The stage model uses 205 mΩ equivalent switch resistance, 28 or 42 mΩ winding resistance and a loss allowance of 78 mW plus 86 mW per ampere of output. These are engineering assumptions. They exclude detailed magnetics, clock interaction, reverse current, dead time, compensation, frequency-dependent losses and temperature feedback.

Q2 and Q3 reduce to one forward path. U12 uses the divider, an approximate 10 µA SHDN pull-up, a 2 V trip, a ramp and a forward current limiter. L5 represents leakage inductance and winding resistance. U8 and U11 use approximate threshold, ramp and current models. Fuses have fixed resistance. The model omits latch dynamics, arc effects and actual fuse clearing.

Node 0 is TP4 and gin is TP2. The adapter reservoir starts charged and the board starts discharged. Gear integration at 27 °C uses a 500 ns maximum step over 95 ms, UIC and no compression. Unless noted, the adapter is a 19 V source with a 3.42 A limiter, 35 mΩ behind a 680 µF reservoir with 40 mΩ ESR, a 100 mΩ lead and 1.5 µH. SW1 releases at 1 ms. The line moves to 18.05 V at 80 ms and back at 85 ms over 100 µs per edge. Low-line runs stay at 18.05 V.

| Deck | Stimulus |
|---|---|
| [Light](light.cir) | Internal loads only |
| [Base](base.cir), [Analog](analog.cir), [Digital](digital.cir) | Remapped [Rev B fixture](tester.inc) with 20 mΩ contacts, 10 mΩ leads and 30 mΩ switches. No external -3.3 V load. |
| [Positive](positive.cir), [negative](negative.cir) | Four loads of one polarity and a shared 35 mΩ return |
| [Full](full.cir) | Eight outputs rise to 500 mA each from 71 to 72 ms |
| [High line](highline.cir), [low line](lowline.cir) | Full load at 19.95 V or 18.05 V. Low line uses 45% of the scaled ceramic values. |
| [Higher losses](resistance.cir) | Low line, 150 mΩ cable and [higher resistance](resistance.inc). L7 uses 31 mΩ, Q2 35 mΩ, U12 50 mΩ and output fuses 210 mΩ. Equivalent switch resistance rises to 330 mΩ and winding resistance to 135%. Fixed and current-dependent allowances are 115 mW and 122 mW/A. |

[Results](results.csv) average jack power V(jack,gin) × I(Lcable) and rail readings over 94 to 95 ms. Socket power sums signed voltages times signed output currents. Rev B currents follow the eleven resistive branches with the shared return drop. Ground current is positive for net positive loading. The pp columns exclude switching ripple. hp and hn are TP6 minimum and negative 15 V reservoir maximum. lowbus covers 80 to 85 ms, postmin covers 71 to 95 ms at SYS_IN and plug and running separate jack peaks at 1 ms. pulse and p57 are first-millisecond joules. The last column is a design-budget mean at 3.5 °C/W. [Trace samples](full-traces.csv) are decimated. Use the decks for peak values.

## Switching currents and temperature

[Switching](switching.cir) uses an ideal 18.25 V bus, 400 kHz complementary switches, 245 and 165 mΩ on-resistance, charged capacitors at 50% nominal value and initial inductor currents near their valleys. Fixed duty includes the estimated winding and switch drops at 500 mA. Positive stages use Vout / Vin as the starting ratio. Negative stages use |Vout| / (Vin + |Vout|). The 27 °C Gear run uses a 10 ns maximum step. [Results](switching.csv) span 2.75 to 3 ms. Input power of 36.314 W less 35.425 W at the eight raw reservoirs gives about 0.89 W of modeled stage loss before gate drive, transitions, core loss, filters or protection. These ripple values describe the raw nodes with fixed duty. They cannot validate feedback or stability.

[Thermal shutdown](thermal.cir) applies a synthetic 30 to 56 to 40 °C sensor signal with 55 °C trip and 45 °C release under light load. The [measurements](thermal.csv) cover the low SHDN state and maximum U12 current at 78 to 90 ms, bias at 70 to 75 ms and bus recovery at 179 to 180 ms. Zero U12 current does not imply discharged output capacitors.

[Passive cooling](passive.cir) uses volts for degrees Celsius, amperes for watts and ohms for °C/W. The [nine points](passive.csv) are steady-state resistor networks with no thermal mass or shutdown. The 1 ms analysis interval only samples the DC solution. Each fin contributes two 92 × 20 mm faces. The twelve fins total 0.04416 m². Use 0.0138 m² for the effective base and projected radiation area and 0.015 m² for the PCB top. One sixth of total loss flows through the local spreading resistance. These coefficients bracket assumptions, with no measurement or fluid simulation behind them.

| Case | Top combined W/(m²·K) | Fin convection W/(m²·K) | Projected radiation W/(m²·K) | Board to sink °C/W | Local °C/W |
|---|---|---|---|---|---|
| 1 strong | 11 | 6 | 5 | 1 | 6 |
| 2 middle | 9 | 4 | 4 | 1.5 | 8 |
| 3 weak | 7 | 2 | 3 | 2.5 | 10 |

At 4.239 W in case 2 the mean rises 4.239 × 2.9793 = 12.63 °C. The local patch adds 4.239 × 8 / 6 = 5.65 °C. At 30 °C ambient this gives 48.28 °C. The 6 W stress case exceeds 60 °C in case 3. Verify natural convection with the final guard, foot clearance, orientation and pad compression. See [TI's thermal layout discussion](https://www.ti.com/lit/an/snva419c/snva419c.pdf) and the [cooler drawing](../../mechanical/passive-cooling.pdf).

## Input studies

The node pch in the decks corresponds to SYS_IN on the [schematic](../../19v-8rail-rev6-schematic.pdf). R56 parallels L7. R57 connects SYS_IN to DAMP_IN (damp in the model) and C70 returns to GND_IN. C61 returns directly from SYS_IN to GND_IN. The nominal model uses 10 µH, 22 mΩ, 220 nF and 10 µF. U12 sees the required local input bypass. Verify effective capacitance and inductance at temperature and bias. The averaged studies at low line use 120 nF for C61.

The input-only studies use 19.95 V, 27 °C, Gear integration, a precharged 680 µF source, lumped lead inductance and a simplified TVS. These decks test the passive network separately from the switching converters. Their load approximates the downstream demand. They omit the behavior of a specific adapter, nonlinear choke saturation, connector arcing, frequency-dependent parasitics and the detailed U12 reset sequence.

| Deck and output | Conditions |
|---|---|
| [Cold](cold.cir) and [64 cases](cold.csv) | Empty input, U12 off. First 1 ms, 10 ns maximum step. |
| [Residual](residual.cir) and [64 cases](residual.csv) | Same grid, 9 V initial charge on C61 and C70. |
| [Interruption](interruption.cir) and [14 cases](interruption.csv) | 2.3 A running load. Seven gaps from 5 µs through 50 ms, at 0.3 or 3 µH. Maximum step 100 ns. |
| [Fast](fast.cir) and [12 cases](fast.csv) | 2.98 A load, 1 µs through 2 ms gaps at 0.3 or 3 µH. Maximum step 10 ns. |
| [Bounce](bounce.cir) and [24 cases](bounce.csv) | Three openings with equal open and closed intervals of 1 to 100 µs. Zero or 2.98 A demand. Maximum step 100 ns. |

The cold and residual sweeps combine 30 or 150 mΩ lead resistance, 0.3 or 3 µH lead inductance, 0.3 or 2 nF TVS capacitance and 9.5 or 10.5 Ω for both damping resistors together. Corners 0 and 1 use 110 nF and 4 µF. Corners 2 and 3 use 242 nF and 12 µF. Even corners use 7 µH and odd corners use 12 µH for L7. This sampling does not exhaust independent component tolerances.

During the interruption study, a 10 mΩ contact opens at 20 ms with a 50 mΩ lead and a modeled cable freewheel path. Demand falls from full current at 16.1 V to zero at 15.6 V. The fast and bounce tests assume 30 mΩ leads, 7 µH with 16 mΩ winding resistance, 242 nF, 12 µF, 2 nF TVS capacitance and 9.5 Ω resistors. The fast study opens at 2 ms. Its load ramps from 0.5 to 1.5 ms. Measurements start at the first return and end 500 µs after the last return.

The CSVs use SI units. plug is the peak jack current, vpeak the maximum fused voltage and tvs the peak absolute D2 current. ppeak and energy apply to R56, pk57 and e57 to R57. lpk gives peak absolute choke current. sysmin and sysmax refer to SYS_IN. In fast.csv, fall and fallsys are minima during the gap, and returnpk also includes the opening event.

## Matched reconnection comparison

[Reference circuit](comparison/baseline.cir) isolates the gate-controlled bypass from [the earlier input study](https://github.com/dbiersach/12v-8-rail-breadboard-power-supply/blob/6c98353499460ac6da6287f67d5e0a75a3b47cee/rev6/simulation/ltspice/interruption.cir). It is a comparison only. [Return circuit](return.cir) uses the current board. Both use 50 ns maximum steps, 0.3 µH leads and a 50 ms interruption. From 70 to 70.5 ms the measured simulation peaks are 18.9722 A and 3.06968 A. The [overlay](comparison/reconnect.csv) interpolates saved points on a 5 ns display grid. The [return samples](return-traces.csv) include both resistor currents and the input nodes. The solver step and the display interval are separate quantities.

All 178 swept input cases, two matched runs and ten load decks, the switching and shutdown decks and nine thermal cases completed. The comparison does not establish a safe hot-plug rating. The integrator must verify current, local overvoltage and recovery with the chosen adapter.
