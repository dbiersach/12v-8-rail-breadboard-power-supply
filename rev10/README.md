# Rev 10 ten-rail breadboard supply

**Hold the build and supplier request.** The [U4 and U6 study](simulation/lm76003/README.md) predicts excessive surface temperatures. The [two-unit RFQ package](quotation/Rev10-turnkey-RFQ.zip) covers board assembly and a limited factory test. It excludes required hardware and qualification. Resolve cooling and the [supplier scope](quotation/order-checklist.md) before requesting a complete quote.

**Engineering prototype. Keep it out of student use pending qualification.** Use one [Mean Well GST90A19-P1M](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF) per board, rated 19 V DC, 4.74 A, 90 W. Connect the native 5.5 × 2.5 mm center-positive plug to J1. Use a separate grounded US NEMA 5-15P to IEC C13 cord. Keep this adapter away from the 12 V Rev 5 supply. The Rev 5 supply’s Rev B tester has a different connector layout.

The [six-layer stack](verification/stackup.md) uses epoxy-filled, copper-capped vias. The 185 × 115 mm board limits the main path to about 3.36 A through U12. The adapter rating gives source capacity. It does not change the board limits. The adapter can retry after overload, and the board can restart after cooling. Preserve protective earth.

![Rev 10 component side with the power jack at left and five output sockets at right](renders/rev10-3d-top.png)

Read the [socket guide](renders/socket-guide.pdf) with J1 on the left. J2 through J6 provide ±15 V, ±12 V, ±9 V, ±5 V and ±3.3 V from top to bottom. Each recessed female socket has positive pin 3 above ground pin 2 and negative pin 1 below. The five grounds share TP4. Each signed pin has a green ON light and red TRIP light in the same row. A green light cannot verify voltage at the experiment.

For a single 9 V battery circuit, J4.3 supplies +9 V and J4.2 carries the return. Leave J4.1 unused. The outer contacts span 18 V. Check the amplifier's total supply limit and input and output ranges.

Disconnect every source and verify discharge before wiring or moving SW2. A forward overload requests shutdown of all ten rails. SW3 releases the fault memory on reset. A thermal trip can clear automatically. The 25, 50, 100 and 500 mA settings are nominal per-rail targets. R55 is 5.36 kΩ, 1% (C25973). The [low-line study](verification/input-margin.md) predicts regulation at 500 mA on all ten rails. A continuous rating requires bench verification of protection, voltage and temperature with the specified adapter and actual standoffs.

## Fanless cooling for REV10

The open board uses the six copper layers and natural convection. Leave the underside clear of added hardware except at the four mounting holes.

![REV10 underside with J1 on the right](renders/rev10-3d-bottom.png)

At 25 °C ambient and ten simultaneous 500 mA loads, the [LM76003 study](simulation/lm76003/README.md) predicts 53.8 °C near U4 using the efficiency curves and 58.2 °C with the BIAS adjustment. Corresponding idle estimates are 45.7 and 50.1 °C. The [guide and reference maps](simulation/thermal/README.md) use the shared 97.5 mW fixed loss and give 46.2 °C at full load. Use the separate loss study for cooling decisions. None of the modeled heatsink arrangements meets the 45 °C full-load target in either curve case.

The supplier must install the [35 mm M3 standoffs](mechanical/open-board.md), verify clearance and qualify the final cooling arrangement on a nonconductive surface.

Both faces are exposed. Keep hands, loose metal and unused leads away from both faces during operation. The 60 °C trip cannot prevent a contact burn. Apply page 24 of the [test guide](output/pdf/Rev10-Bench-Test-Guide.pdf) before classroom use.

## Electrical studies and project files

The electrical studies use the REV8 circuit and saved LTspice results. They exclude the parasitics of the six-layer board. The [J6.1 study](simulation/ltspice/asymmetry/README.md) covers the -3.3 V rail when only one polarity carries a load. R122 (39 Ω) and R123 (180 Ω) also draw 15.4 mA at idle. Both are 0.1% parts rated at ±25 ppm/°C. R122 uses Vishay TNPW060339R0BEEA (C4311743) and R123 uses Yageo RT0603BRD07180RL (C705730). The [marking at J1](renders/j1-adapter.png) gives the required adapter rating of 19 V DC, 4.74 A.

The six 15 µH positions use [Sunlord MWSA1004S-150MT](verification/inductor-review.md), JLCPCB C151872. L1, L4, L9 and L10 use 10 µH MWSA1004S-100MT (C408487). L7 uses a separate 10 µH MWSA1205S-100MT input choke (C408516). Check all three reel IDs against the placement list.

| Topic | Rev 10 files |
|---|---|
| Operation and safety | [Theory PDF](manual/Theory-of-Operation.pdf) and [text](manual/Theory-of-Operation.md) |
| Open-board mounting | [Standoffs and clearance](mechanical/open-board.md) and [underside view](renders/rev10-3d-bottom.png) |
| Two-dimensional temperature maps | [Full load](verification/thermal/REV10-temperature-maps.pdf), [25 °C](verification/thermal/plugtyp-25C.png), [reduced airflow](verification/thermal/reduced-25C.png) and [50 mA cases](verification/thermal/REV10-50mA-maps.pdf) |
| Python thermal model | [Instructions](simulation/thermal/README.md), [solver](simulation/thermal/board_model.py), [color maps](simulation/thermal/temperature_maps.py) and [surface peaks](verification/thermal/surface-temperatures.csv) |
| Testing | [Fillable guide](output/pdf/Rev10-Bench-Test-Guide.pdf), [text](output/pdf/Rev10-Bench-Test-Guide.md), [probe map](renders/probe-map.pdf) and [channel table](verification/channels.csv) |
| KiCad 10 | [Project](kicad/19v-10rail-rev10.kicad_pro), [schematic PDF](19v-10rail-rev10-schematic.pdf), [board](kicad/19v-10rail-rev10.kicad_pcb), [Board STEP](19v-10rail-rev10-board.step) and [layers](renders/layers.pdf) |
| Engineering | [Simulation assumptions and results](simulation/ltspice/README.md), [design checks](verification/release-checks.txt) and [assembly locator](renders/assembly-locator.pdf) |
| Complete assembly | [JLCPCB requirements](jlcpcb/README.md), [installation list](mechanical/integration-bom.csv) and [cost for two](verification/cost-review.md) and [JLCPCB stock coverage](verification/stock-review.md) |
| Pricing only | [Quotation request](quotation/Rev10-turnkey-RFQ.md) and [supplier package](quotation/Rev10-turnkey-RFQ.zip) |

Keep the local symbol library, Rail6 footprints, models and library tables with the project. Install the KiCad 10 standard footprints and 3D packages. Use a separate test record for each unit. JLCPCB must check the underside and return pages 1, 2, 25 and one bench-source page 3 per board. The order excludes enclosures, mounting hardware, adapters, cords and jumpers. A supplier must quote and deliver the missing items, install the hardware and complete the advanced tests, including the separate adapter checks on page 22. Any owner assignments in the board-only package or test forms require reassignment before release.
