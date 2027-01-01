# Rev 10 protected outputs in LTspice

These behavioral design targets use ideal switches, remote clamps and a residual-charge check. The [routed prototype](../../../../engineering/protected/README.md) uses board-referenced clamps, finite switch resistance and timed charge checks. Use its [panel cases](../../../../engineering/protected/verification/socket_panel.csv) for open-return and temperature sensitivity. The [45 coupled targets](results.csv), [32 turnoff cases](cutoff.csv) and [20 switching cases](ripple.csv) below address different time scales. Keep fabrication and student use on hold. Never simulate a fault on hardware by disconnecting a powered lead, shorting a rail or driving a socket from another source.

## Startup and forward overload

The [direct connection](../protection/README.md) trips while charging at 25 and 50 mA. The protected path charges 10 µF per rail through 680 Ω with the jacks off. Each signed rail must exceed 94% of nominal and each charging resistor must have less than 2 mV across it. The model filters that combined condition, latches permission, closes the 5 mΩ bypasses and enables the jacks. For a 15 V step, 680 Ω × 10 µF × ln(15 V / 0.002 V) gives about 61 ms to reach that residual. Actual turn-on also depends on the bus and converter ramps.

| Rev 10 deck | Result |
|---|---|
| design25.cir | With nominal 25 mA resistive loads present on all ten rails and the early trip corner, the ramp starts at 296.284 ms. The minimum comparator margin is 3.66 mV during ramp and 3.89 mV during the 331 to 334 ms window. |
| design500.cir | The simultaneous 500 mA resistive step gives 2.651% maximum error across the ten rails. The 18.6 V line interval after load release gives 1.140% maximum error. |
| design_open.cir | Opening the J6 return with unequal 25 mA and 2.5 mA nominal loads requests shutdown after 58.3 µs. J6.1 reaches -3.400 V relative to the remote return. |
| design_motor.cir | A generating motor on J6.3 triggers reverse shutdown in 78.4 µs. Peak voltage is +3.438 V with a 0.5% high clamp threshold and instantaneous absorber response. |
| design_stall.cir | The 500 mA setting requests shutdown after 241 µs. The winding reaches 587 mA and J6.3 swings to -0.405 V as current circulates through the diode. |

The `design` decks use 10 mΩ reservoir resistance, 220 nF effective jack capacitance with 50 mΩ series resistance, and a voltage command that rises to 106% of nominal over 30 ms, bounded by the incoming voltage. A 10 mΩ behavioral pass path limits model current to ±2 A. That numerical limit is not a hardware rating. The ramp adds about 0.12 mA of charge current at 15 V. Excess downstream capacitance, a constant-current load or a motor already connected at startup can give different results.

The `slew` cases compare a 10 ms ramp with the same 220 nF jack capacitors. In the 25 mA early trip corner, the following sensitivity runs add a current sink across each signed output. It rises proportionally to voltage up to 1 V and then stays at the stated current. These are assumed loads, not measurements of a particular diode.

| Extra load per rail | 10 ms ramp, minimum margin | 30 ms ramp, minimum margin |
|---|---:|---:|
| No extra load | 2.560 mV | 3.656 mV |
| 250 µA | 1.298 mV | 2.394 mV |
| 500 µA | 0.036 mV | 1.132 mV |
| 750 µA | Trip at 305.680 ms | Trip at 324.754 ms |

The `leak` and `slow` deck suffixes give the additional current in microamperes. The 30 ms ramp leaves more margin for diode leakage and sensing loads. At 750 µA neither ramp suffices. An abrupt switch model failed to converge at 324.757 ms in `slow750`. Its reported result uses a finite gate transition between 2 and 3 V. Compare the trip outcome rather than the exact time.

The other coupled cases use a direct switch after precharge, 1 nF on each jack and 20 mΩ reservoir resistance unless marked `esr` (10 mΩ). In `nom25`, `nom50`, `nom100` and `nom500`, each nominal step stays inside ±5% without a trip. In `cap8` and `cap12` the outputs enable at 284.4 and 308.2 ms. In `open_charge` one open charge path keeps all outputs off through 344 ms. The late threshold cases `late30` and `late600` trip 8.69 and 21.97 µs after their overloads. A setting selects a shutdown threshold, so a short pulse can exceed the setting.

[The independent DC calculation](thresholds.csv) evaluates 8,192 sign combinations per setting. The 25 mA result spans 25.981 to 28.158 mA, compared with [23.574 to 30.671 mA](../protection/thresholds.csv) for the fitted circuit. Assumptions are ±0.2% for the 3.3 V reference, ±0.1% for the eight resistors, ±1% for each 50 mΩ shunt, ±10 µV input offset, ±0.015% gain and ±2.5 mV comparator offset. These are design allowances. They omit the zero buffer error, thermoelectric effects, input bias, common-mode transients and correlated drift. A 3.66 mV margin at 100 V/V and 50 mΩ is equivalent to only 0.732 mA. The supplier needs to measure noise and offset through the complete sensing path.

## Return and energy faults

