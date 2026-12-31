# Rev 10 with lower U4 and U6 losses

**Keep the build on hold.** The open board misses the 45 °C target at 25 °C ambient with ten simultaneous 500 mA loads. Automatic mode helps most at idle. Lower frequency helps at full load. Rev 10 retains fanless operation and 500 kHz forced PWM. The higher cooling coefficients below are sensitivity cases. See the [mixed-load study](../../ltspice/mixed_load/README.md) for the electrical priorities and supplier checks.

## What limits the open board

Each figure below is a calculation for the same six-layer Rev 10 copper, 15 µH inductors and 8 W/(m²·K) effective cooling on each face. The [electrical table](operating_points.csv) reports final-window averages from LTspice. The [surface table](surfaces.csv) reports steady PCB peaks from the thermal solver. These are estimates of copper temperatures, not component case or junction ratings.

| Model | BIAS and mode | U4 W | U6 W | Board W | Idle peak °C | Full-load peak °C |
|---|---|---:|---:|---:|---:|---:|
| fitted | Local ground, forced PWM at 500 kHz | 0.796 | 0.696 | 4.731 | 50.1 | 57.6 |
| auto | Local ground, Auto at 500 kHz | 0.792 | 0.693 | 4.725 | 35.2 | 57.5 |
| output | Board GND directly, forced PWM at 500 kHz | 0.668 | 0.568 | 4.468 | 45.9 | 53.8 |
| both | Board GND directly, Auto at 500 kHz | 0.665 | 0.565 | 4.462 | 35.2 | 53.7 |
| diode500 | Diode feed, Auto at 500 kHz | 0.667 | 0.567 | 4.466 | 35.2 | 53.7 |
| local400 | Local ground, forced PWM at 400 kHz | 0.657 | 0.573 | 4.460 | 46.0 | 53.5 |
| local300 | Local ground, forced PWM at 300 kHz | 0.526 | 0.457 | 4.204 | 42.1 | 49.5 |
| pwm400 | Board GND directly, forced PWM at 400 kHz | 0.555 | 0.471 | 4.249 | 42.7 | 50.4 |
| pwm300 | Board GND directly, forced PWM at 300 kHz | 0.450 | 0.380 | 4.045 | 39.7 | 47.2 |
| diode300 | Diode feed, forced PWM at 300 kHz | 0.452 | 0.381 | 4.049 | 39.8 | 47.3 |

The wattages use plugtyp.cir at full load. The common source settings give about 19 V at J1. The idle column uses idle.cir with no external load. Under the four 50 mA loads in paired50.cir, Auto with the fitted BIAS wiring gives 36.3 °C instead of 49.3 °C. Auto can change the light-load noise spectrum and response to reverse current. Neither effect appears in the averaged loss model.

The floor case leaves only mean winding loss and 0.1 mW per IC. The **hottest point moves to U5** and reaches 44.77 °C at nominal line. A further thermal sensitivity called zero removes all four U4, U6, L3 and L11 heat sources while retaining the floor case's other losses. The peak reaches 44.97 °C at low line, 44.62 °C at nominal line and 44.32 °C at high line. The zero case does not recalculate input losses. Differences this small cannot establish compliance. Reducing only these two converter losses leaves no credible full-load margin.

## Heat transfer needed without heatsinks

The table gives the highest front peak among plugmin.cir, plugtyp.cir and plugmax.cir with ten loads of 500 mA each. The heat transfer coefficient h includes convection and radiation on each face. The open-board assumption is 8 W/(m²·K). Larger coefficients represent hypothetical improvements. They do not specify a fan speed.

| h on both faces, W/(m²·K) | Fitted at 25 °C | Local BIAS, 300 kHz at 25 °C | Local BIAS, 300 kHz at 30 °C | Diode feed, 300 kHz at 30 °C |
|---:|---:|---:|---:|---:|
| 8 | 58.0 °C | 49.7 °C | 54.7 °C | 52.3 °C |
| 12 | 53.1 °C | 45.5 °C | 50.5 °C | 48.3 °C |
| 16 | 50.6 °C | 43.3 °C | 48.3 °C | 46.2 °C |
| 24 | 47.9 °C | 41.0 °C | 46.0 °C | 44.1 °C |
| 48 | 44.8 °C | 38.5 °C | 43.5 °C | 41.7 °C |

The 30 °C columns add 5 °C to the 25 °C solution at fixed losses and cooling. The fitted board at the strongest cooling reaches 44.84 °C in 25 °C air. That margin is smaller than the model uncertainty.

