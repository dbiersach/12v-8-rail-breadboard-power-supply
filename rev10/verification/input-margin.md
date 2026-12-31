# Rev 10 input current margin

The [source decks](../simulation/ltspice/README.md) separate adapter voltage from the voltage at J1. Use the [BIAS rows](../simulation/lm76003/electrical.csv) for the following estimates. The nominal U12 setting is 18 / 5.36 = 3.358 A. With 10% low response and 2% high R55, 18 × 0.90 / (5.36 × 1.02) gives 2.963 A. The auxiliary branch bypasses U12.

| Ten loads at 500 mA | J1 voltage | J1 current | U12 current | U12 margin |
|---|---:|---:|---:|---:|
| plugmin.cir | 18.231 V | 2.673 A | 2.668 A | 690 mA |
| plugtyp.cir | 18.992 V | 2.564 A | 2.559 A | 799 mA |
| plugmax.cir | 19.752 V | 2.463 A | 2.459 A | 899 mA |
| stress.cir | 17.391 V | 2.805 A | 2.801 A | 162 mA |
| loss.cir | 17.366 V | 2.911 A | 2.906 A | 57 mA |

The source set points compensate cable loss in the fixed-loss reference cases. Extra stage loss shifts the endpoints slightly. The two stress decks use an 18.05 V internal source and a 0.20 Ω cable. Loss adds 1.5 W and assumes a 53 mΩ pass device. Do not reproduce it on hardware. The 2.68 A control falls out of regulation.

These means cover 274 to 275 ms after delayed loading. They omit latching and retries. The [startup study](../simulation/ltspice/startup/README.md) shows a stalled bus with simultaneous demand. Start unloaded. No continuous or loaded-start rating applies. The 4.74 A adapter rating cannot override U12, F1 or L5.

The [monitor table](../simulation/ltspice/monitor-checks.csv) and [40 trip results](../simulation/ltspice/trip.csv) use separate circuits. Confirm the ten signed voltages, real cable drop, trip delays, retained indication, temperatures, adapter overload and allowed load combinations under the [supplier test plan](../output/pdf/Rev10-Bench-Test-Guide.pdf).
