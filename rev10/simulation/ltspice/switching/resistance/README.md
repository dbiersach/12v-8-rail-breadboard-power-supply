# Rev 10 output resistance and J6 regulation

The **routed** cases isolate divider, copper and filter effects. They place the fuse before the shunt and omit D55 and D56. For the installed fuse positions and clamp currents, use the [J6 flyback study](../../j6_flyback/README.md). U2 uses 5.1 kΩ and 23.2 kΩ. U13 uses 39 Ω and 178 Ω. Nominal feedback targets are +3.32941 V and -3.33846 V. C324 and C325 parallel the pre-fuse capacitors. The wider traces reduce series loss. The divider shifts the voltage set point. The extra capacitors reduce simulated ripple. Neither removes the shunt drop.

Trace resistance uses 0.2463 mΩ per square at 70 µm copper. Summing length divided by width for the main load sections gives 11.06 + 22.25 = 33.31 mΩ on J6.3 and 17.14 + 15.60 = 32.74 mΩ on J6.1. The reference widths give 54.26 and 47.84 mΩ respectively. This screen omits pads, vias, short bead connections, sense branches and parallel planes. The 40 mΩ board allowance and 60 mΩ reference are estimates. Verify each path hot.

The supplier lead goal is 10 mΩ each way including mating contacts. With the 40 mΩ board allowance, 25 mΩ bead, 78 mΩ fuse and 50 mΩ shunt, the single-load loop totals 213 mΩ. A 475 mA increase gives 101.2 mV. With ordinary 20 and 35 mΩ connections the change is 117.8 mV. At the reference widths with ordinary leads the estimate is 127.3 mV. The label fitted in the comparison files means the reference divider and single filter capacitor without the explicit copper allowance. Use routed for the feedback values.

| Base switching model | 25 mA | 500 mA | Maximum window span | Peak load-step excursion |
|---|---:|---:|---:|---:|
| U2, J6.3 | +3.3240 V | +3.2228 V | 0.113 mV | 143.9 mV |
| U13, J6.1 | -3.3330 V | -3.2318 V | 0.108 mV | 148.8 mV |

The corresponding reference_copper window spans are 0.135 and 0.121 mV. A 5 ns time step gives 0.086 and 0.089 mV for routed. Numerical sensitivity precludes a noise guarantee. The model lacks semiconductor noise, emissions, coupling and actual layout parasitics. The routed153 sensitivity gives a 136.8 mV change on both outputs. Its peak error reaches 4.16% before tolerance and hot resistance.

In [pair.csv](pair.csv), routed gives +3.2153 and -3.2239 V with both at 500 mA. Their currents cancel in the return. With one at 25 mA the common drop is 4.75 mV in magnitude. This averaged model includes finite control gain. Its voltage change differs from the independent switching models.

The [Rev 10 netlist](../../../../19v-10rail-rev10-kicad-netlist.net), [BOM](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv), [placements](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) and [channel table](../../../../verification/channels.csv) define the fitted circuit. U2 feeds J6.3 through FB13, F13 and R203. Current from J6.1 flows through R204, F14 and FB14 toward U13. Both outputs share J6.2. Each regulator senses voltage upstream of the filter and protection devices.

## Resistance assumptions

