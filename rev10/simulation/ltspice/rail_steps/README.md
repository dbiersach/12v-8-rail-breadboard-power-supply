# Rev 10 rail voltage, load current and temperature

**Keep fabrication and student use on hold.** The modeled voltage at the load can leave the provisional ±5% window during a fast change even when the settled voltage passes. A separate protection model predicts possible shutdowns. The installed leads, load capacitance and response of the assembled board need supplier qualification.

The [startup and fault study](protection/README.md) connects the shunt monitors to the shutdown circuit. With 50 nH per conductor and 10 µF directly across each load, capacitor charging trips the simulated supply on the 25 and 50 mA settings. The load steps below start after charging and cannot establish startup compatibility.

The [coil and motor cases](inductive/README.md) distinguish an opening at the load from power returning through intact leads. The [behavioral targets](protected_outputs/README.md) cover protection timing and switching ripple. The [routed design study](../../../engineering/protected/README.md) covers startup, component tolerances, switch and copper loss, a floating return, motor faults and 16 heatsinks.

## What reaches the load

The five positive loads increase together, followed by the five negative loads. Each pair shares its own return lead to the center contact. When current changes, voltage develops across both lead inductances. The load capacitor supplies some current during the rise and can send current back during release. The voltage and current oscillations decay in these simulations.

![Rev 10 load voltage and R203 current for three lead and capacitor combinations](j6_step.png)

The [ten-rail model](rail_steps.py) uses the fitted output paths. Unless specified, each load changes conductance from 25 to 500 mA at its rated voltage. This lets the current respond to the voltage. For example, 3.3 V / 0.500 A gives 6.6 Ω. With both polarities loaded in base.cir, +3.217637 V / 6.6 Ω gives +487.52 mA at J6.3. The [current.cir case](rails.csv) instead draws a fixed 500 mA per rail.

| Deck | Each lead | Load capacitor | Edge | Highest error across ten rails | J6.3 minimum | J6.3 maximum | Longest settling time |
|---|---:|---:|---:|---:|---:|---:|---:|
| base.cir | 100 nH | 1 µF | 10 µs | 2.68% | 3.212 V | 3.331 V | 12.1 µs |
| fast.cir | 100 nH | 1 µF | 1 µs | 4.48% | 3.158 V | 3.385 V | 7.5 µs |
| long_dense.cir | 500 nH | 1 µF | 1 µs | 10.62% | 2.950 V | 3.617 V | 45.0 µs |
| long_slow.cir | 500 nH | 1 µF | 10 µs | 3.66% | 3.183 V | 3.360 V | 26.6 µs |
| bulk.cir | 500 nH | 10 µF | 1 µs | 3.71% | 3.178 V | 3.364 V | 20.8 µs |
| short_bulk.cir | 100 nH | 10 µF | 1 µs | 2.65% | 3.213 V | 3.330 V | 9.6 µs |

In [long_dense.cir](j6_minima.csv), 1.93 µs into the first edge, the voltage before the modeled outgoing inductance is +3.271623 V relative to TP4. Subtract 0.171986 V across the outgoing inductance and 0.149955 V on the return to get +2.949682 V across the load. The converter reservoir is at +3.328422 V. The modeled lead voltages account for most of this dip. Both ±5 V and ±3.3 V pairs cross the screen. With 250 mA nominal demand in long_250.cir, J6.1 reaches -3.471 V on release, 5.17% above nominal magnitude.

The [rail table](rails.csv) includes signed shunt currents. A negative current is normal for a negative supply. R203 on J6.3 spans -196 to +655 mA in long_dense.cir, including a short reversal. The [event table](events.csv) measures settling from the start of each edge until the voltage stays within 0.5% of nominal voltage around its final mean for the rest of that interval. Zero means the waveform stays inside that band throughout. This comparison does not set an acceptance limit.

## J6 switching cross-check

