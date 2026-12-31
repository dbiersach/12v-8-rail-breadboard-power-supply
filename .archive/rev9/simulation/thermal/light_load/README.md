# REV9 classroom load calculations

The [installed heatsinks](../four_heatsinks/README.md) give an estimated 35.6 °C board peak near R123 at 25 °C ambient with 50 mA on each of ±15 V and ±3.3 V. The remaining six rails stay enabled at no external load. See the [bonded map](../../../verification/thermal/bonded-paired50-25C.png).

The [bare-board plots](../../../verification/thermal/REV9-50mA-maps.pdf) use the reduced-airflow reference without heatsinks. Compare the [balance rows](balance.csv) for different assumptions. The saved REV8 electrical losses feed the six-layer REV9 thermal model.

## Why the idle case runs almost as warm

| LTspice deck | External loads | Power at J1 | Power delivered at sockets | Board heat |
| --- | --- | ---: | ---: | ---: |
| [paired50.cir](paired50.cir) | Four outputs | 3.170 W | 1.844 W | 1.326 W |
| [positive50.cir](positive50.cir) | Two positive outputs | 2.232 W | 0.922 W | 1.311 W |
| [idle.cir](idle.cir) | None | 1.297 W | 0 W | 1.297 W |

The [averaged circuit model](../../ltspice/supply.inc) assumes 97.5 mW of fixed loss per enabled converter. That accounts for 0.975 W before any external load draws current. The −3.3 V feedback divider also conducts at idle. The model assigns about 43 mW to R123 in all three cases. At 25 °C ambient its [mean pad temperature](paired50_pads.csv) is 35.1 °C without heatsinks at reduced airflow with four loads. The hottest 0.5 mm cell near the pad reaches 38.2 °C. U12 carries far less current than at full load.

Run [light_load.py](../light_load.py) and [light_load_maps.py](../light_load_maps.py) with the [thermal dependencies](../README.md#reproduce-the-maps). The lower_fixed and higher_fixed cases vary assumed converter fixed loss by ±50%.
