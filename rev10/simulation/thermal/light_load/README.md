# REV10 classroom load calculations

For cooling decisions, use the [Rev 10 U4 and U6 loss study](../../lm76003/README.md). The reference results here use 97.5 mW of fixed loss for each converter. The separate study uses TI efficiency curves for the two LM76003RNPR stages.

At 25 °C the four-load reference case predicts a front peak of 36.2 °C. The [TI-based maps](../../../verification/thermal/Rev10-LM76003-surfaces.pdf) give 45.2 or 49.3 °C. Use those estimates for the supplier test plan.

The [bare-board plots](../../../verification/thermal/REV10-50mA-maps.pdf) use the nominal 8 W/(m²·K) per face. Compare the [balance rows](balance.csv) for different assumptions. The three Rev 10 LTspice logs supply the electrical losses.

## Why the idle case runs almost as warm

| LTspice deck | External loads | Power at J1 | Power delivered at sockets | Board heat |
| --- | --- | ---: | ---: | ---: |
| [paired50.cir](paired50.cir) | Four outputs | 3.165 W | 1.840 W | 1.325 W |
| [positive50.cir](positive50.cir) | Two positive outputs | 2.229 W | 0.919 W | 1.310 W |
| [idle.cir](idle.cir) | None | 1.296 W | 0 W | 1.296 W |

The [reference model](../../ltspice/supply.inc) assigns 97.5 mW per enabled converter. The negative divider draws 15.4 mA. R123 dissipates about 42 mW. The [pad values](paired50_pads.csv) differ from local cell maxima.

Run [light_load.py](../light_load.py) and [light_load_maps.py](../light_load_maps.py) with the [thermal dependencies](../README.md#reproduce-the-maps). The lower_fixed and higher_fixed cases vary assumed converter fixed loss by ±50%.
