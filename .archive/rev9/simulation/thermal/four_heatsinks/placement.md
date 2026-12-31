# REV9 heatsink placement under reduced airflow

Keep the [four specified positions](../../../mechanical/REV9-bonding.pdf). With 25 °C ambient, ten simultaneous 500 mA loads and 3.739 W of heat, the [open-board model](README.md) gives a peak of 43.6 °C. This placement study uses weaker front and rear heat transfer of 5 and 6 W/(m²·K) and the same 60 K/W per sink, including tape.

![REV9 heat maps with the specified and alternative placements at reduced airflow](../../../verification/thermal/heatsink-placement-study.png)

| Reduced airflow | Specified bonds | Best of 11 alternatives |
|---|---:|---:|
| Front peak | 46.83 °C near U18 | 46.45 °C near U5 |
| Rear peak | 40.98 °C | 43.71 °C |

The best trial reduces the front peak by 0.37 °C and raises the rear peak by 2.73 °C. The alternative does not have an approved bonding drawing. Keep HS1 behind U12 and use the drawing for HS2 through HS4. All [trial coordinates](../../../verification/thermal/heatsink-trials.csv) use the front lower left. The drawing specifies the view from the back.

## Method and limits

Run [four_heatsinks.py](../four_heatsinks.py) with --reference and then [heatsink_search.py](../heatsink_search.py). The solver checks the specified placement against both reference grids. It screens rear mask openings and printed strokes on a 0.5 mm grid. Each trial uses the six copper layers and the 736 plated via barrels.

The script computes sensitivities at ten front cells using extra heat-flow solves. It forms a nonnegative weighted average of their temperatures with weights summing to one, then allows idealized patch placements in the linearized cooling calculation. The strongest [calculated lower bound](../../../verification/thermal/heatsink-bounds.csv) is 46.08 °C under these assumptions. This result applies only to the discretized model. Neither placement study verifies actual contact temperatures.
