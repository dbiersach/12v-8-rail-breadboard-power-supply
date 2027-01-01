# Rev 10 startup and fault response with 50 nH leads and 10 µF loads

**Keep fabrication and student use on hold.** With a discharged 10 µF capacitor from each rail to its remote return, the averaged model trips at the 25 and 50 mA settings before the resistive loads turn on. A broken return can expose a load to excess voltage without a trip. These are simulation findings. The supplier must qualify the entire assembly under the [bench guide](../../../../output/pdf/Rev10-Bench-Test-Guide.pdf). Never reproduce the simulated faults by disconnecting a powered lead, shorting a capacitor or backfeeding an output.

The [61 LTspice cases](cases.csv) include [signed measurements for all ten rails](rails.csv). Each case name identifies its generated deck. For example, `start25` means `runs/start25/start25.cir`. The [DC threshold calculations](thresholds.csv) are independent of LTspice.

![Simulated J6.1 startup trip, controlled capacitor charging and loss of the J6 return](startup_faults.png)

## Why the supply trips at startup

Each remote capacitor draws its charging current through a shunt. In `start100`, J6.1 initially reaches **+0.356 V** relative to the remote J6.2 return. As U13 starts, the voltage falls about 0.067 V in 10 µs. A 10 µF capacitor then draws about 67 mA in the negative rail's forward direction. The peak through R204 is -67.52 mA. The local input capacitor between the rising bus and the negative converter reference contributes to this initial positive voltage. The actual clamp characteristics and converter startup waveform are unknown.

| Rev 10 deck | SW2 | Result with direct capacitance |
|---|---:|---|
| start25.cir | 25 mA | J6.1 requests shutdown at 209.251 ms |
| start50.cir | 50 mA | J6.1 requests shutdown at 209.258 ms |
| gated100.cir | 100 mA | Starts and accepts ten nominal 100 mA loads |
| limit100.cir | 100 mA | Trips at J6.1 with 12 µF loads, half the scaled board capacitance and early trip tolerances |
| start500.cir | 500 mA | Starts and accepts ten nominal 500 mA loads. Peak step error is 2.51% |
| weak.cir | 500 mA | Peak step error is 3.56% with an 18.6 V source, 2.963 A input limit, half scaled board capacitance and eight 153 mΩ fuse models |

With capacitors on just one pair at a time, `only_j2` through `only_j6` all trip at 25 mA. The first channels are J2.1, J3.3, J4.1, J5.1 and J6.1, respectively. J3.3 alone in the pair draws +32.08 mA through R201 during charging. In `middle`, 4.7 µF per rail trips at J6.1. In `small`, 2.2 µF starts, but `small_early` trips when the nominal 25 mA loads turn on. Smaller capacitance changes the switching filter and requires a separate ripple check.

## Can controlled charging preserve 10 µF?

In `charge25`, each capacitor has its own 680 Ω charging resistor. A hypothetical 5 mΩ switch bypasses **only that resistor** at 318 ms. The shunt, fuse and overload path remain active. The nominal time constant is 6.8 ms. The startup peak through R207 is -14.70 mA. With the loads enabled at 331 ms, the smallest comparator margin is +9.20 mV. The largest load step error is 1.15%.

The nominal circuit also starts with the `charge_low` and `charge_high` assumptions. These span 8 to 12 µF, 40 to 60 nH per conductor, 40 to 10 mΩ capacitor series resistance and 90 to 110 nF at C69. The high case also halves scaled board capacitance and sets eight fuses to 153 mΩ. In `precharge_loaded`, resistive loads present from turn-on cause a trip. No loaded startup rating applies.

The precharge circuit is an experiment. Rev 10 has no such bypass. A supplier-built implementation would need polarity-compatible switches, a verified charge-complete condition, safe discharge and restart behavior, and tests for an open or stuck switch. The model omits control power, noise, parasitic inductance, repeated starts and switching ripple. The timed bypass cannot establish a safe delay for hardware.

## Component tolerances at SW2