The [Littelfuse 451/453 data sheet, page 2](https://www.littelfuse.com/assetdocs/fuse-451-and-453-datasheet?assetguid=533CD5CC-956C-4243-867F-6AB5A62F6BA1#page=2) lists 78 mΩ nominal cold resistance for the 1 A part. [DigiKey's 0451001.MRL listing](https://www.digikey.com/en/products/detail/littelfuse-inc./0451001.MRL/813055) gives 153 mΩ. The supplier needs to verify the exact fuse lot and its cold and loaded resistance. The two values describe competing estimates for the same part. Neither is a verified hot maximum.

The fitted reference case uses 25 mΩ for the bead, 78 mΩ for the fuse, 50 mΩ for the shunt, 20 mΩ for the outgoing path and 35 mΩ for the return. Across a 0.475 A change, 208 mΩ gives 98.8 mV. The 153 mΩ fuse assumption gives 134.4 mV. The 35.6 mV difference comes entirely from the assumed fuse resistance. [Sunlord's UPZ table](https://atta.szlcsc.com/upload/public/pdf/source/20170311/1489227651555.pdf#page=2) lists 40 mΩ maximum for UPZ2012U221-3R0TF. At that value either estimate increases by 7.1 mV. The calculations exclude additional breadboard resistance.

## J6 options

Each row uses the 10 ns base case. The drop is the magnitude of the difference between the first 25 mA and 500 mA means. The last two columns show the largest absolute departure from the starting voltage during any of the three transitions.

| Case | Path (mΩ) | Drop on either rail (mV) | +3.3 V excursion (mV) | -3.3 V excursion (mV) |
|---|---:|---:|---:|---:|
| reference_copper | 268 | 127.3 | 170.8 | 176.1 |
| routed_standard | 248 | 117.8 | 160.5 | 165.4 |
| routed | 213 | 101.2 | 143.9 | 148.8 |
| routed153 | 288 | 136.8 | 179.2 | 183.8 |
| reference153 | 283 | 134.4 | 177.7 | 182.1 |
| fitted | 208 | 98.8 | 142.3 | 147.6 |
| leads | 173 | 82.2 | 125.7 | 131.0 |
| fuse467 | 200 | 95.0 | 138.9 | 144.0 |
| sense | 183 | 86.9 | 130.5 | 135.7 |
| filter | 208 | 98.8 | 142.2 | 146.8 |
| leads_filter | 173 | 82.2 | 125.5 | 130.2 |
| leads_trim | 173 | 82.2 | 125.6 | 130.6 |
| leads_filter_trim | 173 | 82.2 | 124.9 | 129.8 |
| filter_trim | 208 | 98.8 | 141.5 | 146.4 |
| filter_trim153 | 283 | 134.4 | 176.9 | 181.4 |
| leads_filter_trim153 | 248 | 117.8 | 160.2 | 164.8 |

The copper, connections, fuse and shunt determine the modeled DC resistance for a fixed bead. The filter case puts one additional 22 µF, 25 V CL31A226KAHNNNE in parallel with C145 and another in parallel with C157, both before the fuse. Trim changes R118 from 23.7 to 23.2 kΩ and R123 from 180 to 178 Ω. R117 stays at 5.1 kΩ and R122 stays at 39 Ω. This preserves U13's low-resistance divider while changing its current slightly. The untrimmed design favors heavy loads. Trim shifts the regulation range toward 3.3 V at light loads and reduces the overshoot on release.

| J6 case | +25 mA load (V) | +500 mA load (V) | Negative rail at 25 mA (V) | Negative rail at 500 mA (V) | Largest transient error from nominal |
|---|---:|---:|---:|---:|---:|
| fitted | 3.3829 | 3.2841 | -3.3639 | -3.2651 | 3.83% |
| leads | 3.3838 | 3.3016 | -3.3648 | -3.2826 | 3.86% |
| leads_filter_trim | 3.3250 | 3.2428 | -3.3340 | -3.2518 | 2.47% |

The leads case reaches 4.98% error on U2 at half the assumed controller gain. The combined case reaches 3.68% on U13 in that sweep and 4.11% on U2 with the 153 mΩ fuse assumption. Component tolerances, real compensation and hotter fuses can move these values outside the provisional 5% screen. The supplier needs to qualify the load range before production.

## Noise and shared return

At J6 the largest cycle-averaged switching ripple across four plateaus falls from 32.1 to 17.0 µV peak-to-peak on U2 and from 21.9 to 12.4 µV on U13 with leads_filter_trim. At 5 ns those values change from 32.4 to 17.2 µV and from 22.0 to 12.0 µV. The estimates depend on the assumed 350 nH bead inductance. With resistance alone the combined case reaches 472 and 341 µV.

The total window span includes cycle-to-cycle variation and numerical error. For example, the -3.3 V span at 5 ns increases from 0.067 to 0.089 mV with leads_filter_trim. The simulation cannot establish a reduction in broadband noise. The supplier needs to check noise spectra, load edges, actual bead impedance, capacitor bias and any filter resonances on the assembled board.

The [shared-return study](pair.csv) uses the averaged supply with all rails enabled and ±9 V each at 50 mA. J6 moves through 25/25, 500/25, 500/500, 25/500 and 25/25 mA (positive/negative). The 475 mA imbalance shifts J6.2 by ±16.625 mV with 35 mΩ or ±4.750 mV with 10 mΩ. At equal loads the return currents cancel. An individual rail's shunt and protection device always carry its own load. The averaged stages include about 25 mΩ of modeled control droop beyond the path resistance. Their DC voltages differ from the switching fixtures.

The paired startup model gives peak F13/F14 currents of 21/183 mA for fitted and 20/159 mA for leads_filter_trim before load application. U12 reaches its modeled 3.36 A limit in both. Each extra fully charged 22 µF capacitor stores about 0.12 mJ at 3.3 V before capacitance derating. The supplier must verify startup, shutdown, residual charge, reverse feed and fault energy. The startup model omits fast switching spikes.

## Protection tradeoffs

- **fuse467** uses 70 mΩ from the [Littelfuse 467 data sheet](https://www.littelfuse.com/assetdocs/fuse-467-datasheet?assetguid=4a59f034-1cca-460e-a5ba-e1e66247c76d). Compared with the 78 mΩ case, 0467001.NRHF saves 3.8 mV. At 32 V DC the interrupting rating falls from 300 to 50 A and nominal melting I²t changes from 0.6029 to 0.0212 A²s. It uses a 0603 footprint in place of 2410. The 1 A label alone cannot establish equivalent fault clearing or surge tolerance. Retain F13 and F14.
- **sense** pairs 25 mΩ with 200 V/V for U23 and U24. The [TI INA21x data sheet](https://www.ti.com/lit/ds/symlink/ina210.pdf#page=6) gives 14 kHz typical for INA210 versus 30 kHz for INA214. Both combinations give 5 V/A. The [trip ramp results](trip.csv) put the nominal 500 mA range crossing at 540.6 mA in both cases. During the 400 to 650 mA ramp in 50 µs, the simulated positive/negative trips move from 567.1/568.6 to 596.0/597.6 mA. Keep the 50 mΩ shunts and INA214CIDCKR monitors.

The 16 trip cases check SW2 settings of 25, 50, 100 and 500 mA, the selected fault indicator, shutdown, reset and a second trip. They use prescribed current and a first-order monitor model. They do not simulate fuse melting, a short circuit, fault current available through a lower resistance, component offsets or individual protection delays. Lower resistance can increase peak fault current even with the same monitor.

## Reproducing the comparison

Use the [switching study](../README.md) for prerequisites, TI library terms, model limitations, initial conditions, operating temperatures and solver settings. From this folder, run the following commands with LTspice 26.2.1 for Windows, Python 3.12 and NumPy. The switching sweep requires about 19 GB of local waveform storage.

```powershell
$lt = "$HOME\AppData\Local\Programs\ADI\LTspice\LTspice.exe"
python compare_paths.py $lt
python compare_paths.py tables
python compare_trip.py $lt
python compare_pair.py $lt
```

[compare_paths.py](compare_paths.py) creates 168 decks and plots from the parent generator. It uses TI's LM76003 model only for U4 and U6. U2, U13 and the six other LMR51420XF channels use the project switching approximation. Each individual output supplies 25, 250, 500 and 25 mA with 10 µs transitions. Use the 500 mA range for the regulation model. The [comparison](comparison.csv), [672 plateaus](plateaus.csv) and [504 transitions](transients.csv) include the fitted and leads cases on every rail. The other options apply to J6. Fine uses a 5 ns maximum step, full uses marked capacitance, dcr removes bead inductance and the two gain cases halve or double the proxy gains.

[compare_trip.py](compare_trip.py) copies [trip.cir](../../trip.cir) and [compare_pair.py](compare_pair.py) copies [full.cir](../../full.cir) and [supply.inc](../../supply.inc). Both use Gear integration at 27 °C. The trip model uses 20 ns maximum steps. The paired supply uses 1 µs maximum steps, 19 V input, a 100 mΩ and 1.5 µH cable, and marked capacitor values. Paired voltages are averages over the final millisecond of each hold. The paired CSV uses amperes for startup current, signed volts for p and n at the load and volts relative to board ground for r.

## Procurement and qualification

Rev 10 uses [C12891](https://jlcpcb.com/partdetail/C12891), [C861244](https://jlcpcb.com/partdetail/C861244) and [C861166](https://jlcpcb.com/partdetail/C861166) with the original protection components. Require the supplier to check capacitor derating, loop stability, protection, cold and hot resistance of both conductors including contacts and the actual noise floor. Follow the [bench guide](../../../../output/pdf/Rev10-Bench-Test-Guide.pdf) before powered qualification.
