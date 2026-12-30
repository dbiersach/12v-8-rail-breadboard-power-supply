# REV8 bare board reference at 50 mA per loaded output

These electrical terms also feed the [four-heatsink assembly model](../four_heatsinks/README.md). The thermal results below omit the four heatsinks.

At 25 °C ambient, the model predicts a 40.2 °C peak on the component side and 33.4 °C on the underside with 50 mA on each of +15 V, −15 V, +3.3 V and −3.3 V. All six remaining outputs stay enabled with no external load. With only the two positive outputs loaded, the predicted peak falls by 0.1 °C.

[Both faces at 20, 25 and 30 °C](../../../verification/thermal/REV8-50mA-maps.pdf) · [Surface statistics](../../../verification/thermal/surface-50mA.csv) · [Full load and cooling assumptions](../README.md)

![REV8 board at 25 °C with four 50 mA loads](../../../verification/thermal/paired50-25C.png)

| Ambient | Component side mean | Component side peak | Underside peak | U12 pad mean |
| --- | --- | --- | --- | --- |
| 20 °C | 25.7 °C | 35.2 °C | 28.4 °C | 25.7 °C |
| 25 °C | 30.7 °C | 40.2 °C | 33.4 °C | 30.7 °C |
| 30 °C | 35.7 °C | 45.2 °C | 38.4 °C | 35.7 °C |

The table uses the four loaded outputs. At 30 °C ambient the peak reaches the 45 °C target within model uncertainty. Keep the [ventilated guard and at least 20 mm clear below the fins](../../../mechanical/integration-bom.csv). The supplier needs to verify both faces, component cases and accessible surfaces in the assembled unit before assigning a continuous rating. The board model cannot establish touch safety. See the [bench guide](../../../output/pdf/Rev8-Bench-Test-Guide.pdf), especially pages 1, 20, 21 and 24.

## Why the idle case runs almost as warm

| LTspice deck | External loads | Power at J1 | Power delivered at sockets | Board heat |
| --- | --- | ---: | ---: | ---: |
| [paired50.cir](paired50.cir) | Four outputs | 3.170 W | 1.844 W | 1.326 W |
| [positive50.cir](positive50.cir) | Two positive outputs | 2.232 W | 0.922 W | 1.311 W |
| [idle.cir](idle.cir) | None | 1.297 W | 0 W | 1.297 W |

The [averaged circuit model](../../ltspice/supply.inc) assumes 97.5 mW of fixed loss per enabled converter. That accounts for 0.975 W before any external load draws current. The −3.3 V feedback divider also conducts at idle. The model assigns about 43 mW to R123 in all three cases. At 25 °C ambient its [mean pad temperature](paired50_pads.csv) is 36.3 °C with four loads. The hottest 0.5 mm cell near the pad reaches 40.2 °C. U12 carries far less current than at full load.

The [sensitivity calculations](balance.csv) change one assumption at a time. With four loads at 25 °C ambient, changing the fixed converter loss by ±50% gives peaks of 37.2 to 43.1 °C. Changing ventilation alone gives 38.2 °C in open air and 43.6 °C with restricted airflow. A 1 mm grid moves the peak near U5 at 36.5 °C. Omitting heat conduction between package leads moves it near U2 at 40.6 °C. These cases show why neither the exact location nor the last few degrees are certain. They do not bound all possible temperatures. A useful check on the fixed-loss assumption is the predicted 68 mA idle draw at J1 with all converters enabled.

## Reproduce the estimates

The [REV8 electrical study](../../ltspice/README.md) documents the model and its limits. LTspice 26.2.1 uses 27 °C, Gear integration, UIC startup, a 1 µs maximum step and a 275 ms run. The source compensates for the 135 mΩ series path to hold J1 near 19.00 V at steady load. Each pair shares a 35 mΩ external return to TP4. The loads ramp from 251 to 252 ms. The [electrical results](electrical.csv) use the final millisecond and signed socket voltages relative to TP4. The difference between input and socket power excludes external wiring losses.

The [Python calculation](../light_load.py) distributes the [electrical terms](terms.csv) among [board components](sources.csv). The [four-layer board model](../board_model.py) solves for thermal equilibrium separately. The guarded case assumes combined convection and radiation coefficients of 5 W/(m²·K) on top and 6 W/(m²·K) underneath. Heat sources and coefficients stay fixed as room temperature changes. The rise grids start at the lower left on the component side. The maps mirror the underside left to right.

From the parent thermal directory, run `python light_load.py` with the saved tables, then `python light_load_maps.py`. Use the [thermal study dependencies](../README.md). To refresh the electrical terms, run LTspice with `-b` on each deck, keeping the relative include and matching plot definitions. Pass the directory containing the three logs to `python light_load.py` and regenerate the maps. Keep logs and waveforms outside the release.
