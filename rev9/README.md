# Rev 9 ten-rail breadboard supply

**Engineering quotation only.** Send the [two-unit RFQ package](quotation/Rev9-turnkey-RFQ.zip) for engineering review. The outer archive includes the assembly files and supporting drawings. Only the inner [Gerber ZIP](jlcpcb/19v-10rail-rev9-gerbers.zip) goes in the PCB fabrication upload. See the [order checklist](quotation/order-checklist.md) before authorizing production.

**Engineering prototype. Keep it out of student use pending qualification.** Use one [Mean Well GST90A19-P1M](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF) per board, rated 19 V DC, 4.74 A, 90 W. Connect the native 5.5 × 2.5 mm center-positive plug to J1. Use a separate grounded US NEMA 5-15P to IEC C13 cord. Keep this adapter away from the 12 V Rev 5 supply. Never mate the Rev B tester directly.

The [six-layer stack](verification/stackup.md) uses epoxy-filled, copper-capped vias. The 185 × 115 mm board limits the main path to about 3.36 A through U12. The adapter rating gives source capacity. It does not change the board limits. The adapter can retry after overload, and the board can restart after cooling. Preserve protective earth.

![Rev 9 component side with the power jack at left and five output sockets at right](renders/rev9-3d-top.png)

Read the [socket guide](renders/socket-guide.pdf) with J1 on the left. J2 through J6 provide ±15 V, ±12 V, ±9 V, ±5 V and ±3.3 V from top to bottom. Each recessed female socket has positive pin 3 above ground pin 2 and negative pin 1 below. The five grounds share TP4. Each signed pin has a green ON light and red TRIP light in the same row. A green light cannot verify voltage at the experiment.

For a single 9 V battery circuit, J4.3 supplies +9 V and J4.2 carries the return. Leave J4.1 unused. The outer contacts span 18 V. Check the amplifier's total supply limit and input and output ranges.

Disconnect every source and verify discharge before wiring or moving SW2. A forward overload requests shutdown of all ten rails. SW3 releases the fault memory on reset. A thermal trip can clear automatically. The 25, 50, 100 and 500 mA settings are nominal per-rail targets. R55 is 5.36 kΩ, 1% (C25973). The [low-line study](verification/input-margin.md) predicts regulation at 500 mA on all ten rails. A continuous rating requires bench verification of protection, voltage and temperature with the specified adapter and actual standoffs.

## Fanless cooling for REV9

The [bonding drawing](mechanical/REV9-bonding.pdf) defines the final positions of all four [XSD1690-058 heatsinks](mechanical/heatsink-bonding.md). HS1 and HS2 sit behind U12 and U5. HS3 and HS4 sit 6 mm toward the top edge from U18 and U17 to clear the back legend. JLCPCB must confirm that it can supply the 3M 8810 insulating tape and bond and inspect all four heatsinks after soldering. The [installation list](mechanical/integration-bom.csv) covers this work separately from the 413 soldered parts.

![REV9 underside with four bonded heatsinks](renders/rev9-underside-angle-heatsinks.png)

At 25 °C ambient with 19 V at J1, the [open-board model](simulation/thermal/four_heatsinks/README.md) predicts 43.6 °C near U18 at 500 mA on all ten rails and 35.6 °C near R123 at 50 mA on ±15 V and ±3.3 V. At 30 °C ambient full load reaches 48.6 °C. With weaker heat transfer the 25 °C full-load estimate rises to 46.8 °C. The [placement comparison](simulation/thermal/four_heatsinks/placement.md) uses that weaker cooling assumption. The model does not establish a 45 °C limit.

Use four [35 mm M3 standoffs](mechanical/open-board.md) in the 3.5 mm corner holes on each board. The 10.25 mm heatsink stack leaves 24.75 mm nominal clearance. Verify at least 20 mm below all fins. The supplier inspects the bonds and records results on page 25 before applying power.

