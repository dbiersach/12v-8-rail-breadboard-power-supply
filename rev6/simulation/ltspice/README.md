# Rev 6 supply and Rev B tester in LTspice

The [Rev 6 guide](../../manual/Theory-of-Operation.md#p24) explains these simulations. The circuits use simple text netlists. LTspice 26.2.1 for Windows runs them with no extra symbols. Open a circuit in LTspice with both include files in this directory, or run `LTspice.exe -b base.cir` here if the executable is on your path. An uncompressed waveform can take about 2 GB. Read the final time and measurements in the log before using any waveform. The [TI model comparison](manufacturer/README.md) needs additional local libraries.

## Schematic and model conventions

[The supply](supply.inc) models the input network, a peak current switching approximation for U1, U3, U4 and U7, controlled pass elements for U8, U11 and U12, and simple pass and ground currents for U2, U5 and U6. The [tester and test cable](tester.inc) connect nine J2 positions to the thirteen Rev B contacts. See the [cable wiring](../../README.md#rev-b-test-cable). A direct connection would leave the load bank floating.

Each live path has two 20 mΩ contacts and a 10 mΩ lead. J2.4 carries the load return. The model adds 20 mΩ for that contact, 10 mΩ for the lead and 5 mΩ for the four parallel P3 contacts. The 35 mΩ total assumes equal sharing at P3. TST6 senses the cable side of the J2.4 contact. TST3 senses output ground through J2.7. The model omits meter current, cable inductance in the fixture and splice resistance. Measure the actual contact and lead drops before relying on these estimates. In the [Digital run](digital.cir), V(tst10,tst3) peaks at +15.83 mV during loading and averages +5.51 mV from 59 to 60 ms. At 35 mΩ these correspond to about 452 mA and 158 mA through J2.4. Follow the specified order. Other combinations can give larger currents.

Each nominal run begins with a discharged board, SW1 commanded on and all tester switches open. A 680 µF reservoir starts at 12 V with 40 mΩ ESR. The model supplies up to 3 A through 35 mΩ to replenish the reservoir. The cable contributes 100 mΩ and 1.5 µH. F1 contributes 25 mΩ. Ground at the adapter is gin. Node 0 is output ground. L5 models leakage inductance and winding resistance only. The simulations omit contact bounce, input cable capacitance, thermal feedback, magnetic coupling and core saturation.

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

The [summary](profiles.csv) uses trapezoidal time averages from the sample immediately before the final millisecond to the last sample. J2 power sums each output voltage times its signed current through the 50 mΩ path to the live post. Resistor power sums the square of each switched voltage relative to TST10 divided by the corresponding equivalent resistance. For example, 17.713 W into J1 minus 15.602 W out at J2 gives about 2.11 W for Digital. The [rail records](rails.csv) include the last millisecond and extrema during loading. For the [startup table](startup.csv), the first 0.5 ms defines the connection pulse. The inductor start criterion is 0.1 A. Time near the U12 limit counts samples within 1 mA of the limit before the first load. U12 energy covers the whole interval before that load.

The startup and step files select the first actual sample at or after each display time. Time in the first column is the display grid in ms. Peaks and averages use the full raw data. Plot decimation can hide a peak. The six full runs reach their specified end times and the connector deck completes all 18 steps. No board measurements are included.

## R56 pulse rating

The Rev 6 BOM specifies [Yageo SR1206JR-7T1R5L](https://jlcpcb.com/partdetail/C7084861), a 1.5 Ω ±5% anti-surge resistor. JLCPCB listed 5,111 pieces of C7084861 on December 28, 2026. The supplier must confirm stock and extended-part charges when quoting assembly. The SR1206 body measures 3.10 × 1.60 mm nominally. Its two terminals fit the existing nonpolar 1206 lands. R56 connects +12V_FUSED to DAMP. C70 returns DAMP to GND_IN. Opening SW1 leaves this branch connected to J1.

LTspice models R56 as a resistance. The six full runs, the three precharged TI runs and the 18 connector cases use 1.5 Ω. The model has no resistance drift, damage threshold, package inductance or thermal feedback. The 750 mW continuous rating does not set a limit on instantaneous pulse power.

Run `LTspice.exe -b r56-pulse.cir` here. The [pulse deck](r56-pulse.cir) uses the open-switch connector circuit, Gear integration at 27 °C and a maximum 2 ns step over 250 µs. Node gin connects to node 0 through a 0 V sensing source. C61 and C70 start discharged with 8 and 5 mΩ series resistance respectively. Only the adapter reservoir starts charged. The voltage and capacitance ranges explore sensitivity. They do not specify an approved adapter or guarantee the effective capacitance under DC bias.

| Variable | Values |
| --- | --- |
| Adapter and initial reservoir voltage | 11.4, 12, 12.6 V |
| R56 | 1.425, 1.500, 1.575 Ω |
| C61 and C70, varied independently | 0.5, 1, 1.2 times 1 µF and 10 µF respectively |
| Cable inductance | 0.5, 1.5, 3 µH |
| Cable resistance | 50, 100, 200 mΩ |

For each cable pair, `ncase` counts 81 combinations with C70 changing fastest, followed by C61, R56 and voltage. The [729 results](r56-pulse.csv) follow the LTspice step order. Plot `V(fused,damp)*I(R56)` for instantaneous power. Integrate over the entire run for energy. The [power traces](r56-power.csv) use linear interpolation at 50 ns intervals for display only.

| Case | R56 | Cable | Peak power | Energy | Equivalent width |
| --- | --- | --- | --- | --- | --- |
| 63 | 1.425 Ω | 0.5 µH | 150.75 W | 0.929 mJ | 6.16 µs |
| 243 | 1.575 Ω | 3 µH | 92.96 W | 0.961 mJ | 10.34 µs |

![R56 dissipates more energy in the wider pulse despite its lower peak](../../manual/figures/r56-power.png)

Both cases use 12.6 V, 50 mΩ, C61 at 1.2 µF and C70 at 12 µF. In case 63, (10.2854 A)² × 1.425 Ω gives 150.75 W. Dividing the integrated energy by this peak gives the duration of a rectangular pulse with equal energy and peak power. That duration differs from the time for the current to decay. [Vishay technical note 28810, page 2](https://www.vishay.com/docs/28810/pulseloadhandling.pdf#page=2) illustrates the approximation.

Use the [Yageo SR data sheet, figure 7-4](https://yageogroup.com/content/Resource%20Library/Datasheet/PYU-SR_20105_ROHS_L.pdf#page=8) for repetitive pulses on a 1206 with J tolerance. Equivalent widths range from 3.01 to 12.74 µs. Reading the curve at 20 µs gives about 330 W, more than twice the highest simulated peak. This comparison uses a longer pulse than any equivalent rectangle. It estimates margin for selecting a part. Yageo does not specify a lifetime for this exact ringing waveform.

The supplier must confirm the actual pulse shape, contact bounce, resistance drift, board temperature and average power including ripple. For example, ten independent 0.961 mJ pulses per second would average 9.61 mW before other losses. This arithmetic example sets no permitted repetition rate. Keep the adapter deenergized while connecting J1. The model reaches 18.69 A through the cable and 15.98 V at TP1 relative to TP2 in separate cases. J1, D2 and U12 need independent qualification.