The 300 kHz case with the fitted BIAS wiring illustrates how airflow affects the peak. At nominal input, J1 supplies about 48.16 W and the sockets deliver 43.95 W. The difference is 4.20 W. At 25 °C ambient the nominal peak falls from 49.5 °C to 43.1 °C at h = 16 W/(m²·K). The supplier must verify actual natural convection across both faces with the final guard and supports. The [test guide](../../../output/pdf/Rev10-Bench-Test-Guide.pdf#page=24) applies a separate provisional 43 °C stop including uncertainty to surfaces students can hold. Resolve that limit before student use. No bench test or fan selection establishes a continuous current rating here.

## Why the BIAS connection matters

The [schematic](../../../kicad/19v-10rail-rev10.kicad_sch), [PCB](../../../kicad/19v-10rail-rev10.kicad_pcb), [BOM](../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) and [placement file](../../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) identify U4 and U6 as LM76003RNPR. Pin 9 connects to each IC's local ground. U4 uses -15V_REG and U6 uses -12V_REG. Pin 17 connects to local VCC and pin 10 floats.

At full load U4 sees about 33.75 V from the bus to -15V_REG. Board GND sits about 15.10 V above -15V_REG. Supplying the internal regulator from this lower voltage can reduce dissipation. The simple estimate is 7 mA × (33.75 V - 15.10 V) = 131 mW at U4. TI specifies 7 mA typical at 500 kHz and 1 A. The existing [BIAS study](../README.md) describes the uncertainty in applying that figure.

**Reject the direct connection for release.** Early in startup the rising bus couples through the local input capacitors. The negative reservoirs briefly rise above board GND. With a direct feed, V(BIAS) minus V(local AGND) reaches -0.381 V at U4 and -0.380 V at U6. The output/plugtyp.cir trace spends 20.21 ms and 15.79 ms respectively below the [TI absolute minimum of -0.3 V](https://www.ti.com/lit/ds/symlink/lm76003.pdf#page=5). The existing clamp model uses a 0.38 V knee. Its exact drop is an assumption. The fitted pin connection holds 0 V relative to its own return.

The diode cases test a separate feed for each IC. A modeled diode conducts from board GND through 4.7 Ω toward BIAS. A 1 µF bypass and 100 kΩ bleed return to that IC's negative reservoir. The model assumes a 0.35 V knee, 0.1 Ω on resistance and 100 MΩ off resistance. The minimum is within 0.14 mV of zero but slightly negative. TI's recommended minimum is 0 V. These cases do not demonstrate compliance. Supplier engineering must address leakage, input collapse, retained charge, repeated restart and the upper limit relative to VIN. The feed losses are grouped at the IC pad. No parts or layout for the feed are approved.

## Switching mode and frequency

[TI SNVSAK0A, pages 4, 8 and 18](https://www.ti.com/lit/ds/symlink/lm76003.pdf#page=18) describes SYNC/MODE and RT. Pulling pin 17 to the IC's local ground selects automatic operation. At light loads the converter skips switching cycles. At full load the estimated valley currents for L3 and L11 at 500 kHz are +0.352 A and +0.337 A, so the current stays continuous. The two modes then draw nearly the same power.

The 400 and 300 kHz comparisons assume forced pulse-width modulation (PWM) and a frequency-setting resistor from pin 10 to the corresponding local ground. TI Table 1 gives nominal values of 99.57 and 134.42 kΩ. These are design points, not part selections. With the fitted BIAS wiring, L3 ripple rises from 1.11 A peak to peak at 500 kHz to 1.85 A at 300 kHz. Peak current rises from 1.46 to 1.83 A. Its nominal valley reaches -0.020 A. The 300 kHz estimate cannot be applied to automatic mode near this boundary.

Before any layout change, check frequency tolerance, inductance under bias, reverse current, output ripple, loop stability, switching noise and fault response. [TI's inverting converter equations](https://www.ti.com/lit/an/slva469d/slva469d.pdf) and the [inductor record](../../../verification/inductor-review.md) describe the current calculation. The models keep the ten rails and their protection settings.

## What LTspice models

The [batch generator](sweep.py) copies the [reference decks](../README.md#model-conditions-and-limits) and applies [mode-specific loss equations](modes.inc). LTspice 26.2.1 uses the normal solver, Gear, 27 °C, a 1 µs maximum step, the precharged adapter and discharged board. The loads rise at 251 to 252 ms. Power means cover 274 to 275 ms. Rail extrema cover 250 to 275 ms and BIAS extrema cover startup through 275 ms. The plugmin, plugtyp and plugmax cases keep the original source and cable settings. Read the actual loaded J1 voltages in the table. The stress and dip rows are sensitivity checks. Never reproduce the extra-loss case on hardware.

The model interpolates 24 V and 48 V loss samples at estimated mean winding current using [TI Figures 31 and 32](https://www.ti.com/lit/ds/symlink/lm76003.pdf#page=32). These are 12 V buck curves. Their application to negative rails is approximate. The fitted model matches the parent study's BIAS case. Auto uses a simplified activity factor equal to four times stage current in amperes, limited to 0.02 through 1, to scale bias current. The output feed begins to take over at 3.25 V. The model charges the negative stage for that current and credits the reference curve's assumed bias consumption only once.

The 300 and 400 kHz estimates split out conduction at an assumed 115 mΩ including the winding. Other curve losses and bias current scale with frequency. Conduction includes triangular ripple, which increases as frequency falls. The shared heat allocator assigns mean current squared times 45 mΩ to the coil and the residual to the IC. This places some winding ripple and magnetic losses at the IC pad. TI does not supply the exact conversion curves for these cases. LTspice evaluates averaged power, not individual switching cycles or automatic pulse timing.

## Reproduce the study

Use the [parent study setup](../README.md#reproduce-the-comparisons) on Windows. Run from this directory with the installed LTspice path.

```powershell
python sweep.py "<path to LTspice.exe>"
python thermal_sweep.py
python verify_modes.py
```

The generator writes relative includes, circuit copies, plot definitions and simulator outputs to the parent study's runs directory under mode-specific names. The thermal solver checks residuals and heat balance on the 0.5 mm Rev 10 grid. The two CSV tables retain the compact results. For optional waveform and data sheet checks use `python verify_modes.py --tables --raw --ti "<path to SNVSAK0A PDF>"` with pdfplumber installed. The trace reader expects uncompressed Windows LTspice 26.2.1 data with double-precision time and single-precision signals.
