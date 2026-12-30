# REV8 heat flow with four underside heatsinks

At 25 °C ambient and 500 mA on each of the ten outputs, the steady-state model estimates a **48.5 °C peak near U18**. The same model with no heatsinks predicts 54.0 °C near U5. The four bonds reduce the calculated peak by 5.5 °C. The model does not establish a 45 °C ceiling or a continuous rating.

[Both sides and load cases](../../../verification/thermal/REV8-four-heatsinks.pdf) · [Surface cells](../../../verification/thermal/surface-four-heatsinks.csv) · [Power balance and sensitivity](balance.csv) · [Bond drawing](../../../mechanical/REV8-bonding.pdf)

![REV8 front and underside at 25 °C with ten simultaneous 500 mA loads](../../../verification/thermal/bonded-plugtyp-25C.png)

The [placement study](placement.md) compares 11 alternative layouts. The coolest trial lowers the peak to 48.02 °C but raises the underside peak from 41.95 °C to 44.60 °C. Moving the same four heatsinks cannot reach 45 °C under the model assumptions.

## Assumed heat path

The [electrical terms](../measurements.csv) from [plugtyp.cir](../plugtyp.cir) give 3.739 W at 19 V at J1. The [four-layer calculation](../board_model.py) uses the actual copper and plated holes, a 0.5 mm grid and linear heat transfer to still air. The guarded front and rear coefficients are 5 and 6 W/(m²·K). The [assembly file](../../../mechanical/heatsink-positions.csv) gives four 14 mm square bases. HS3 and HS4 sit 6 mm toward the top edge from U18 and U17 so neither bond crosses printed text.

Each 28 × 28 cell patch replaces the rear air film with a total conductance of 1/60 W/K. This assumed 60 K/W includes the tape, interface and natural cooling of one sink. The [XSD drawing](https://datasheet.lcsc.com/datasheet/pdf/22497e17c59d832a190246c1e5161e64.pdf?productCode=C286230) gives geometry without a still-air thermal resistance. The [3M data sheet](https://multimedia.3m.com/mws/media/122119O/3m-thermally-conductive-adhesive-transfer-tape-88xx-series-tds.pdf?fn=78690099987.PDF) lists typical tape impedance of 5.8 °C·cm²/W. A full 1.96 cm² bond gives about 3 K/W under those test conditions. That contribution is already inside the assumed 60 K/W.

The model distributes local heat transfer uniformly across each patch. It omits lateral conduction in the heatsink, air recirculation, downward fin orientation effects, contact voids, long-term adhesion and guard geometry. The outputs describe PCB surfaces. They cannot predict individual fin or junction temperatures.

| Full-load scenario | Front peak at 25 °C | Front peak at 30 °C |
|---|---:|---:|
| No heatsinks, reference guard | 54.0 °C | 59.0 °C |
| 30 K/W per sink | 46.2 °C | 51.2 °C |
| 60 K/W per sink | 48.5 °C | 53.5 °C |
| 100 K/W per sink | 50.0 °C | 55.0 °C |
| 60 K/W with restricted ventilation (3 and 4 W/(m²·K)) | 53.4 °C | 58.4 °C |
| Extra loss, 60 K/W, shutdown omitted | 63.1 °C | 68.1 °C |

With 50 mA on each of ±15 V and ±3.3 V, [paired50.cir](../light_load/paired50.cir) gives 1.326 W of heat. The board peaks at 38.8 °C near R123 in a 25 °C room. The unused outputs remain enabled. The positive-only case gives 38.7 °C and idle gives 38.7 °C.

The [loss.cir](../loss.cir) sweep omits shutdown. Do not reproduce that condition on hardware. Even when U14 and U19 stay below trip, the PCB can exceed the 60 °C test stop. Confirm all four bonds, barriers and measured temperatures using [test guide pages 1, 25, 20, 21 and 24](../../../output/pdf/Rev8-Bench-Test-Guide.pdf). Keep the heatsinks isolated and inaccessible.

## Reproduce the calculation

Use the [parent study dependencies](../README.md) and saved electrical terms. Run these commands from `rev8/simulation/thermal/`.

    python four_heatsinks.py
    python bonded_maps.py

[four_heatsinks.py](../four_heatsinks.py) calls [board_model.py](../board_model.py) and saves the temperature rise grids in this folder. It checks coordinate transforms, source and surface heat balance and agreement with all five reference cases when the sinks are absent.

[bonded_maps.py](../bonded_maps.py) uses the drawing routines in [temperature_maps.py](../temperature_maps.py) to produce the [PDF](../../../verification/thermal/REV8-four-heatsinks.pdf) and three PNGs in `rev8/verification/thermal/`. The full-load images show [25 °C](../../../verification/thermal/bonded-plugtyp-25C.png) and [30 °C](../../../verification/thermal/bonded-plugtyp-30C.png) ambient. The [light-load image](../../../verification/thermal/bonded-paired50-25C.png) shows 50 mA on each of ±15 V and ±3.3 V at 25 °C ambient.

All temperature rises in the grids use the front lower left as the origin. The maps flip the underside left to right. For installation use the drawing's rear lower-left dimensions.
