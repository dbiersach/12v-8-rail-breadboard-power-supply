# Rev 10 mixed-load regulation

Rev 10 keeps the ten 500 mA design targets, fanless cooling and 500 kHz forced pulse-width modulation (PWM). Low electrical noise, small ripple and recovery under changing loads take priority over the 45 °C design goal. No measurement establishes acoustic silence or low electrical noise. Each output regulates voltage. The load sets the current and the selectable overload circuit can request shutdown.

## Example with an analog pair and changing loads

The [mixed_load.cir](mixed_load.cir) simulation uses 50 mA on each side of J4 (±9 V) with a common return at J4.2. The +5 V, +3.3 V and +12 V loads each start at 25 mA. Each rises separately to 250 mA and returns to 25 mA. The five other outputs remain enabled without external loads. This example illustrates an uneven load. Each [signed rail and return](../../../verification/channels.csv) has its own test location.

| Socket and return | Socket at 25 mA | Socket at 250 mA | Socket drop | Drop including modeled return |
|---|---:|---:|---:|---:|
| J5.3 to J5.2 | +4.9882 V | +4.9549 V | 33.3 mV | 41.2 mV |
| J6.3 to J6.2 | +3.3236 V | +3.2723 V | 51.3 mV | 53.5 mV |
| J3.3 to J3.2 | +11.9912 V | +11.9467 V | 44.5 mV | 52.4 mV |

These are settled averages. All three modeled outputs return to their initial means to the precision shown. The largest relative change is on +3.3 V, about 1.55% of nominal voltage at the socket. This is a load regulation estimate. It cannot establish switching ripple, peak excursion or recovery time.

The [averaged model](../supply.inc) assigns 25 mΩ to FB13, 78 mΩ to F13, 50 mΩ to R203 and 50 mΩ to copper and the outgoing connection. At 225 mA more demand these drop another 45.7 mV. Control error adds about 5.6 mV and the 10 mΩ return adds 2.25 mV. See the [independent switching results](../switching/resistance/README.md).

## Model conditions

Run the deck in LTspice with [the include](../supply.inc) in the parent directory. The [plot settings](mixed_load.plt) display socket and remote voltage. LTspice 26.2.1 for Windows uses Gear integration at 27 °C with a 1 µs maximum step, a precharged source and initially discharged board. The 19.06 V internal source feeds 35 mΩ plus 0.10 Ω and 1.5 µH of cable. J1 ranges from 19.021 to 19.041 V during the 254 to 269 ms comparison.

The initial loads rise over 251 to 252 ms. Each pulse starts at 255, 260 or 265 ms and begins falling 2 ms later. Each edge lasts 10 µs. Means cover the millisecond before the rising edge and the intervals 1 to 2 and 3 to 4 ms from that edge. TP4 is the reference for modeled socket voltages. Each remote reading subtracts the voltage of the corresponding return. The reference model uses the Rev 10 averaged converter equations for the Rev 10 circuit. It omits switching edges, distributed PCB impedances, actual adapter noise, device tolerances and acoustic effects. Use the [separate LM76003 study](../../lm76003/README.md) for heat estimates.

## Supplier qualification

The supplier's test engineer must use the [bench guide](../../../output/pdf/Rev10-Bench-Test-Guide.pdf), including its isolation, discharge, load restrictions and stop conditions. The [page 4 limits](../../../output/pdf/Rev10-Bench-Test-Guide.pdf#page=4) need numerical acceptance criteria from the intended experiments. Agree on the allowed DC error, ripple bandwidth and ceiling, noise bands, load edge rates, maximum excursion and time to recover before qualification. The provisional ±5% voltage screen does not define low noise.

Require signed voltage and current records at the sockets and at the breadboard, including the actual leads and returns. Cover idle, representative light loads, asymmetric operation, rising and falling demand and approved individual loads up to the design target. Include the ±9 V channels while a digital rail switches load. Record the probe noise floor, bandwidth, peak-to-peak ripple, RMS noise in each specified band, spectrum, overshoot, undershoot and settling time. Compare the isolated bench source and the paired adapter under the same load. Check for audible tones from the board and adapter.

Require idle and loaded temperatures at U4 and U6 and both board faces on the final supplier-installed supports. The [contact stop on page 24](../../../output/pdf/Rev10-Bench-Test-Guide.pdf#page=24) remains separate from the 45 °C design goal. A continuous rating or student access requires measured qualification.
