# Rev 6 supply and Rev B tester in LTspice

The [Rev 6 guide](../../manual/Theory-of-Operation.md#p24) explains these simulations. The circuits use simple text netlists. LTspice 26.2.1 for Windows runs them with no extra symbols. Open a circuit in LTspice with both include files in this directory, or run `LTspice.exe -b base.cir` here if the executable is on your path. An uncompressed waveform can take about 2 GB. Read the final time and measurements in the log before using any waveform. The [TI model comparison](manufacturer/README.md) needs additional local libraries.

## Schematic and model conventions

[The supply](supply.inc) models the input network, a peak current switching approximation for U1, U3, U4 and U7, controlled pass elements for U8, U11 and U12, and simple pass and ground currents for U2, U5 and U6. [The tester](tester.inc) includes eleven loads, 13 contacts and four parallel return contacts. It retains TST3 and TST6 as separate sense connections and TST10 as the load return. In the absence of meter current both sense posts sit at 0 V.

Each nominal run begins with a discharged board, SW1 commanded on and all tester switches open. A 680 µF reservoir starts at 12 V with 40 mΩ ESR. The model supplies up to 3 A through 35 mΩ to replenish the reservoir. The cable contributes 100 mΩ and 1.5 µH. F1 contributes 25 mΩ. Ground at the adapter is gin. Node 0 is output ground. L5 models leakage inductance and winding resistance only. The simulations omit contact bounce, cable capacitance, thermal feedback, magnetic coupling and core saturation.

LTspice uses Gear integration, two threads, 27 °C, a maximum 25 ns step, no compression and explicit initial conditions with UIC. The simple PWM controllers run at 400, 630, 484 and 484 kHz respectively. They represent the gate drive and bootstrap action of C4, C30 and C44 implicitly. Internal compensation, error amplifiers and current thresholds are estimates. Timing and limit components can require a corresponding change to the control equations. The model uses fixed equivalent series resistance (ESR) and winding resistance, nominal passives unless specified, and ideal sensor paths. No device temperature follows from the LTspice temperature setting.

U12 uses an idealized divider, a rising ceiling at 2 µA / 2.2 nF, a 28.3 mΩ conducting path and a nominal 2.565 A limit. The 0.65 A limit below 1.9 V is an estimate. The timing node represents a ceiling, not a probe voltage. C72 charges from the estimated U4 enable bias. U7 has C71 across R44. The TVS model uses two opposing diodes in series with a simplified breakdown slope. The model omits U12 quiescent current, comparator hysteresis, propagation delay, fast trip, fault timing, thermal shutdown and automatic retry. In particular, [TI](https://www.ti.com/lit/ds/symlink/tps25947.pdf) describes fast recovery after overvoltage on the 470A. The simulation cannot qualify that response.

## Decks and initial conditions

| Deck | Electrical conditions | Loading and time |
| --- | --- | --- |
| [Base](base.cir) | Nominal | S6, S4, S7, S3, S9, S1, S10 |
| [Analog](analog.cir) | Nominal | S3, S9, S1, S10, S2, S11 |
| [Digital](digital.cir) | Nominal | Base then S5 and S8 |
| [Early](early.cir) | 12.6 V, 0.5 µH, 50 mΩ, 55% on ceramics marked capfactor, 1.98 nF ramp with 2.2 µA, 2.30 A limit, C72 at 19.8 nF and bias at 1.8 µA | Digital |
| [Late](late.cir) | 11.4 V, 3 µH, 200 mΩ, full ceramics, 2.42 nF ramp with 1.8 µA, 2.30 A limit, C72 at 24.2 nF and bias at 0.58 µA | Digital from 65 ms to 73 ms, stop at 80 ms |
| [Switch and line dip](switch.cir) | SW1 open for 2 ms, then closed. The source moves to 10.8 V at 54.1 ms and returns to 12 V at 55.1 ms with 100 µs edges. | Digital |
| [Cable sweep](connector.cir) | SW1 open, upstream circuit only, 18 combinations of L, R and capacitor scaling | 250 µs, maximum step 2 ns |

Loads close 1 ms apart starting at 45 ms and the runs stop at 60 ms except where indicated. Contacts contribute 20 mΩ each and switches 30 mΩ. The two sensitivity cases change several parameters at once. They are neither statistical limits nor permitted adapter voltages.

## Plot definitions and data

| Window | LTspice expressions | File or purpose |
| --- | --- | --- |
| 0 to 60 µs | `I(Lcable)`, `I(Blim)`, `V(fused,gin)`, `V(qout,gin)` | [Base plug pulse](plug.csv). TP1 is fused and TP2 is gin. |
| 0 to 45 ms | `V(bus)`, `V(tp6)`, `V(n15)`, `V(n5)`, `V(p5)`, `I(Blim)` | [Base startup](base-startup.csv). The late case extends to 65 ms. |
| 44 to 60 ms | `V(tst4,tst3)`, `V(tst7,tst3)`, `V(tst10,tst3)` | [Digital steps](digital-steps.csv). The late case spans 64 to 80 ms. |
| 59.975 to 60 ms | `I(L1)`, `I(L2)`, `I(L3)`, `I(L4)` | [Digital detail](digital-detail.csv) |
| Final 1 ms | `V(jack,gin)*I(Lcable)`, `V(fused,qout)*I(Blim)` | Jack and U12 power in watts |
| 0 to 250 µs | `I(Lcable)`, `V(fused)`, `I(R56)`, `I(D2)` | [Open switch sweep](connector.csv). R56 energy integrates 1.5 × I(R56)² over the full pulse. |

The [summary](profiles.csv) uses trapezoidal time averages from the sample immediately before the final millisecond to the last sample. J2 power sums each output voltage times its signed current through the 20 mΩ contact. Resistor power sums the square of each switched voltage relative to TST10 divided by the corresponding equivalent resistance. For example, 17.733 W into J1 minus 15.619 W out at J2 gives about 2.11 W for Digital. The [rail records](rails.csv) include the last millisecond and extrema during loading. For the [startup table](startup.csv), the first 0.5 ms defines the connection pulse. The inductor start criterion is 0.1 A. Time near the U12 limit counts samples within 1 mA of the limit before the first load. U12 energy covers the whole interval before that load.

The startup and step files select the first actual sample at or after each display time. Time in the first column is the display grid in ms. Peaks and averages use the full raw data. Plot decimation can hide a peak. The six full runs reach their specified end times and the connector deck completes all 18 steps. No board measurements are included.