The [DC calculation](measure_faults.py) evaluates 8,192 endpoint combinations per setting. It solves the selected divider with R235 and a 0.1 Ω contact. For each row the other three contacts are open. The transient decks use 1 GΩ for an open contact and include the U35 pass path. With nominal parts, the modeled AUX5 voltage is about 4.996 V, so the transient crossing differs slightly from the 5 V calculation.

| SW2 | Low crossing | Nominal | High crossing |
|---|---:|---:|---:|
| 25 mA | 23.57 mA | 27.05 mA | 30.67 mA |
| 50 mA | 48.84 mA | 54.08 mA | 59.56 mA |
| 100 mA | 98.42 mA | 107.01 mA | 116.02 mA |
| 500 mA | 509.47 mA | 540.57 mA | 572.87 mA |

The 13 variables are R230 through R235, R252, R253, one 50 mΩ shunt (all ±1% per the [fitted BOM](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv)), AUX5 (±3%), monitor gain (±0.5%), input offset (±60 µV) and comparator offset (±2.5 mV). See TI's [TPS7B6950-Q1, page 5](https://www.ti.com/lit/ds/symlink/tps7b69-q1.pdf#page=5), [INA214C, page 6](https://www.ti.com/lit/ds/symlink/ina210.pdf#page=6) and [TLV1704A, page 7](https://www.ti.com/lit/ds/symlink/tlv1704.pdf#page=7). The comparator offset specification uses 36 V at 25 °C. The gain error specification covers ±5 mV of sense voltage. Using these values at the board bias and at 500 mA is a sensitivity assumption. The calculation excludes temperature drift, common-mode error, clamp leakage, buffer error, ripple and wiring pickup. The extrema are neither production limits nor failure probabilities.

At 25 mA the largest individual contribution is the monitor offset. With every other parameter nominal, ±60 µV / 0.050 Ω moves the crossing by ±1.20 mA. The ±3% AUX5 variation contributes ±0.81 mA, and the comparator offset contributes ±0.50 mA. Tightening only the 1% shunt would address about ±0.27 mA. Evaluate a lower offset monitor and a more accurate threshold reference before changing the nominal trip current.

In the transient decks, `early` and `late` use ±2% bias stress. The limit cases use ±3%. The early direction lowers AUX5, raises the zero divider fraction, reduces resistances below the selected tap and R235, raises those above the tap, and increases indicated current and comparator sensitivity. The late direction reverses these changes.

- In `early_limit`, precharge succeeds but the 25 mA demand trips after 18.55 µs. In `limit20`, a 20 mA demand leaves +17.27 mV margin. This single case cannot establish a rating.
- In `late_limit`, J6.1 reaches -30.29 mA without a trip. In `limit40`, the nominal 40 mA demand trips after 5.37 µs. Improving low-range accuracy requires a tighter error budget. Raising all thresholds would worsen missed overloads.

## Faults at the load

| Deck | Simulated event and response |
|---|---|
| open25.cir | The J6 center return opens with 132 Ω on J6.3 and 1,320 Ω on J6.1. After 4 ms the remote loads see +1.12 V and -5.54 V. No trip occurs. |
| charge_pos.cir and charge_neg.cir | At SW2 = 25 mA, a 660 Ω branch adds nominally 5 mA to one J6 load. The positive and negative trip requests follow in 5.18 and 5.42 µs. |
| pulse3.cir, pulse10.cir and pulse10_late.cir | A 3 µs negative overload pulse clears without a trip. A 10 µs pulse trips at nominal settings and passes undetected at the late corner. Width runs from the start of the rise to the start of the fall. |
| over_pos.cir and over_neg.cir | At SW2 = 500 mA, a nominal 600 mA demand on one J6 rail trips after 19.27 and 19.44 µs, respectively. |
| discharge.cir | A simulated 5 Ω branch at J2.3 draws up to 2.98 A. The remote capacitor supplies up to 2.35 A locally. The trip request follows in 7.17 µs. The two peak currents occur at different times. |