The [24 switching simulations](switching.csv) use the [routed U2 and U13 circuits](../switching/resistance/README.md) one at a time. With 500 nH in each lead, 1 µF across the load and 1 µs edges, long_lead/u2_fine.cir ranges from +2.907 to +3.676 V. long_lead/u13_fine.cir ranges from -3.686 to -2.915 V. Changing the edge to 10 µs reduces the worst error to 4.34% across the pair. For all six combinations, changing the maximum step from 10 to 5 ns moves each voltage extreme by less than 0.1 mV. The final light-load means return within 1 mV of their starting values.

The [switching approximation](../switching/peak_pwm.inc) uses 500 kHz forced PWM, a 350 nH bead model, half nominal capacitance on the board and a 19 V source through 50 mΩ. Each circuit starts precharged, uses trapezoidal integration at 27 °C and runs for 5 ms. The load rises at 3 ms and falls at 4 ms. Means cover the last 100 µs of each plateau. Extrema cover 2.9 to 5 ms. The converter ground is node 0. On U13 the board return is node g. Both cases measure V(dut,ret).

The [LMR51420XFDDCR data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf) identifies the fitted variant. The [controller model](../switching/README.md) approximates its internal loop. The ten-rail model omits switching cycles and has limited sensitivity to bus voltage while the stages have headroom. Neither model establishes phase margin, actual ripple, noise or stability with arbitrary loads.

## Current limiting and possible trips

The [power table](power.csv) shows that U12 reaches the modeled 3.358 A ceiling during recovery from the line dip in base.cir. The constant-source control steady_line.cir peaks at 2.539 A. The bus remains above 17.89 V in base.cir. The model omits the adapter's actual retry behavior.

The [protection replay](protection.csv) feeds the ten signed current waveforms into copies of [trip.cir](../trip.cir). The shunts, threshold ladder, comparator inputs and fault memories remain in the circuit. The replay has no feedback to the load simulation. Once any memory sets, later simulated values describe the demand if the supply kept running. They cannot predict which lights would remain on in hardware.

- No memory sets in base, fast, long_slow or short_bulk at the 500 mA setting. The 600 mA positive control sets the J2.3 memory.
- In long_lead and long_dense the J2.1 and J3.1 memories set when the positive loads fall while the negative loads remain high. The two time grids disagree on J4.1 and J2.3, with margins near 1 mV. The order of the first trip is uncertain.
- With 10 µF per load in bulk, J2.3 crosses first, about 5 µs after the negative loads rise. The modeled peak at its comparator input exceeds the threshold by 112 mV. The smaller voltage excursion alone cannot justify adding capacitors.
- In long_100 the negative channels cross their thresholds on the 100 mA setting by 1 to 8 mV. Part tolerances and the actual monitor response could change the result. The 250 mA case uses the 500 mA setting.

