# Rev 10 startup with SW2 at 50 mA

The 50 mA setting removes the +12 V threshold crossing with 10 µF and no steady load. All five negative rails still cross. A single forward overload can shut down all ten rails. The model keeps the converters running to identify every channel that could request shutdown.

## Effect of the external circuit

The table counts rails whose comparator input exceeds the selected threshold in the [averaged results](averaged.csv). Every output sees the same discharged capacitor and load to its own socket center. The regulated load approaches the stated current as the magnitude rises. These counts give neither a probability nor a hardware rating.

| External capacitance per rail | Steady demand per rail | 25 mA setting | 50 mA setting |
|---|---:|---:|---:|
| 1 µF | 40 mA | 10 | 0 |
| 4.7 µF | 0 mA | 5 | 0 |
| 4.7 µF | 20 mA | 7 | 0 |
| 4.7 µF | 40 mA | 10 | 1 |
| 10 µF | 0 mA | 6 | 5 |
| 10 µF | 5 mA | 7 | 5 |
| 10 µF | 20 mA | 9 | 5 |
| 22 µF | 0 mA | 7 | 7 |

The 40 mA demand alone exceeds the 25 mA range. At 4.7 µF and 40 mA the +12 V comparator input exceeds the 50 mA threshold by only 0.086 mV, well within component uncertainty. The 4.7 µF case also has limited margin against variation. With 5.64 µF, half the modeled internal capacitance and a 3.2 ms LMR51420 ramp, all five negative channels cross at zero steady load. With 20 mA on each rail under those same assumptions none crosses. The modeled load changes the voltage that develops on the negative outputs before enable. See the [startup ramp study](../slew/README.md).

## Why the negative rails can trip

A 10 µF capacitor charging to +12 V in 4 ms draws 30 mA on average. The +12 V monitor peaks at an equivalent 31.5 mA in sw2_all_10u_0m.cir. On the negative rails, the initial voltage reversal produces a shorter, larger pulse. In the same case the five negative monitors peak at 66.8 to 76.9 mA and spend 24.5 to 44.4 µs above the 50 mA threshold. Reducing the maximum step from 1 µs to 250 ns gives the same five crossings.

The [TI switching cases](ti.csv) check the first 2 ms around enable on one rail at a time. With 10 µF and no steady demand, u4_10u_0m.cir gives 62.7 mA equivalent on -15 V and about 62 µs total above threshold. The finer step gives 62.6 mA and 61.5 µs. On -12 V, u6_10u_0m.cir gives 56.0 mA and 14.7 µs. Both rails remain below threshold at 4.7 µF with zero or 20 mA demand. The TI and averaged models differ in pulse shape and duration.

## Selector and measurement assumptions

The [schematic](../../../../19v-10rail-rev10-schematic.pdf), [board](../../../../kicad/19v-10rail-rev10.kicad_pcb), [BOM](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) and [placements](../../../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) identify SW2 pin 2 as SET50. R230 and R231 contribute 510 Ω each from V_ZERO to SET50. Removing a selector position must preserve this total to retain the same threshold.

The [generator](check_range.py) copies the selector from [trip.cir](../../trip.cir), sets sel to 2 and uses an independent nominal 5 V reference for the measurement circuit. The 1.266407 V threshold minus 0.996016 V at zero current gives 0.270391 V. Dividing by 5 V/A gives 54.08 mA. The 25 mA comparison uses 1.131274 V from [trip.csv](../../trip.csv). The 50 mΩ shunts and 100 V/V monitors use a 30 kHz pole. Negative channels include the 22 kΩ series resistor, clamp estimate and 12 pF assumed input capacitance from trip.cir.

The CSV files distinguish shunt peaks from peaks at the comparator expressed as equivalent current. The time columns sum all intervals above each threshold. The simulation excludes comparator delay, latch capture, supply shutdown and device mismatch. Threshold crossings identify trip risks. The supplier must verify behavior under the [bench guide](../../../../output/pdf/Rev10-Bench-Test-Guide.pdf) before assigning a usable load range.

## Reproduction

Run the following commands from this directory with LTspice 26.2.1. The [switching study](../../switching/README.md) describes the private TI LM76003_TRANS 1.10 library. The script writes copies and plot definitions in runs and checks all ten final voltages in each averaged run.

```powershell
python check_range.py "<path to LTspice.exe>" averaged
python check_range.py "<path to LTspice.exe>" ti
```

The 21 averaged cases use [fitted.cir](../slew/averaged/fitted.cir), 19.338 V internal supply, 35 mΩ source resistance, 100 mΩ and 1.5 µH cable, 27 °C and Gear integration. The measurement window is 180 to 275 ms. The stress cases use 20% extra external capacitance, half the internal values scaled by capfactor and the fast ramp. Each external capacitor has 20 mΩ series resistance.

The nine TI cases copy [U4](../slew/ti/u4_open.cir) and [U6](../slew/ti/u6_open.cir) with the fitted SS/TRK pins open. They begin with +0.222 V on the socket relative to the return. The bus rises at 0.5 V/ms through 50 mΩ. Node 0 is the local negative converter reference and g is board ground. The measurement window spans 100 µs to 2 ms at 27 °C with trapezoidal integration, 50 ns maximum step or 20 ns for [U4 fine](../slew/ti/u4_fine.cir). LTspice flags two small diode emission coefficients in the TI model. The listed runs complete with those numerical cautions.