When the return opens, the two loads form a series divider across the outer contacts. At equilibrium, 6.6 V × 1,320 Ω / 1,452 Ω gives about 6 V across the higher resistance. The capacitors delay the shift. The series current can stay well below the trip threshold. The supplier needs to evaluate loss of a return independently of forward overcurrent protection. The model assumes no other ground path.

At +15 V a 10 µF capacitor stores 1.125 mJ. The local discharge path bypasses R200. The program checks that shunt current equals the sum of the capacitor, load and fault branch currents within 2 mA. Input shutdown cannot interrupt energy already stored at the load.

## Solver and model checks

The [deck generator](startup_faults.py) copies the [Rev 10 averaged supply](../../supply.inc), [rail fixture](../rail_steps.py), [U4 and U6 losses](../../../lm76003/loss.inc) and [trip ladder](../../trip.cir). The project supplies the behavioral models. No private vendor macromodels are required. TP4 is node 0. GND_IN is `gin`. Each pair shares a return inductor. Each outgoing conductor and return has 50 nH without mutual coupling. The [parent fixture](../README.md) defines output and return resistance. Each 10 µF load capacitor starts discharged with 20 mΩ series resistance.

The source reservoir starts at 19.338 V with 35 mΩ source resistance, a 100 mΩ, 1.5 µH cable and a 4.74 A recharge limit. The bus starts discharged. The model releases reset at 181 ms. LTspice 26.2.1 uses Gear at 27 °C without a DC operating point. It saves data from 180 ms. Times in the tables include this offset. The default maximum step is 1 µs. Breakpoints are 25 ns apart for 50 µs from each load or fault edge.

The ten resistive demands rise together in 1 µs at 251 ms and fall at 258 ms. Faults begin at 254 ms. The source falls to 18.6 V at 260 to 260.1 ms. The run ends at 264 ms. Precharge shifts this schedule by 80 ms. The loaded control starts with the resistors connected. The step window covers the first 3 ms of demand. The event window covers the next 4 ms. Startup and step margins end at the first trip if it occurs within the window. Negative margin means a comparator crossing. Empty fields indicate an unavailable or inapplicable measurement. The fault peak column covers the added branch alone.

The monitor model uses the actual shunt polarity, a 5.305 µs pole and the negative channels' 22 kΩ path, estimated 12 pF and clamp. The comparator approximation uses a 0.664 µs pole, giving about 0.46 µs to half-scale. The shared trip memory pulls U12 ENABLE low and inhibits all converter commands. The nominal 8 µs inhibit time constant adds about 5.6 µs to the trip request. The 4 and 16 µs cases test delay sensitivity. The model checks that shutdown holds. Individual LEDs, reset retries, amplifier overload recovery, U12 latch timing, thermal trips and detailed switch currents are outside its scope.

The negative stages can draw modeled input current before their output stages turn on. In `start25` this produces an apparent 3.36 A U12 peak with a negative bus voltage. In `gated25` the command stays off until the stage enables and the peak falls to 0.234 A. Both cases trip on J6.1. Use the gated cases to assess sensitivity. Neither peak predicts the adapter surge. The 100 and 500 µs current ceiling ramps and the 0.15 V negative clamp sensitivity also retain the 25 mA startup trip.

The 0.25 µs checks move the 25 and 50 mA trip times by less than 0.04 µs. Halving the step to 0.5 µs in `open25_fine` changes the negative event extreme by less than 0.04 mV. This checks time resolution only. The supplier must measure the converter waveforms and the complete protection circuit.

## Reproduce the study

From this directory on Windows, use Python with NumPy, Matplotlib and Pillow. Keep the relative project paths intact. The scripts generate independent decks, local includes, plots and simulator output under the ignored `runs` directory. Pass case names after the executable path to run a subset. The measurement script requires all cases.

```powershell
$lt = "$env:LOCALAPPDATA\Programs\ADI\LTspice\LTspice.exe"
python startup_faults.py $lt
python measure_faults.py
python plot_faults.py
```
