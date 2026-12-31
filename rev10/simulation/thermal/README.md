# REV10 open-board thermal model

For cooling decisions, use the [Rev 10 U4 and U6 loss study](../lm76003/README.md). The reference results here use 97.5 mW of fixed loss for each converter. The separate study uses TI efficiency curves for the two LM76003RNPR stages.

At 19 V at J1 and 25 °C ambient, ten simultaneous 500 mA loads give an estimated 45.8 °C peak near U5 and 41.8 °C on the rear near U12. The [full-load maps](../../verification/thermal/REV10-temperature-maps.pdf) show PCB surfaces, with the rear mirrored. The [switch readings](../../verification/thermal/surface-temperatures.csv) are average pad temperatures. A thermal switch senses its die and cannot measure the hottest cell. The board exceeds the 45 °C target in the nominal calculation.

## Six copper layers

[board_model.py](board_model.py) solves steady heat balance on six 370 × 230 grids. The [KiCad copper plots](../../renders/layers.pdf), [drill and stack files](../../jlcpcb/19v-10rail-rev10-gerbers.zip), [placement coordinates](../../verification/placement-kicad.csv) and pad nets set the geometry. The model uses 70, 35, 35, 35, 35 and 70 µm copper and 0.1500, 0.4250, 0.1558, 0.4250 and 0.1500 mm dielectric gaps. Copper conductivity is 390 W/(m·K) and laminate conductivity is 0.30 W/(m·K) by assumption. At 50 µm raster resolution the solver counts continuous copper strips between adjacent cell centers. It approximates 738 via barrels with 20 µm plating and connects each inner layer when copper covers over 20% of the surrounding 0.5 mm square. It masks the four mounting holes. It omits heat flow through hardware, through-hole leads, edges and cables.

Heat enters the front copper through pad overlap, using pad 25 for U12 and pad 31 for U4 and U6. For eight SOT-23 converters a common node links the pads. Its assumed conductance scale uses the reciprocal of the 23.3 K/W junction-to-board figure in the [LMR51420 data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf). This is an approximate way to share lead heat. The model does not calculate junction temperatures or direct cooling of package bodies.

The electrical source terms in [measurements.csv](measurements.csv) come from the Rev 10 LTspice runs for [plugtyp.cir](plugtyp.cir) and [loss.cir](loss.cir). The first represents 19 V at the loaded jack. The second is a stress calculation without protective shutdown. Never reproduce that condition on hardware. Neither deck models new layout parasitics. See the [stack and verification requirements](../../verification/stackup.md).

## Airflow and load sensitivity

The model assumes natural convection and radiation through effective surface coefficients. The open case uses 8 W/(m²·K) on each face, without a fan, enclosure, heat spreader plate or heatsinks. No measurement relates those coefficients to standoff height. Leave the air space open and verify the actual assembly.

| J1 at 19 V, 25 °C air | Front / rear coefficients in W/(m²·K) | Front peak | Rear peak |
|---|---|---:|---:|
| Ten rails at 500 mA | 8 / 8 | 45.8 °C | 41.8 °C |
| Reduced heat transfer | 5 / 6 | 51.1 °C | 47.3 °C |
| Restricted heat transfer | 3 / 4 | 60.3 °C | 56.8 °C |
| ±15 V and ±3.3 V at 50 mA each | 8 / 8 | 36.2 °C | 30.8 °C |

The [balance table](balance.csv) gives temperature rise above ambient in kelvin. At 25 °C, 20.802 K of rise gives 45.802 °C. The front releases 1.822 W and the rear 1.780 W. Add 5 °C at 30 °C ambient with fixed heat transfer and loss.

The restricted case omits shutdown. Never reproduce that stress case on hardware. The grid, copper spreading and package sensitivity cases are in the same table. Apply the [bench guide](../../output/pdf/Rev10-Bench-Test-Guide.pdf) for stop conditions and qualification.

## Reproduce the maps

Use Python 3.12 with NumPy, SciPy, Pillow, ReportLab, the Windows Calibri fonts and Poppler's pdftoppm on PATH. In this directory run the following commands with the REV10 tree intact.

    python board_model.py
    python temperature_maps.py
    python light_load.py
    python light_load_maps.py

The scripts read the saved electrical inputs. They check the residual and heat balance for each solution. The [light-load calculation](light_load/README.md) includes idle loss sensitivity. Coordinates start at the lower left looking at the component side. The rear view places J1 on the right. The [reduced airflow map](../../verification/thermal/reduced-25C.png) uses the same electrical load as the [nominal map](../../verification/thermal/plugtyp-25C.png).