The [INA214CIDCKR data sheet, page 6](https://www.ti.com/lit/ds/symlink/ina210.pdf#page=6) lists typical 30 kHz bandwidth and 0.4 V/µs slew rate. The nominal model uses a single 5.305 µs pole. The _slew cases cap the current charging 5.305 nF at ±2.122 mA. Both produce the same memory decisions. The simplified monitor model omits device spread and actual saturation recovery. The replay uses 20 ns maximum steps and four windows from 40 µs before to 120 µs after each load edge. The first_us column uses replay time. The edges fall at 40, 240, 440 and 640 µs.

## Heat at sustained demand

The [thermal table](thermal.csv) projects the 264 to 265 ms losses to equilibrium in 25 °C air. The [six-layer solver](../../thermal/board_model.py) uses 0.5 mm cells. The front and back heat transfer coefficients in W/(m²·K) are 8 and 8 for open, 5 and 6 for reduced, and 3 and 4 for restricted. These are assumptions. The predicted temperatures describe the PCB if demand persists, even if protection would interrupt it.

| Nominal current on each rail | Deck | Heat | Open board peak | Reduced airflow peak | Warmest sensor pad in open air |
|---|---|---:|---:|---:|---:|
| 50 mA | light.cir | 2.45 W | 48.7 °C | 52.2 °C | 36.4 °C |
| 100 mA | long_100.cir | 2.54 W | 48.9 °C | 52.6 °C | 36.7 °C |
| 250 mA | long_250.cir | 3.07 W | 50.7 °C | 55.0 °C | 38.4 °C |
| 500 mA | base.cir | 4.73 W | 57.2 °C | 63.7 °C | 43.9 °C |

For base.cir, 48.354 W at J1 minus 43.624 W leaving the modeled board gives 4.730 W. The solver dissipates 2.390 W through the front and 2.340 W through the back. The [heat allocation](../../thermal/heat_sources.py) assigns the lumped outgoing connection loss to the shunt and socket. The [U4 and U6 loss estimate](../../lm76003/README.md) includes the 7 mA BIAS allowance. The temperatures are sensitive to that assumption. The calculation omits thermal feedback into component values.

The supplier must qualify the guard, supports, leads and adapter as an assembly. Apply the [bench guide](../../../output/pdf/Rev10-Bench-Test-Guide.pdf) prerequisites, discharge rules, stop conditions and load restrictions. Require idle temperatures first, simultaneous socket and load readings, signed shunt current and the first trip signal. Check voltage recovery during line changes and both polarities of load release. Actual lead impedance, capacitance, trip timing and accessible temperatures remain unknown. No continuous rating follows from this study.

## Reproducing the study

Keep this folder beside [supply.inc](../supply.inc) and retain the sibling simulation and verification directories. Use LTspice 26.2.1 for Windows, Python with NumPy, SciPy, Pillow and Matplotlib, and Poppler's pdftoppm on PATH. The scripts generate separate .cir and .plt copies under runs. For example, the base case uses runs/base/base.cir. The [case definitions](rail_steps.py) and [loss equations](../../lm76003/loss.inc) require no private device library.

Run these commands from this directory with the installed LTspice executable in $lt.

```powershell
python rail_steps.py $lt
python measure_steps.py
python replay_current.py $lt
python switching_check.py $lt
python plot_steps.py
```

The [averaged decks](rail_steps.py) copy the [thermal probes](../../thermal/plugtyp.cir). TP4 is node 0 and the adapter return is gin. The source starts at 19.338 V with a precharged reservoir, 35 mΩ source resistance and 100 mΩ, 1.5 µH cable. The board and load capacitors start discharged. Each outgoing path includes 20 mΩ beyond its shunt and each return has 35 mΩ, except J6 with 50 mΩ outgoing and 10 mΩ return. The lead inductors have no mutual coupling. Each load capacitor has 20 mΩ series resistance. Lead inductances are trial values, independent of physical length.

The loads reach 25 mA nominal at 252 ms. Positive loads rise at 255 ms, negative loads at 257 ms. The source falls to 18.6 V over 100 µs at 260 ms and recovers at 265 ms except in steady_line. Positive loads fall at 268 ms, negative loads at 271 ms. [Measurements](measure_steps.py) cover 254 to 274 ms with 500 µs final means. LTspice saves the final 25 ms starting at 250 ms. Plot time zero corresponds to 250 ms. The 14 to 15 ms power window therefore covers 264 to 265 ms.

The decks use Gear integration at 27 °C with a maximum step of 1 µs or 250 ns. The fine case repeats base at 250 ns. The long_dense case adds 25 ns breakpoints for 60 µs after each load edge. The half_cap case halves capacitances scaled by capfactor. The series case raises eight discrete fuse resistances from 78 to 153 mΩ. The combined stress case applies both changes, 200 mΩ input cable resistance, 500 nH per lead, 1 µs edges and ideal current loads. It reaches +2.905 V on J6.3. These sensitivities do not bound manufacturing tolerances.
