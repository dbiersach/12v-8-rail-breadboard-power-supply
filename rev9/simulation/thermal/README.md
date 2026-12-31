# REV9 thermal calculations

Use the [four-heatsink model](four_heatsinks/README.md) and [front and rear maps](../../verification/thermal/REV9-four-heatsinks.pdf) for the specified board. At 19 V, ten simultaneous 500 mA loads and 25 °C ambient, the open-board model predicts a front peak of 43.6 °C. Actual airflow and bond resistance require measurement.

## Six copper layers

[board_model.py](board_model.py) solves steady heat balance on six 370 × 230 grids. The [KiCad copper plots](../../renders/layers.pdf), [drill and stack files](../../jlcpcb/19v-10rail-rev9-gerbers.zip), [placement coordinates](../../verification/placement-kicad.csv) and pad nets set the geometry. The model uses 70, 35, 35, 35, 35 and 70 µm copper and 0.1500, 0.4250, 0.1558, 0.4250 and 0.1500 mm dielectric gaps. Copper conductivity is 390 W/(m·K) and laminate conductivity is 0.30 W/(m·K) by assumption. At 50 µm raster resolution the solver counts continuous copper strips between adjacent cell centers. It approximates 736 via barrels with 20 µm plating and connects each inner layer when copper covers over 20% of the surrounding 0.5 mm square. It masks the four mounting holes. It omits heat flow through hardware, through-hole leads, edges and cables.

Heat enters the front copper through pad overlap, using pad 25 for U12 and pad 31 for U4 and U6. For eight SOT-23 converters a common node links the pads. Its assumed conductance scale uses the reciprocal of the 23.3 K/W junction-to-board figure in the [LMR51420 data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf). This is an approximate way to share lead heat. The model does not calculate junction temperatures or direct cooling of package bodies.

The electrical source terms in [measurements.csv](measurements.csv) come from the REV8 LTspice runs for [plugtyp.cir](plugtyp.cir) and [loss.cir](loss.cir). The first represents 19 V at the loaded jack. The second is a stress calculation without protective shutdown. Never reproduce that condition on hardware. Neither deck models new layout parasitics. See the [stack and verification requirements](../../verification/stackup.md).

## Sensitivity without heatsinks

The [bare board plots](../../verification/thermal/REV9-temperature-maps.pdf) and [balance table](balance.csv) use the case name guard for reduced air movement, with front and rear coefficients of 5 and 6 W/(m²·K). No enclosure is included. At 30 °C ambient, this case gives 56.7 °C on top and 52.8 °C underneath. With restricted cooling at 3 and 4 W/(m²·K), the estimates rise to 66.3 and 62.7 °C. The open-board case at 8 W/(m²·K) per face gives a 51.2 °C top peak before fitting the four sinks.

Grid spacing and package conduction influence the peak. At reduced airflow the nominal 0.5 mm model gives 56.7 °C. A 1 mm grid gives 58.2 °C. Using fractional copper area for lateral conductance gives 52.7 °C, and removing the SOT-23 lead connections gives 61.1 °C. Do not treat the difference between a modeled temperature and 45 °C as a guaranteed margin.

## Reproduce the maps

Use Python 3.12 with NumPy, SciPy, Pillow and ReportLab, plus Poppler's pdftoppm on PATH. The scripts resolve paths from their own folder. Run these commands in this directory with the REV9 tree intact.

    python board_model.py
    python board_model.py --cooling
    python board_model.py --input-sink
    python temperature_maps.py


Run [light_load.py](light_load.py) and [light_load_maps.py](light_load_maps.py) for the bare board at reduced load. Then run [four_heatsinks.py](four_heatsinks.py) and [bonded_maps.py](bonded_maps.py) for the open board. The thermal source grids use millimeters from the front lower left. The rear plots reverse the horizontal axis.
