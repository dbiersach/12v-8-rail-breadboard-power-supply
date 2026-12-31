# Rev 10 cooling decision for U4 and U6

**Hold the build and student use.** Rev 10 needs lower converter losses or more cooling to meet the 45 °C board target with ten 500 mA loads in 25 °C air. None of the passive heatsink arrangements below meets that target in either TI curve case. The [test guide](../../output/pdf/Rev10-Bench-Test-Guide.pdf#page=24) also applies a provisional 43 °C stop including uncertainty to surfaces students can hold. The PCB peak, accessible surface temperature and silicon junction temperature are different quantities.

## Open board in 25 °C air

The [electrical results](electrical.csv) come from Rev 10 LTspice copies. The [temperature table](temperatures.csv) gives steady PCB surface peaks, heat leaving each face and average pad temperatures. All temperatures below are estimates. The two curve cases explore uncertainty about the internal supply. They do not bound the actual temperatures.

| Load and deck | Reference peak | TI curve peak | Curve with BIAS adjustment | Rear peak with adjustment |
|---|---:|---:|---:|---:|
| No external load, idle.cir | 36.1 °C | 45.7 °C | 50.1 °C | 42.0 °C |
| 50 mA each on ±15 V and ±3.3 V, paired50.cir | 36.3 °C | 45.2 °C | 49.3 °C | 41.9 °C |
| 500 mA each on all ten rails, plugtyp.cir | 46.2 °C | 53.8 °C | 58.2 °C | 49.8 °C |

At full load the calculated hot spot moves from U5 to U4. In the BIAS case the warmest sensor pad averages 44.5 °C. At 30 °C ambient, fixed losses and heat transfer give a 63.2 °C front peak and 49.5 °C at the warmest sensor pad. The model omits shutdown and die temperatures. Do not rely on a 60 °C thermal switch to protect exposed surfaces.

Reducing heat transfer from 8/8 to 5/6 W/(m²·K) on the front/rear raises the BIAS peak to 64.9 °C at 25 °C ambient. The deliberately optimistic half-loss case gives 37.8 °C idle and 46.7 °C at full load. Idle temperature is especially uncertain. The small difference between idle and the four 50 mA loads reflects the shape of the efficiency curves near their first point.

## Effects of underside heatsinks

The [cooling comparisons](cooling.csv) apply hypothetical 14 × 14 mm rear contacts to the Rev 10 geometry. The contact replaces the rear air film under its base. Each assumed resistance includes the bond and the heat path to ambient. The [Rev 9 study](../../../rev9/simulation/thermal/four_heatsinks/README.md) explains the 60 K/W assumption. The 30 K/W case tests twice the conductance. No supplier has confirmed these values or mechanical fit on Rev 10.

| Full load at 25 °C | TI curve peak | Curve with BIAS adjustment |
|---|---:|---:|
| Open board | 53.8 °C | 58.2 °C |
| Four [Rev 9 locations](../../../rev9/mechanical/heatsink-positions.csv), 60 K/W each | 52.0 °C | 56.3 °C |
| Two under U4 and U6, 60 K/W each | 51.2 °C | 55.4 °C |
| All six, 60 K/W each | 49.8 °C | 53.9 °C |
| All six, 30 K/W each | 47.4 °C | 51.3 °C |

With reference losses and the four Rev 9 locations, the same solver gives 43.6 °C. Using that result to select heatsinks would miss the heat at U4 and U6. The supplier needs to evaluate lower-loss operation or a different thermal path, verify clearances and insulation, and provide measured results with the final mounting and guard. No heatsink, change to BIAS wiring or fan is specified by this study.

## Circuit and loss calculation

The [schematic](../../kicad/19v-10rail-rev10.kicad_sch), [board](../../kicad/19v-10rail-rev10.kicad_pcb), [assembly BOM](../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) and [placement file](../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) identify two LM76003RNPR converters. U4 supplies the -15 V path through L3. U6 supplies the -12 V path through L11. Both inductors return to board GND. The local grounds at exposed pad 31 and BIAS pin 9 are -15V_REG and -12V_REG respectively. Pin 17 connects to local VCC, and pin 10 floats. The parts operate in forced pulse-width modulation at a nominal 500 kHz.

The negative local return increases the voltage across each device. The inductor carries current for only part of each cycle into the output, so its mean current exceeds the load current. The [loss equations](loss.inc) use the following approximations.

1. From [TI SNVSAK0A, Figure 32](https://www.ti.com/lit/ds/symlink/lm76003.pdf#page=32), convert the 24 V and 48 V efficiency curves for a 12 V buck to watts. At 0.5 A, 93.77% and 87.90% give about 0.398 W and 0.826 W using 12 V × 0.5 A × (1 / efficiency - 1).
2. Estimate mean winding current as stage output current times (1 + reservoir magnitude / bus voltage). Interpolate watts first at this current and then at the bus voltage plus the reservoir magnitude. Hold the endpoints outside the table. Idle uses the 10 mA point. This substitution approximates a different topology, inductor, ripple and output voltage. It cannot separate switching loss from core loss.
3. The curve case uses the resulting stage watts directly. The BIAS case assumes the plotted circuit used output bias. Add 0.007 A × (device span - 12 V / 0.94) to estimate the incremental cost of powering the regulator from its input. TI specifies a typical 7 mA at 500 kHz and 1 A on [page 9](https://www.ti.com/lit/ds/symlink/lm76003.pdf#page=9). The plotted bias arrangement, constant current at light load and 94% conversion factor are assumptions. Adding this term could count some losses twice. The half case halves curve watts without the adjustment.
4. Charge each stage loss to the bus once. Assign mean winding current squared times 45 mΩ to each [Sunlord MWSA1004S-150MT](../../verification/inductor-review.md) and the remainder to the converter pad. The winding value is the specified DC maximum. Putting unseparated magnetic losses at the IC can overstate the local peak.

| Full-load plugtyp.cir | Device span | Mean winding current | Winding heat | Converter heat |
|---|---:|---:|---:|---:|
| U4, reference | 33.77 V | 0.908 A | 0.037 W | 0.207 W |
| U6, reference | 30.73 V | 0.825 A | 0.031 W | 0.196 W |
| U4, curve | 33.76 V | 0.908 A | 0.037 W | 0.649 W |
| U6, curve | 30.72 V | 0.826 A | 0.031 W | 0.570 W |
| U4, BIAS | 33.75 V | 0.908 A | 0.037 W | 0.796 W |
| U6, BIAS | 30.71 V | 0.826 A | 0.031 W | 0.696 W |

For U4 the BIAS case gives 18.653 V minus -15.098 V = 33.751 V. At 0.908 A, the interpolated loss is about 0.686 W. Add 0.147 W for bias and subtract 0.037 W for L3 to get 0.796 W at U4. The board balance is 48.7329 W at J1 minus 43.8642 W at the sockets = 4.8687 W. The front releases 2.4601 W and the rear 2.4085 W. The [allocator](../thermal/heat_sources.py) assigns the residual below 0.5 mW to U12.

The [separate review calculation](../../../rev10_review/simulation/thermal/converter_loss/README.md) gives 51.5 and 55.8 °C. All 24 rows reproduce within rounding in its [balance table](../../../rev10_review/simulation/thermal/converter_loss/balance.csv). The 52.0 and 56.3 °C values in the [design review](../../../rev10_review/verification/design-review.md) do not match its open-board full-load rows. The review script extrapolates from 0.5 A with an assumed 70 mΩ correction and holds the other heat sources fixed. Here the digitized curves extend through the operating winding currents and LTspice recomputes the input path. The [original maps](../thermal/README.md) use the reference losses.

## Model conditions and limits

LTspice 26.2.1 for Windows uses the normal solver, Gear integration at 27 °C, a 1 µs maximum step, a precharged adapter reservoir, discharged board and no initial operating point. Each [source deck](../ltspice/README.md) defines the cable, source resistance, capacitor scaling and U12 limit. The [thermal deck](../thermal/plugtyp.cir) supplies the probes. Signed outputs use TP4, J1 uses the adapter return and each socket pair has a 35 mΩ remote return. Loads rise at 251 to 252 ms. Means cover 274 to 275 ms. Bus minima and peak rail errors cover 250 to 275 ms. The sweep does not test starting into a preconnected load.

The models keep the same source settings across comparisons. Loaded J1 falls from 19.000 V to 18.992 V for plugtyp.cir. The BIAS plugmin and plugmax runs reach 18.231 and 19.752 V. The adverse U12 margin is 159 mA in stress.cir and 54 mA in loss.cir. The latter adds 1.5 W across ten stages and assumes 53 mΩ at U12. The 2.68 A control loses regulation and fails steady power balance, so its heat fields are blank. Never reproduce extra-loss or restricted cooling stress on hardware.

The [six-layer solver](../thermal/board_model.py) uses a 0.5 mm grid. Temperatures assume fixed losses, open air and no heat through supports. The averaged electrical model omits switching transients and layout parasitics. This study establishes neither startup reliability nor continuous ratings. Before student use, the supplier must document guarded idle, light-load and approved load tests on both assemblies, including uncertainty, airflow, both faces and the U4 and U6 areas. Follow the [test guide](../../output/pdf/Rev10-Bench-Test-Guide.pdf) isolation and stop rules. Resolve excessive idle temperature before load tests.

## Reproduce the comparisons

Use Windows, LTspice and the [thermal dependencies](../thermal/README.md#reproduce-the-maps). Run these commands in this directory, supplying the installed LTspice executable path.

```powershell
python run_cases.py "<path to LTspice.exe>"
python summarize.py
python compare_cooling.py
python verify_results.py
```

The first command creates deck copies, relative includes, plots and batch logs in runs. Keep the source folders together. The next two commands write the three CSV tables. The final command checks the control, nominal loss arithmetic, saved reference peaks and heat balances. To check the curve coordinates, install pdfplumber and pass a local copy of TI SNVSAK0A to verify_results.py as its only argument. Plot digitization precision does not establish device accuracy.
