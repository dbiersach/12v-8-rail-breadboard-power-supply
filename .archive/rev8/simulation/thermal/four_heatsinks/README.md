# REV8 heat flow with four underside heatsinks

At 25 °C ambient with all ten outputs supplying 500 mA, the open-board model estimates **45.3 °C near U18** and 38.7 °C on the underside near U12. Without heatsinks the same open-air assumptions give 48.3 °C near U5. The model does not establish a 45 °C ceiling or a continuous rating.

[Both sides and load cases](../../../verification/thermal/REV8-four-heatsinks.pdf) · [Surface cells](../../../verification/thermal/surface-four-heatsinks.csv) · [Power balance and sensitivity](open_board/balance.csv) · [Bond drawing](../../../mechanical/REV8-bonding.pdf)

![REV8 front and underside at 25 °C with ten simultaneous 500 mA loads](../../../verification/thermal/bonded-plugtyp-25C.png)

Use [35 mm M3 standoffs](../../../mechanical/open-board.md). Maintain 20 mm free below every fin. The model assumes open surfaces with 8 W/(m²·K) effective heat transfer on each face. This matches the [bare-board open scenario](../balance.csv). It does not compute airflow from the standoff dimensions. The [placement study](placement.md) uses 5 and 6 W/(m²·K) for comparison. At those lower rates the same layout reaches 48.5 °C.

## Assumed heat path

The [electrical terms](../measurements.csv) from [plugtyp.cir](../plugtyp.cir) give 3.739 W at 19 V at J1. The [four-layer calculation](../board_model.py) uses the actual copper and plated holes, a 0.5 mm grid and linear heat transfer to still air. The [assembly file](../../../mechanical/heatsink-positions.csv) gives four 14 mm square bases. HS3 and HS4 sit 6 mm toward the top edge from U18 and U17 so neither bond crosses printed text.

Each 28 × 28 cell patch replaces the rear air film with a total conductance of 1/60 W/K. This assumed 60 K/W includes the tape, interface and natural cooling of one sink. The [XSD drawing](https://datasheet.lcsc.com/datasheet/pdf/22497e17c59d832a190246c1e5161e64.pdf?productCode=C286230) gives geometry without a still-air thermal resistance. The [3M data sheet](https://multimedia.3m.com/mws/media/122119O/3m-thermally-conductive-adhesive-transfer-tape-88xx-series-tds.pdf?fn=78690099987.PDF) lists typical tape impedance of 5.8 °C·cm²/W. A full 1.96 cm² bond gives about 3 K/W under those test conditions. That contribution is already inside the assumed 60 K/W.

The model distributes local heat transfer uniformly across each patch. It omits lateral conduction in the heatsink, air recirculation, downward fin orientation effects, contact voids, long-term adhesion and tabletop effects. The outputs describe PCB surfaces. They cannot predict individual fin or junction temperatures.

| Full-load scenario | Front peak at 25 °C | Front peak at 30 °C |
|---|---:|---:|
| Open board without sinks | 48.3 °C | 53.3 °C |
| 30 K/W per sink | 43.7 °C | 48.7 °C |
| 60 K/W per sink | 45.3 °C | 50.3 °C |
| 100 K/W per sink | 46.1 °C | 51.1 °C |
| 60 K/W with weaker heat transfer (5 and 6 W/(m²·K)) | 48.5 °C | 53.5 °C |
| Extra loss, 60 K/W, shutdown omitted | 58.2 °C | 63.2 °C |

With 50 mA on each of ±15 V and ±3.3 V, [paired50.cir](../light_load/paired50.cir) gives 1.326 W of heat. The board peaks at 37.5 °C near R123 in a 25 °C room. The unused outputs remain enabled. The positive-only case gives 37.4 °C and idle gives 37.4 °C.

The [loss.cir](../loss.cir) sweep omits shutdown. Do not reproduce that condition on hardware. Even when U14 and U19 stay below trip, the PCB can exceed the 60 °C test stop. Confirm all four bonds, standoff clearances and measured temperatures using [test guide pages 1, 25, 20, 21 and 24](../../../output/pdf/Rev8-Bench-Test-Guide.pdf). Keep clear of exposed parts and fins.

## Reproduce the calculation

Use the [parent study dependencies](../README.md) and saved electrical terms. Run these commands from `rev8/simulation/thermal/`.

    python four_heatsinks.py
    python bonded_maps.py

[four_heatsinks.py](../four_heatsinks.py) calls [board_model.py](../board_model.py) and saves the temperature rise grids in [open_board](open_board/). Run it with `--reference` to reproduce the 5/6 W/(m²·K) grids in the parent study folder for the placement comparison. It checks coordinate transforms, source and surface heat balance and agreement with all five reference cases when the sinks are absent.

[bonded_maps.py](../bonded_maps.py) uses the drawing routines in [temperature_maps.py](../temperature_maps.py) to produce the [PDF](../../../verification/thermal/REV8-four-heatsinks.pdf) and three PNGs in `rev8/verification/thermal/`. The full-load images show [25 °C](../../../verification/thermal/bonded-plugtyp-25C.png) and [30 °C](../../../verification/thermal/bonded-plugtyp-30C.png) ambient. The [light-load image](../../../verification/thermal/bonded-paired50-25C.png) shows 50 mA on each of ±15 V and ±3.3 V at 25 °C ambient.

All temperature rises in the grids use the front lower left as the origin. The maps flip the underside left to right. For installation use the drawing's rear lower-left dimensions.
