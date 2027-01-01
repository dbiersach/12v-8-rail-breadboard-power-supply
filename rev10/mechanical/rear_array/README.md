# Rev 10 underside heatsinks

The [assembly model](rev10-rear-array.step) places 16 insulated pin-fin heatsinks under the converter end of the 185 mm Rev 10 board. The [placement table](locations.csv) gives both views of that board. Use the [365 mm protected assembly](../../engineering/protected/README.md) and its own [coordinates](../../engineering/protected/verification/mechanical.csv) for the routed protection circuits. The two boards have different rear origins and mounting patterns.

![Rev 10 underside with four rows of four pin-fin heatsinks](rev10-rear-array.png)

## How much the array helps

The [six-layer calculation](../../simulation/lm76003/rear_array.py) uses a 0.5 mm grid at 25 °C in open air. The [40 cases](../../simulation/lm76003/rear_array.csv) compare the same heat sources with different rear cooling. The table includes a 3.2 mA allowance for each precision current monitor, including its negative rail where applicable, and the added regulator losses. The model puts the new regulator heat at U35 and the monitor heat at the existing monitor sites. Each sink replaces the air film under its base with an assumed 60 °C/W path to room air.

| Load | No sinks, front peak | 8 sinks, front peak | 16 sinks, front peak | 16 sinks, rear peak |
|---|---:|---:|---:|---:|
| Idle | 52.2 °C | 48.3 °C | 46.8 °C | 39.3 °C |
| Ten nominal 500 mA loads | 60.0 °C | 53.8 °C | 51.4 °C | 43.4 °C |

The 16 sinks reduce the calculated full-load peak by 8.5 °C. With 30 to 100 °C/W per sink, the front peak ranges from 48.0 to 54.0 °C. Even the best case misses the 45 °C goal at full load. The hottest modeled sensor site reaches only 40.2 °C in the 60 °C/W case. A reading there can miss a hot spot on the board. The provisional 43 °C contact stop applies independently to accessible surfaces. The rear figure describes the PCB surface, not a fin temperature.

For the existing monitor circuit, the corresponding full-load result is 57.6 °C bare and 50.2 °C with 16 sinks. See the [power and copper assumptions](../../simulation/lm76003/README.md). The calculation omits mutual heating of the air between fins, guard restrictions, new switch and clamp dissipation, and bond variation. A downward-facing array needs a measured thermal resistance in its installed orientation. No case establishes a continuous rating.

## Supplier assembly requirements

- The supplier sources and installs HS1 through HS16, each within a 14 × 14 × 10 mm envelope. The [XSD1690-058 candidate](https://jlcpcb.com/partdetail/C286230) requires a dimensioned drawing and thermal qualification. The STEP solids illustrate the envelope and pin pattern. They are not vendor drawings.
- From the component side with J1 at left, measure from the lower left board corner. The centers are at x = 42, 64.5, 87 and 109.5 mm and y = 22, 44.5, 67 and 89.5 mm. The 22.5 mm pitch leaves 8.5 mm between bases. From below use the rear columns in the table. The supplier must keep the 16 bond sites free of legend ink, protruding solder, exposed metal and drill openings. Use planar filled and capped vias under intact mask.
- The supplier provides 16 electrically insulating thermal bonds, nominally 0.25 mm thick, and qualifies adhesion to the specified solder mask. [3M 8810](https://multimedia.3m.com/mws/media/122119O/3m-thermally-conductive-adhesive-transfer-tapes-8800-series.pdf) is a candidate. The supplier must verify isolation, retention after heat cycling and inverted shock, and clearance to leads and hardware. A loose aluminum sink can short the board. Require insulated secondary retention or a captive guard where necessary.
- The supplier delivers the complete guarded unit with mounting hardware, feet, spacers and fasteners installed. A 35 mm clear standoff leaves 24.75 mm below the fins before guard and tolerance allowances. The supplier must check this clearance, the air passages and all accessible temperatures on the final assembly. Keep the [bench restrictions](../../output/pdf/Rev10-Bench-Test-Guide.pdf) in force.

At the two-board quantity, 32 candidate sinks at $0.195 each cost $3.12 per board before losses. The catalog snapshot shows 855 available. Bond material, retention, placement, testing and any fixture charge need a supplier quote. No supplier has confirmed the assembly.

## Reproduce the assembly

Run `python array_assembly.py <path-to-kicad-cli.exe>` with KiCad 10 and Pillow. The script copies the board and libraries to `work`, relocates rear lettering, adds the 16 mechanical sites, refills copper and checks the schematic and layout before exporting STEP and the bottom view. KiCad excludes the sinks from electrical placement and pick-and-place files. The supplier needs the mechanical table as well. Run `rear_array.py` in the [thermal study](../../simulation/lm76003/) with its simulation inputs to reproduce the thermal table.