The return pilot uses a separate 1 Ω sense path, 100 kΩ pull-up, 100 pF capacitance, a ±65 mV window and a 2 µs filter. The independent pilot open in `pilot_open` requests shutdown in 2.02 µs. An open return beyond the sense point remains invisible. The negative and positive loads can then divide the full rail-to-rail voltage unevenly. Each positive diode points from the remote return to the jack. Each negative diode points from the jack to the return. The assumed forward drop is 0.38 V plus 40 mΩ times current.

The reverse detector responds at about 50 mA in the reverse direction. The generator model is 4.2 V in series with 1 mH and 3 Ω. Its voltage starts falling at 335 ms and reaches zero at 337 ms except in `reverse_hold`. The `reverse` comparator case uses a 3.45 V absorber knee with 0.25 Ω slope and reaches 3.505 V. The `dump` cases use 103.4% of nominal and 90 mΩ with a 1 A ceiling. The nominal J6 extremes are +3.434 V and -3.434 V. A 1% high threshold in `dump_high` reaches +3.467 V, beyond the provisional +3.465 V limit. The ramped designs target 103%. In `reverse_hold` the absorber takes 8.44 mJ over 10 ms and continues dissipating power. A 1 A numerical ceiling gives no protection guarantee at higher energy.

[The turnoff model](clamp_response.py) isolates the first 2 µs at J6.3, with J6.2 at zero, a 3.34 V initial capacitor voltage and the same generating winding plus 10 mΩ contact resistance. The absorber command has a 10 or 50 ns first-order response. Deck names give capacitance, response time, initial current, threshold error flag (1 adds 0.5%) and maximum step. LTspice uses initialized trapezoidal integration at 27 °C. Halving the maximum step from 100 to 50 ps changes each peak by less than 1 mV.

| Initial reverse current, 50 ns response | 1 nF | 47 nF | 220 nF | 470 nF |
|---|---:|---:|---:|---:|
| 63 mA, nominal threshold | 3.543 V | 3.418 V | 3.408 V | 3.405 V |
| 250 mA, high threshold | 5.161 V | 3.490 V | 3.450 V | 3.441 V |

The 220 nF target leaves about 15 mV at the higher current. The capacitor must retain that value at operating bias. Stray inductance, clamp delay and actual switch behavior can consume the margin. No jack component can suppress a coil isolated by a broken wire. See the [lead interruption examples](../inductive/README.md).

## Voltage ripple and model limits

[The J6 switching check](ripple.py) uses the [routed switching model](../README.md) with one active rail at a time, initialized at nominal voltage. Demand steps from 25 to 500 mA in 1 µs at 3 ms and returns at 4 ms. The analysis extracts the 500 kHz fundamental over 40 cycles ending at 3, 4 and 5 ms after subtracting a cubic trend. The table uses the largest peak-to-peak fundamental at a 5 ns maximum step.

| Path | U2 positive | U13 negative | U2 maximum step error |
|---|---:|---:|---:|
| Direct, 20 mΩ capacitor | 2.226 µV | 1.484 µV | 3.464% |
| 20 mΩ capacitor plus 5 mΩ bypass | 2.312 µV | 1.703 µV | 3.602% |
| 10 mΩ capacitor plus 5 mΩ bypass and 220 nF at jack | 2.082 µV | 1.365 µV | 3.602% |

The added pass resistance costs some step accuracy. The small differences in fundamental amplitude are comparable to the sensitivity to time step in some cases. The model omits broadband noise, gate feedthrough, diode capacitance and actual control-loop dynamics. Require supplier comparisons with matched probe bandwidth, leads, loads and return path before accepting the noise or ripple performance.

## Reproduction and measurement windows

Use Python with NumPy and LTspice 26.2.1 from this directory. Keep the adjacent project models and their paths intact. The generators copy the [startup fixture](../protection/startup_faults.py) and the [switching fixture](../switching_check.py). They use project equations and idealized devices without private vendor models.

```powershell
$lt = "$env:LOCALAPPDATA\Programs\ADI\LTspice\LTspice.exe"
python protected_outputs.py $lt
python check_outputs.py
python clamp_response.py $lt
python ripple.py $lt
```

The coupled decks use TP4 as zero, a separate GND_IN reference, 50 nH per conductor, the [source and cable model](../protection/README.md), 27 °C, Gear integration, discharged output capacitors and no initial operating point. The maximum step is 1 µs or 0.5 µs in the fine return cases. The 19.338 V adapter falls to 18.6 V at 340 to 340.1 ms. Saved traces begin at 180 ms. Table times include this offset. Plot V(run), V(trip), V(jack_p3v3,ret3v3), V(jack_n3v3,ret3v3), I(R203) and I(R204). The load window is 331 to 334 ms, the event window 334 to 338 ms and the line window 340 to 344 ms. The event columns include the output decay after shutdown. Empty fields indicate no event or an inapplicable measurement. The monitor supply column uses the remote -15 V node as an estimate. Verify the local pin voltage independently.

Each row identifies its deck in `runs/<name>/<name>.cir`, `runs/cutoff` or `runs/switching/ripple`. The measurement scripts require complete simulation logs. The ramp model limits the voltage command while its internal timing capacitor charges. Limiting the current at an abrupt timing threshold can stall the numerical solver.
