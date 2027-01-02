# Rev 10 loads during startup

Run `python start_loads.py "<path to LTspice.exe>"` on Windows with LTspice 26.2.1. The [generator](start_loads.py) creates independent decks under runs. The [results](results.csv) use volts and amperes. Empty cells do not apply. The script flags missing measurements and simulator errors. Keep the [parent decks](../README.md), [LM76003 stage losses](../../lm76003/loss.inc) and [switching generator](../switching/resistance/README.md) together.

## Capacitor charging at the 25 mA setting

Run `python charging.py "<path to LTspice.exe>"` with the same files. The [generator](charging.py) uses the nominal ten-rail source described below. The [table](charging.csv) identifies every deck. Each external capacitor starts discharged with 20 mΩ series resistance to its socket center. The measurement window spans 180 to 275 ms. The suffix 250n identifies the smaller maximum step for the 10 µF cross-check. The J6 startup branches include D55 and D56 on the shunt side of the fuses.

Each model monitor adds 5 V/A of forward shunt current to 0.996016 V and uses a 30 kHz pole. The nominal 1.1315 V threshold corresponds to 27.1 mA. The table reports total time above threshold without shutting down the converters. The comparator, latch, tolerances and actual shutdown sequence determine whether the board trips.

With one 10 µF capacitor at a time, +12 V peaks at 31.9 mA and crosses for 3.99 ms. All five negative rails cross for 41 to 100 µs. With 10 µF and a 20 mA load on each rail, every rail except +5 V crosses. With 1 µF per rail and either zero or 20 mA per rail, none crosses. These examples do not set a capacitance rating. The [filter comparison](../j6_flyback/README.md) covers the effect of slowing the trip response.

## Ten simultaneous loads

Each source draws its set current times tanh of the load voltage magnitude divided by 0.5 V from turn-on. The return is the corresponding center contact. Final rail columns give magnitudes averaged over 271 to 275 ms. The supply uses the Rev 10 plugtyp source network and initial conditions, nominal capacitors, 27 °C, Gear, 1 µs maximum step and the TI curve with 7 mA BIAS allowance. Peak covers U12 current from 180 to 275 ms. The nominal internal source is 19.338 V with a 3.358 A clamp. The weak case uses 18.6 V, 2% high current-setting resistance and 10% low response for 2.963 A. The source resistance is 35 mΩ plus a 100 mΩ, 1.5 µH cable.

All four nominal cases reach the provisional voltage band. With the weak supply, 250 and 400 mA per rail reach it. At 450 and 500 mA the bus averages 13.71 and 11.34 V. The +15 V rail averages only 0.75 and 0.014 V. These are finite observation windows without full fault logic. No loaded startup rating follows. Require unloaded startup pending supplier qualification.

## Added capacitance and reverse current

With all other loads off, a discharged 1, 10 or 47 µF capacitor with 20 mΩ ESR across J3.3 and J3.2 gives 3.38, 31.91 or 140.96 mA peak through R201. The peak12 column measures this current. The separate trip model cannot establish a trip from a peak alone. Downstream stored energy can discharge without passing through a shunt.

In cap_100u each socket rail has its own discharged 100 µF, 20 mΩ ESR load to its center return. The absolute peak currents through R200 to R209 range from 45.6 to 484.8 mA over 180 to 275 ms. J6.3 and J6.1 reach 91.2 and 415.6 mA respectively. The simulator measures the untripped demand. The hardware retains startup protection. Do not infer that every range starts with these capacitors.

The reverse case uses only the U2 routed switching approximation with a 19 V source, ideal blocking diode with 50 mΩ on resistance and 200 µF precharged bus with 0.30 Ω ESR. At 3 ms the J6.3 load changes from +25 to -250 mA in 10 µs. The bus averages 19.00 V over 2.9 to 3 ms and 19.60 V over 5.9 to 6 ms. The final shunt current is -250 mA. This 27 °C, 10 ns maximum step trapezoidal model omits all other converters, input clamps and latch behavior. It illustrates energy direction only.

Never backfeed a rail, parallel supplies or short a capacitor. The supplier follows the isolation, discharge and stop rules on [pages 1, 24, 26 and 27](../../../output/pdf/Rev10-Bench-Test-Guide.pdf).
