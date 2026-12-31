# U4 and U6 loss estimate

At 25 °C ambient with ten 500 mA loads, the board reaches an estimated 51.5 to 55.8 °C near U6 or U4. With no load it reaches 44.9 to 49.4 °C near U4. See the [two-sided map](../../../verification/thermal/converter-loss-25C.png) for the full-load case with the higher loss.

The [averaged circuit model](../../../../../rev10/simulation/ltspice/supply.inc) gives every converter 97.5 mW of fixed loss. U4 and U6 are LM76003RNPR parts that keep switching at every load across the bus plus their own output. This study replaces the loss at those two parts and keeps every other heat source and cooling assumption.

## Where the losses come from

| Input | Value | Source |
|---|---|---|
| Loss at 0.1 A | 0.38 W at 24 V, 0.80 W at 48 V | Read by eye from TI SNVSAK0, Figure 32 |
| Loss at 0.5 A | 0.383 W at 24 V, 0.818 W at 48 V | Read by eye from TI SNVSAK0, Figure 32 |
| Voltage across each part | 34.1 V at U4, 31.1 V at U6 with a 19 V bus | Schematic |
| Extra conduction at full load | 70 mΩ times the added squared coil current | Assumed |
| BIAS current | 7 mA from the full span | Assumed, with BIAS at the local negative ground |

The curve cases leave out the BIAS term. The bias cases add about 0.15 W at U4 and 0.13 W at U6. TI's curve covers a 12 V output buck converter, so its use here is an approximation.

## Results at 25 °C ambient, open board

| Case | Board W | Front peak °C | Hottest |
|---|---:|---:|---|
| full_curve | 4.42 | 51.5 | U6 |
| full_bias | 4.69 | 55.8 | U4 |
| paired50_curve | 2.19 | 45.0 | U4 |
| paired50_bias | 2.46 | 49.5 | U4 |
| idle_curve | 2.16 | 44.9 | U4 |
| idle_bias | 2.44 | 49.4 | U4 |

The [balance table](balance.csv) gives temperature rise above ambient in kelvin and includes the reduced and restricted cooling cases. The loss_curve and loss_bias rows add 1.5 W across the ten converters with shutdown omitted. Never reproduce that case on hardware. No board has been measured.

The script reads the solver and saved losses from rev10 and writes only inside rev10_review. Run [converter_loss.py](../converter_loss.py) with the [thermal dependencies](../../../../../rev10/simulation/thermal/README.md#reproduce-the-maps).
