# Rev 10 temperature switch placement

Keep U14, U15, U16 and U19 in their fitted locations. Moving the four switches improves the hottest reading by 1.03 °C in the full-load case that avoids existing traces and vias. Even the less restrictive search improves it by only 1.54 °C. Moving the sensors cannot cool the board.

![Fitted and candidate sensor centers on the front surface of Rev 10](sensor_positions.png)

## Effects of placement and airflow

The table shows the hottest of the four sensor pad averages. The model uses the [16 installed heatsink positions](../../../mechanical/heatsink-positions.csv), the BIAS allowance for U4 and U6 and the [six-layer thermal assumptions](../../lm76003/README.md). The two placement searches compare the same solved field.

| Case | Front peak | Fitted sensors | Avoid tracks and vias | Permit rerouting |
|---|---:|---:|---:|---:|
| Ten 500 mA loads, open air at 25 °C | 49.13 °C | 36.32 °C | 37.34 °C | 37.86 °C |
| Ten 500 mA loads, guard assumptions at 30 °C | 59.81 °C | 47.20 °C | 48.21 °C | 48.72 °C |
| Higher loss, guard assumptions at 30 °C | 66.65 °C | 55.49 °C | 57.07 °C | 57.99 °C |
| Extra 0.5 W at U4, guard assumptions at 30 °C | 72.76 °C | 47.97 °C | 48.97 °C | 50.49 °C |

See [all steady cases](readings.csv) and [extra localized heating](local_heat.csv). The extra 0.5 W represents a sensitivity test at one converter at a time, not an observed fault. The nominal 60 °C [TMP302A](https://www.ti.com/lit/ds/symlink/tmp302.pdf) setting does not establish a safe contact temperature. The [supplier test guide](../../../output/pdf/Rev10-Bench-Test-Guide.pdf#page=24) applies its own stop conditions to accessible surfaces, including measurement uncertainty.

## How the search works

[The location table](locations.csv) gives millimeters from the bottom left as viewed from the component side. The search translates all six lands and the corresponding bypass capacitor in four orientations on a 0.25 mm grid within 10 mm of U12, U6, U4 and U5 respectively. The alternatives place the capacitor 2.7 mm from the switch center. Each switch can stay in its fitted position.

Both searches exclude other component courtyard boxes plus 0.05 mm and keep 1 mm from the board edge. The stricter search also excludes front tracks and via bounding boxes plus 0.2 mm. The two searches include overlapping sets of candidates. The score is the average pad temperature across ten load and loss combinations and three heat transfer assumptions, weighted equally. The solver also checks that the fitted locations reproduce the [installed array table](../../lm76003/installed_sinks.csv) within 0.002 °C.

These are sampling positions on the existing copper. The calculation omits any copper changes caused by routing, sensor response time, changes to local dissipation, guard surface temperatures and die temperatures. The search does not establish that a candidate can be routed. A sensor can read cooler than a nearby exposed pad. The candidate locations do not warrant moving the ENABLE and THERM_BIAS connections.

## Reproduction

Use KiCad 10's Python interpreter for [obstacles.py](obstacles.py). With the [LM76003 loss logs](../../lm76003/README.md) available, run [fields.py](fields.py), [compare_sites.py](compare_sites.py), [local_heat.py](local_heat.py) and [plot_fields.py](plot_fields.py) in that order. The calculation uses the existing NumPy, SciPy, Pillow, Poppler and Matplotlib tools. The 0.5 mm grid uses the fitted copper, drill locations and pad geometry. Each energy balance must close within 0.0000001 W. The heat sources come from existing LTspice power results. The spatial calculation uses a steady finite-volume solver.