Both faces are exposed. Keep hands, loose metal and leads clear of the PCB and fins during operation. The 60 °C trip cannot prevent a contact burn. Apply page 24 of the [test guide](output/pdf/Rev9-Bench-Test-Guide.pdf) before classroom use.

## Electrical studies and project files

The electrical studies use the REV8 circuit and saved LTspice results. They exclude the parasitics of the six-layer board. The [J6.1 study](simulation/ltspice/asymmetry/README.md) covers the -3.3 V rail when only one polarity carries a load. R122 (39 Ω) and R123 (180 Ω) also draw 15.4 mA at idle. Both are 0.1% parts rated at ±25 ppm/°C. R122 uses Vishay TNPW060339R0BEEA (C4311743) and R123 uses Yageo RT0603BRD07180RL (C705730). The [marking at J1](renders/j1-adapter.png) gives the required adapter rating of 19 V DC, 4.74 A.

The six 15 µH positions use [Sunlord MWSA1004S-150MT](verification/inductor-review.md), JLCPCB C151872. L1, L4, L9 and L10 use 10 µH MWSA1004S-100MT (C408487). L7 uses a separate 10 µH MWSA1205S-100MT input choke (C408516). Check all three reel IDs against the placement list.

| Topic | Rev 9 files |
|---|---|
| Operation and safety | [Theory PDF](manual/Theory-of-Operation.pdf) and [text](manual/Theory-of-Operation.md) |
| Underside assembly | [Bonding drawing](mechanical/REV9-bonding.pdf), [positions](mechanical/heatsink-positions.csv), [assembled STEP](mechanical/REV9-four-heatsinks.step) and [rear view](renders/rev9-underside-heatsinks.png) |
| Two-dimensional temperature maps | [All four-heatsink cases (PDF)](verification/thermal/REV9-four-heatsinks.pdf), full load at [25 °C](verification/thermal/bonded-plugtyp-25C.png) and [30 °C](verification/thermal/bonded-plugtyp-30C.png), [50 mA loads](verification/thermal/bonded-paired50-25C.png) and [bare board comparisons](simulation/thermal/README.md) |
| Python thermal model | [Run instructions](simulation/thermal/four_heatsinks/README.md#reproduce-the-calculation), [calculate temperatures](simulation/thermal/four_heatsinks.py), [draw color maps](simulation/thermal/bonded_maps.py) and [check surface peaks](verification/thermal/surface-four-heatsinks.csv) |
| Testing | [Fillable guide](output/pdf/Rev9-Bench-Test-Guide.pdf), [text](output/pdf/Rev9-Bench-Test-Guide.md), [probe map](renders/probe-map.pdf) and [channel table](verification/channels.csv) |
| KiCad 10 | [Project](kicad/19v-10rail-rev9.kicad_pro), [schematic PDF](19v-10rail-rev9-schematic.pdf), [board](kicad/19v-10rail-rev9.kicad_pcb), [PCB STEP before bonding](19v-10rail-rev9-board.step) and [layers](renders/layers.pdf) |
| Engineering | [Simulation assumptions and results](simulation/ltspice/README.md), [design checks](verification/release-checks.txt) and [assembly locator](renders/assembly-locator.pdf) |
| Complete assembly | [JLCPCB requirements](jlcpcb/README.md), [installation list](mechanical/integration-bom.csv) and [cost for two](verification/cost-review.md) and [JLCPCB stock coverage](verification/stock-review.md) |
| Pricing only | [Quotation request](quotation/Rev9-turnkey-RFQ.md) and [supplier package](quotation/Rev9-turnkey-RFQ.zip) |

Keep the local symbol library, Rail6 footprints, models and library tables with the project. Install the KiCad 10 standard footprints and 3D packages. Use a separate test record for each unit. JLCPCB must confirm all four bonds and return pages 1, 2, 25 and one bench-source page 3 per board. The order excludes enclosures, mounting hardware, adapters, cords and jumpers. The owner installs the standoffs and performs advanced tests, including the separate adapter checks on page 22.
