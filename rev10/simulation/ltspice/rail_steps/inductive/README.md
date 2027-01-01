# Rev 10 coil and motor faults

A coil keeps current flowing when a contact opens. If one lead comes out at the breadboard, the socket diode loses its connection to the coil. The current charges the small capacitance across the gap until something conducts. An arc can pit the contact. A student’s switching transistor can avalanche, and the disturbance can reach adjacent signals. The voltage at the supply can look normal throughout the event. See [TI’s inductive discharge discussion](https://www.ti.com/lit/an/slvae59a/slvae59a.pdf#page=10).

The [Rev 10 netlist](../../../../19v-10rail-rev10-kicad-netlist.net) places D20 through D29 at regulator nodes. D10 and D13 protect selected positive nodes upstream of the output shunts. There is no diode directly across each pair of signed socket contact and common return. The [protected output design](../../../../engineering/protected/README.md) adds paths on the load side of the disconnects. It cannot close a loop through a missing wire.

## What happens at J6

The [nine LTspice cases](results.csv) use Rev 10 J6.3 relative to the far end of J6.2. The winding in `gap.cir` stores 0.5 × 0.100 H × (0.100 A)^2 = 0.00050 J. With 100 pF across the opening, 0.100 A / 100 pF gives an initial rise of about 1 V/ns. The model excludes breakdown. A 30 V crossing is a timing marker, not a predicted arc voltage or safety threshold.

| Deck | Simulated result |
|---|---|
| gap.cir and gap_fine.cir | The gap crosses 30 V in 33.23 ns at both time steps. |
| gap_1nf.cir | At 1 nF the crossing takes 302 ns. |
| socket_diode.cir | A Schottky at the socket leaves the crossing at 33.23 ns. |
| coil_diode.cir | A diode that stays across the winding limits the reverse swing to -0.384 V in this model. |
| coil_cap.cir | Moving the 10 µF capacitor across the winding lets the winding ring to -7.49 V. |
| regen.cir and regen_load.cir | A driver returning 250 mA for about 3 ms raises the unloaded bus from 19 V to 19.606 V. With 190 Ω across the bus it ends at 18.995 V. |
| stall.cir | A stationary 1 mH, 3 Ω motor draws 717 mA peak. The 500 mA setting requests shutdown after 239 µs. |

A spinning motor can return power with the normal output polarity. A reverse-biased flyback diode then stays off. Forced pulse-width modulation can transfer that energy to the input, and a forward overcurrent threshold can miss it. See [TI on motor regeneration](https://www.ti.com/lit/ta/ssztch8/ssztch8.pdf) and the [reverse-current and absorber simulations](../protected_outputs/README.md).

For a fixed-polarity coil, the supplier must integrate a diode at the winding with the cathode toward the more positive terminal and the anode toward the return on a positive drive. The current circulates through the winding and diode even after either supply lead opens. A reversible driver needs a recirculating bridge and an energy sink rated for the motor. A fixed diode across a reversing motor can short the driver. Keep hardware qualification on hold. Never reproduce these simulations by pulling powered leads, forcing current into a supply or shorting outputs.

## Model and reproduction

[The U2 template](u2_source.inc) copies the routed +3.3 V switching study. The [generator](inductive_loads.py) places each deck in `runs/<case>/<case>.cir` with a relative include of the [project PWM model](../../switching/peak_pwm.inc). The input uses a source-only 19 V supply, 50 mΩ series resistance and 200 µF plus local capacitors. Converter ground is zero. Each lead has 50 nH. The remote capacitor has 20 mΩ series resistance. The Schottky model uses 0.38 V plus 40 mΩ. The 100 mH winding starts at 100 mA with 33 Ω series resistance. Its switch opens over 10 ns at 3 ms. The regeneration stimulus changes from +25 to -250 mA over 10 µs. LTspice uses trapezoidal integration at 27 °C with initialized storage, 10 ns maximum step (5 ns for the fine case), and stops at 5 ms or 6 ms for regeneration. Results cover the interval from 3 ms to the end.

The stall case uses the [coupled averaged supply](../protection/README.md) with the motor switched on at 254 ms, zero initial winding current and no back electromotive force. The run ends at 264 ms. Plot V(dut,ret), V(dut,coil), V(coil,ret), I(Ltest) and V(bus) in the winding cases. The stall case uses V(dut_p3v3,ret3v3), I(R203), I(Lmotor) and V(trip).

Run `python inductive_loads.py <path-to-LTspice.exe>` and `python measure_inductive.py` here with NumPy and the adjacent project studies available. The scripts use project models and idealized elements. No vendor motor or arc model is included.
