# Rev 10 startup with SW2 at 100 mA

The 100 mA setting reduces startup requests with 10 µF and light loads. Keep all four SW2 positions. A circuit that needs a lower trip threshold can suffer damage before the 100 mA setting responds. The simulated trip points are provisional.

## Results by load

Each entry counts the rails above the 100 mA threshold in a [ten-rail averaged simulation](averaged.csv). Each rail has the indicated capacitance and steady demand. The simulation leaves the regulators enabled to measure all ten channels independently. One crossing can shut down the physical board. A crossing alone cannot establish that the hardware latches.

| External capacitance per rail | 0 mA | 20 mA | 40 mA | 80 mA | 100 mA |
|---|---:|---:|---:|---:|---:|
| 1 µF | 0 | 0 | 0 | 0 | 0 |
| 4.7 µF | 0 | 0 | 0 | 0 | 5 |
| 10 µF | 0 | 0 | 0 | 1 | 9 |
| 22 µF | 5 | 5 | 2 | 6 | 10 |

At 10 µF and 20 mA per rail, sw2_all_10u_20m.cir gives five crossings on the 50 mA setting and none at 100 mA. At 80 mA per rail, sw2_all_10u_80m.cir puts +12 V above the 100 mA threshold for 3.66 ms. Charging current depends on how quickly each rail rises. Demand can change the rate of rise, so a lighter load can produce a higher peak.

## Negative rails near the threshold

The [TI switching cases](ti.csv) isolate the two LM76003 converters. Both cross at 10 µF with 80 mA and at 22 µF with no steady load. The table gives peak filtered voltages expressed as equivalent shunt current. The [sensitivity cases](corners.csv) halve the internal effective capacitances and reduce positive precharge from 222 to 70 mV. These combined changes test sensitivity without assigning a probability.

| External load per rail | U4 (-15 V) | U6 (-12 V) | U4 sensitivity | U6 sensitivity |
|---|---:|---:|---:|---:|
| 10 µF, 20 mA | 76.0 mA | 64.3 mA | 92.6 mA | 80.9 mA |
| 10 µF, 40 mA | 95.8 mA | 83.5 mA | 103.3 mA | 90.4 mA |
| 12 µF, 20 mA | 87.3 mA | 73.3 mA | 109.2 mA | 96.7 mA |
| 12 µF, 40 mA | 107.1 mA | 92.6 mA | 115.3 mA | 101.4 mA |

In u4_half_12u_20m.cir the -15 V channel exceeds the threshold for 5.54 µs total. In u4_half_12u_40m.cir it exceeds the threshold for 45.12 µs. The ten-rail averaged model misses both crossings under its own stressed assumptions. The models use different bus and initial conditions. Neither establishes a guaranteed capacitance limit. A nominal 10 µF capacitor with +20% tolerance can reach 12 µF.

## Measurement and reproduction

[check_startup.py](check_startup.py) copies the [fitted averaged deck](../slew/averaged/fitted.cir) and [TI decks](../slew/ti/). The sources retain the [Rev 10 connections and regulator models](../slew/README.md). Each external capacitor has 20 mΩ series resistance and returns to the socket center. The demand follows the signed rail voltage with a tanh transition scaled to 0.5 V.

The [SW2 divider](../../trip.cir) uses position 3 and an ideal 5 V reference at 27 °C. The comparator threshold is 1.531069 V. Subtracting the 0.996016 V zero and dividing by 5 V/A gives 107.01 mA. The monitor has a 30 kHz pole. The negative comparator input includes a 22 kΩ protection resistor, diode and 12 pF capacitance. The over50_us column compares the same trajectory with 1.266407 V. The model omits comparator and latch dynamics, reference variation, monitor errors and production tolerances in the divider.

- The ten-rail case uses the parent 19.338 V source, 35 mΩ source resistance and a 100 mΩ, 1.5 µH cable. Gear runs from startup to 275 ms with a 1 µs maximum step. Measurements span 180 to 275 ms. All rail averages from 271 to 275 ms fall within 5% of nominal with shutdown disabled. The stress cases halve the internal capacitances scaled by capfactor and shorten the modeled 4 ms ramp to 3.2 ms. The fine run at 250 ns changes the 10 µF unloaded maximum by 0.02 mA.
- The [private TI model](../../switching/README.md) uses MODE=0 and FASTSS=0. Node 0 is the local negative reference and g is board ground. The bus rises at 0.5 V/ms through 50 mΩ from 13 V for U4 and 10.8 V for U6. Trapezoidal integration uses a maximum step of 50 ns. Measurements span 100 µs to 2 ms around enable. Reducing the step to 20 ns changes the unloaded U4 peak from 62.68 to 63.40 mA. LTspice flags small emission coefficients in the TI model. A crossing within a fraction of a milliampere warrants caution.

Use LTspice 26.2.1 with the private library in the linked switching study. Run check_startup.py with the LTspice executable path as the first argument and averaged, ti or corners as the second. Each group writes decks, plot settings and logs under runs and a CSV here. Use tables as the first argument to check the generated sources against the local decks and read the logs. The full study has 27 ten-rail runs and 25 single-converter runs.
