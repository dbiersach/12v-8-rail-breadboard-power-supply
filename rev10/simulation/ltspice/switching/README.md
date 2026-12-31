# Rev 10 switching ripple and load steps

The tables on this page are reference fixtures with a single pre-fuse J6 capacitor and reference divider values. For the Rev 10 assembly use routed for U2 and U13 and fitted for the other eight channels in [comparison.csv](resistance/comparison.csv). The [output resistance comparison](resistance/README.md) covers both fuse resistance estimates, all ten load paths and the J6 protection tradeoffs. The results below use 153 mΩ per discrete fuse. The manufacturer lists 78 mΩ nominal cold resistance for the 1 A part.

The two [LM76003RNPR](https://www.ti.com/product/LM76003) rails use TI's switching model. The other eight rails use a [peak current controller approximation](peak_pwm.inc) with explicit synchronous switches. TI distributes the exact [LMR51420XF model](https://www.ti.com/lit/zip/SLUM825) as an encrypted PSpice library. LTspice cannot read that library.

These are single-channel simulations. Use them to estimate the effect of the output path and identify sensitive rails. They cannot establish broadband noise, acoustic silence, coupling between rails or a continuous current rating. The [mixed-load study](../mixed_load/README.md) covers simultaneous loads with averaged converters.

## Socket voltage and load release

Each [Rev 10 socket](../../../verification/channels.csv) supplies 25, 250, 500 and then 25 mA. Each transition takes 10 µs. Voltages include the 35 mΩ return. The two ripple columns show the largest peak-to-peak variation among four 100 µs windows, with maximum solver steps of 10 and 5 ns. This variation includes drift and numerical error. The other columns use the 10 ns base case.

Release measures the largest change from the 500 mA mean when the load falls to 25 mA. Excess measures how far the waveform travels beyond the two steady voltages. For example, on -15 V the steady change accounts for about 135 mV of the 208 mV excursion. The remaining 73 mV is overshoot.

| Rail | Model | 25 mA (V) | 250 mA (V) | 500 mA (V) | Ripple at 10 ns (mV) | Ripple at 5 ns (mV) | Release (mV) | Excess (mV) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| +15 V | U3 proxy | 15.0642 | 15.0090 | 14.9478 | 0.067 | 0.039 | 275.8 | 159.4 |
| +12 V | U5 proxy | 11.9890 | 11.9253 | 11.8545 | 0.065 | 0.035 | 264.9 | 130.5 |
| +9 V | U17 proxy | 9.0048 | 8.9411 | 8.8703 | 0.056 | 0.111 | 236.0 | 101.6 |
| +5 V | U1 proxy | 4.9880 | 4.9524 | 4.9129 | 0.222 | 0.143 | 137.1 | 62.0 |
| +3.3 V | U2 proxy | 3.3809 | 3.3173 | 3.2465 | 0.104 | 0.138 | 177.7 | 43.3 |
| -3.3 V | U13 proxy | -3.3619 | -3.2983 | -3.2275 | 0.096 | 0.054 | 182.1 | 47.7 |
| -5 V | U7 proxy | -4.9846 | -4.9210 | -4.8502 | 0.066 | 0.075 | 206.8 | 72.3 |
| -9 V | U18 proxy | -9.0048 | -8.9411 | -8.8703 | 0.145 | 0.035 | 275.3 | 140.8 |
| -12 V | U6 TI | -11.9924 | -11.9286 | -11.8579 | 0.488 | 0.391 | 194.8 | 60.3 |
| -15 V | U4 TI | -15.0121 | -14.9484 | -14.8776 | 0.487 | 0.474 | 207.9 | 73.4 |

The fused paths have 25 + 153 + 50 + 20 + 35 = 283 mΩ of modeled resistance. A 475 mA change therefore shifts the socket voltage by about 134.4 mV even with ideal regulation at the reservoir. That shift alone is 4.1% of 3.3 V. The [schematic netlist](../../../19v-10rail-rev10-kicad-netlist.net) places the feedback dividers ahead of the output path.

The +3.3 V peak error reaches 4.88% with half the assumed controller gain. Component tolerances and wiring can consume the small remaining margin to the provisional 5% screen. On +15 V the release excursion ranges from 204 to 401 mV across the gain sweep. These endpoints show model sensitivity. They do not bound the behavior of the fitted IC.

## What the waveform columns measure

- [Plateaus](plateaus.csv) gives time-weighted means, peak-to-peak spans and AC root mean square (RMS) voltage after subtracting each window mean. Drift compares that mean with the preceding 100 µs. Periodic ripple averages 256 equally spaced phases across the last 40 complete cycles, then takes the peak-to-peak span. This suppresses variation between cycles. No column represents random noise density or a bandwidth-limited noise measurement.
- [Transients](transients.csv) gives the signed voltage change, extrema, departure from nominal and time from the start of the ramp until the voltage stays within 5 mV of its final mean. The 5 mV band defines the calculation only.
- At 500 mA, halving the solver step changes the -15 V socket span from 0.306 to 0.474 mV and the -12 V span from 0.488 to 0.322 mV. The U4 and U6 release excursions change by less than 0.2 mV. Treat the small ripple values and individual switching spikes as estimates. With bead resistance alone, the +5 V socket span reaches 1.73 mV.

## Circuit assumptions

The [deck generator](switching_cases.py) uses the [fitted BOM](../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv), [placements](../../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv), [inductor data](../../../verification/inductor-review.md) and output-path assumptions from [supply.inc](../supply.inc). It models an enabled channel on a 19 V source behind 50 mΩ. The capacitors start charged, and LTspice skips the DC operating point. Startup, a shared input network, protection trips, monitor loads, layout inductance, winding saturation and thermal effects are outside this fixture.

Simulator zero is the IC ground. On a positive rail, node g is the reservoir. On a negative rail, node g is board ground and zero is the negative reservoir. The winding runs from sw to g in both cases. V(out,ret) always reads the signed socket voltage. The base case uses the fitted divider values, coil inductance and maximum winding resistance. Each LED has a simplified 2.1 V forward drop and 50 Ω slope resistance. The +5 V and +15 V electronic fuses contribute 28 and 90 mΩ respectively. The +15 V path also includes FB2.

The base case assumes 50% of marked ceramic capacitance for the input and output banks, 3 mΩ reservoir series resistance, 5 mΩ per filter capacitor and 350 nH with 25 mΩ per bead. The inductance is a sensitivity assumption. A 220 Ω rating at 100 MHz does not establish impedance at 500 kHz. The full case uses marked capacitance, dcr omits bead inductance and fine halves the maximum time step. The cases do not sweep all tolerances. They omit capacitor and package inductance, frequency-dependent ferrite losses, switch-node coupling, probe pickup and cable resonances.

### TI model for U4 and U6

[TI SNVMBF3A](https://www.ti.com/lit/zip/SNVMBF3A), LM76003_TRANS 1.10, uses MODE=1 with RT and SS/TRK open, SYNC_MODE tied to VCC and BIAS tied to local ground. The library uses 1.000 V for feedback and 51/30 mΩ for its switches. The [data sheet](https://www.ti.com/lit/ds/symlink/lm76003.pdf) lists 1.006 V typical PWM feedback. This accounts for about 90 mV on U4 and 72 mV on U6 relative to the divider calculations. Use the [loss study](../../lm76003/README.md) for thermal estimates.

At 500 mA the ideal inverting relation gives 0.5 A × (19 V + 15 V) / 19 V = 0.895 A for U4. The base simulation gives 0.906 A mean and 1.138 A peak-to-peak at 496 kHz. The ideal ripple is about 1.12 A peak-to-peak with 15 µH. The simulated 19 V source delivers 7.67 W and the socket delivers 7.44 W. The difference includes the entire fixture and omits internal losses that TI does not model.

### Approximation for U1, U2, U3, U5, U7, U13, U17 and U18

The [LMR51420 data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf) specifies peak current control. The proxy uses the XF version's 500 kHz forced pulse-width modulation, a 0.6 V reference and 120/70 mΩ switches. A clock sets a latch. The winding current plus an assumed 0.65 A/µs ramp resets it at the commanded peak. A proportional gain of 60 A/V and integral gain of 300,000 A/(V·s) set that command. The low_gain and high_gain cases scale both by 0.5 and 2. The controller gains, timing, clamps and body diodes are engineering assumptions. The proxy omits the internal bias and bootstrap circuits, current limits and fault logic.

## Reproducing the cases

Use LTspice 26.2.1 for Windows and Python 3.12 with NumPy. For TI runs, save TI's original SNVMBF3A.zip in the private subfolder. TI retains rights to its library. Keep the archive and converted model local. The generator checks the library digest, joins a split decimal and balances braces in two soft-start expressions. The proxy uses only project code.

From this folder in PowerShell, run the following commands. The proxy group can run without TI files. The combined table requires all 56 cases.

```powershell
$lt = "$HOME\AppData\Local\Programs\ADI\LTspice\LTspice.exe"
python switching_cases.py $lt all
python measure_switching.py
```

The runs folder contains u<reference number>_<case>.cir and matching plot settings, logs and uncompressed double-precision waveforms. LTspice uses the trapezoidal method at 27 °C with a 10 ns maximum step (5 ns for fine). TI cases use reltol 0.003 and trtol 7. The proxy uses 0.001 and 1. Each TI hold lasts 600 µs following an initial 1 ms hold (1.6 ms for U4 full). Proxy holds last 3 ms. [The measurement script](measure_switching.py) checks the end time, switch cycles, winding current and the 500 mA measurements against LTspice. TI's two small diode emission coefficients trigger numerical cautions. Gear integration can stall on this macro.

## Supplier qualification

The supplier's test engineer needs agreed noise bandwidths and limits, the [mixed-load measurement requirements](../mixed_load/README.md) and the project's powered-test prerequisites. Require signed socket readings, load current, ripple spectra, instrument noise floor, load-step captures and recovery times for individual rails and representative combinations. Include sensitive analog rails while other channels switch loads. Record acoustic noise separately. The switching calculations alone cannot qualify any of those measurements.
