# REV8 heatsink placement at full load

This comparison uses weaker cooling at 5 and 6 W/(m²·K). For the specified open board at 8 W/(m²·K) per face, see the [open-board calculation](README.md). Keep the specified bond locations. At 25 °C ambient, moving the four heatsinks cannot meet 45 °C in this model. The [comparison](../../../verification/thermal/heatsink-placement-study.png) shows the same 19 V input, ten 500 mA loads, 3.739 W of heat and 60 K/W per bond and sink in both cases. The white squares project the bases onto the front face.

![Current and alternative heatsink locations on front surface temperature maps](../../../verification/thermal/heatsink-placement-study.png)

| Board surface | Specified locations | Lowest peak in 11 alternatives |
|---|---:|---:|
| Front peak | 48.49 °C near U18 | 48.02 °C near U5 |
| Rear peak | 41.95 °C | 44.60 °C |
| Front cell near U12 at (20.25, 89.25) mm | 44.87 °C | 47.43 °C |

Trial 11 lowers the front peak by 0.47 °C but raises the rear peak by 2.65 °C. It moves a sink away from U12 toward U5 and groups two bases near U18. The input area warms up. The hottest cells near U5, R123 and U18 differ by less than 0.01 °C in the calculation. The model cannot distinguish physical temperatures that closely. The [assembly drawing](../../../mechanical/REV8-bonding.pdf) retains the specified locations.

The [reference grid](balance.csv) uses the still-air case labeled `guard` for each trial. The delivered PCB has no enclosure. The calculation uses the saved electrical losses from [REV8 plugtyp.cir](../plugtyp.cir). It excludes junction and fin temperatures. The assumed heat transfer through the bond and fins needs bench verification.

## Search and clearance checks

Run `python heatsink_search.py` from `rev8/simulation/thermal/` with the same dependencies as the maps. The [search script](../heatsink_search.py) checks the current layout against both archived surface grids within 0.000006 °C. It uses the same copper, via, package and loss calculations as [board_model.py](../board_model.py). Each full solve checks heat balance within 0.0000001 W and finds the peak over both faces. The [trial table](../../../verification/thermal/heatsink-trials.csv) uses millimeters from the front lower left with J1 at left. The trial coordinates are for analysis only.

The 0.5 mm grid gives 69,629 possible centers for a 14 mm square. The search keeps 46,951 after screening the [bottom legend](../../../gerbers/19v-10rail-rev8-B_Silkscreen.gbr), [mask openings](../../../gerbers/19v-10rail-rev8-B_Mask.gbr), mounting holes and edges. It reserves an 8 mm half-width around each center for placement and rotation error, 4 mm around mounting centers and 2.1 mm around other mask openings. It requires at least 16.5 mm between centers along one axis. These are screening assumptions. A supplier would need to confirm via sealing, flatness, hardware and bench clearances for any new layout.

The script estimates the effect of each center on ten hot cells. It searches combinations using SciPy differential evolution and then moves one sink at a time. Each new full solve adds another set of estimates to the search. The lowest peak tested is an upper bound on the best attainable value. The search does not exhaust every four-position combination.

## Why the target falls outside the model

A board's peak is at least as high as any weighted average of the ten cells with nonnegative weights that sum to one. For each trial, the script uses an additional heat-flow solve per cell to find how strongly each rear patch affects that cell. It uses those sensitivities to give cooling the most optimistic credit consistent with the model.

To see why the estimate is optimistic, write the heat-balance matrix as D minus B. D is the positive diagonal and B contains the nonnegative connections between nodes. Adding rear cooling increases D. The grounded thermal network has a convergent inverse expansion in powers of D⁻¹B, followed by D⁻¹. Each term in a cell's temperature rise is a nonnegative multiple of a product of reciprocal diagonal entries. Such a product is convex because its logarithm is a sum of negative logarithms. The sum is convex too. A tangent plane therefore underestimates the temperature for any relocation.

The script forms a weighted sum of these tangent planes. It adds back the tangent contributions of the four starting patches, then subtracts four times the largest weighted cooling contribution anywhere on the board. This even lets all four sinks claim the same best spot. A linear program selects the [cell weights](../../../verification/thermal/heatsink-bounds.csv). The script checks the maximum over all 69,629 centers for those weights, including mechanically blocked sites.

The strongest square-patch lower bound is 47.49 °C (trial 5). As a separate check, the script allows 3,136 distinct half-millimeter cells anywhere on the rear face to receive the same cooling per unit area. This removes even the square shape requirement. The strongest lower bound for that case is 47.43 °C. Both bounds apply only to this discretized thermal model and these heat-transfer assumptions.
