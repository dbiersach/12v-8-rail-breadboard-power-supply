# Rev 10 ten-rail breadboard supply

**Engineering quotation only.** Use the [two-unit RFQ package](quotation/Rev10-turnkey-RFQ.zip) for engineering review. The outer archive includes the assembly files and supporting drawings. Only the inner [Gerber ZIP](../../rev10/jlcpcb/19v-10rail-rev10-gerbers.zip) goes in the PCB fabrication upload. See the [order checklist](quotation/order-checklist.md) before authorizing production.

**Engineering prototype. Keep it out of student use pending qualification.** Use one [Mean Well GST90A19-P1M](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF) per board, rated 19 V DC, 4.74 A, 90 W. Connect the native 5.5 × 2.5 mm center-positive plug to J1. Use a separate grounded US NEMA 5-15P to IEC C13 cord. Keep this adapter away from the 12 V Rev 5 supply. The Rev 5 supply’s Rev B tester has a different connector layout.

The [six-layer stack](../../rev10/verification/stackup.md) uses epoxy-filled, copper-capped vias. The 185 × 115 mm board limits the main path to about 3.36 A through U12. The adapter rating gives source capacity. It does not change the board limits. The adapter can retry after overload, and the board can restart after cooling. Preserve protective earth.

![Rev 10 component side with the power jack at left and five output sockets at right](../../rev10/renders/rev10-3d-top.png)

Read the [socket guide](../../rev10/renders/socket-guide.pdf) with J1 on the left. J2 through J6 provide ±15 V, ±12 V, ±9 V, ±5 V and ±3.3 V from top to bottom. Each recessed female socket has positive pin 3 above ground pin 2 and negative pin 1 below. The five grounds share TP4. Each signed pin has a green ON light and red TRIP light in the same row. A green light cannot verify voltage at the experiment.

For a single 9 V battery circuit, J4.3 supplies +9 V and J4.2 carries the return. Leave J4.1 unused. The outer contacts span 18 V. Check the amplifier's total supply limit and input and output ranges.

Disconnect every source and verify discharge before wiring or moving SW2. Never connect a second supply to an output, because it can overvoltage the 19 V bus. A forward overload requests shutdown of all ten rails. A capacitor on an output can also trip the supply at turn-on. SW3 releases the fault memory on reset. A thermal trip can clear automatically. The 25, 50, 100 and 500 mA settings are nominal per-rail targets. R55 is 5.36 kΩ, 1% (C25973). The [low-line study](verification/input-margin.md) predicts regulation at 500 mA on all ten rails when the loads arrive after startup. Keep each rail at or below 400 mA when all ten start together, until page 27 of the test guide confirms a limit. A continuous rating requires bench verification of protection, voltage and temperature with the specified adapter and actual standoffs.

## Fanless cooling for REV10

The open board uses the six copper layers and natural convection. Leave the underside clear of added hardware except at the four mounting holes.

![REV10 underside with J1 on the right](../../rev10/renders/rev10-3d-bottom.png)

At 25 °C ambient, 19 V at J1 and ten simultaneous 500 mA loads, the [U4 and U6 loss estimate](simulation/thermal/converter_loss/README.md) puts the top peak at 51.5 to 55.8 °C and the rear at 45.8 to 48.4 °C. Reduced cooling raises the top peak to as much as 62.3 °C. With no load, U4 reaches an estimated 44.9 to 49.4 °C, above the 43 °C contact stop in the test guide. The [model with 97.5 mW of fixed loss per converter](../../rev10/simulation/thermal/README.md) gives 46.2 °C at full load. Measure U4 and U6 first and set load limits from measurements before student use.

Use four [35 mm M3 standoffs](../../rev10/mechanical/open-board.md) per board. Keep the bench nonconductive and the space under the board open. Leave the corner holes free for mounting.

Both faces are exposed. Keep hands, loose metal and unused leads away from both faces during operation. The 60 °C trip cannot prevent a contact burn. Apply page 24 of the [test guide](output/pdf/Rev10-Bench-Test-Guide.pdf) before classroom use.

## Electrical studies and project files

The electrical studies use the REV8 circuit and saved LTspice results. They exclude the parasitics of the six-layer board. The [J6.1 study](../../rev10/simulation/ltspice/asymmetry/README.md) covers the -3.3 V rail when only one polarity carries a load. R122 (39 Ω) and R123 (180 Ω) also draw 15.4 mA at idle. Both are 0.1% parts rated at ±25 ppm/°C. R122 uses Vishay TNPW060339R0BEEA (C4311743) and R123 uses Yageo RT0603BRD07180RL (C705730). The [marking at J1](../../rev10/renders/j1-adapter.png) gives the required adapter rating of 19 V DC, 4.74 A.

The six 15 µH positions use [Sunlord MWSA1004S-150MT](../../rev10/verification/inductor-review.md), JLCPCB C151872. L1, L4, L9 and L10 use 10 µH MWSA1004S-100MT (C408487). L7 uses a separate 10 µH MWSA1205S-100MT input choke (C408516). Check all three reel IDs against the placement list.

| Topic | Rev 10 files |
|---|---|
| Operation and safety | [Theory PDF](manual/Theory-of-Operation.pdf) and [text](manual/Theory-of-Operation.md) |
| Open-board mounting | [Standoffs and clearance](../../rev10/mechanical/open-board.md) and [underside view](../../rev10/renders/rev10-3d-bottom.png) |
| Two-dimensional temperature maps | [25 °C with TI losses at U4 and U6](verification/thermal/converter-loss-25C.png). With the shared 97.5 mW loss: [full load](../../rev10/verification/thermal/REV10-temperature-maps.pdf), [25 °C](../../rev10/verification/thermal/plugtyp-25C.png), [reduced airflow](../../rev10/verification/thermal/reduced-25C.png) and [50 mA cases](../../rev10/verification/thermal/REV10-50mA-maps.pdf) |
| Python thermal model | [Instructions](../../rev10/simulation/thermal/README.md), [solver](../../rev10/simulation/thermal/board_model.py), [color maps](../../rev10/simulation/thermal/temperature_maps.py) and [surface peaks](../../rev10/verification/thermal/surface-temperatures.csv) |
| Testing | [Fillable guide](output/pdf/Rev10-Bench-Test-Guide.pdf), [text](output/pdf/Rev10-Bench-Test-Guide.md), [probe map](../../rev10/renders/probe-map.pdf) and [channel table](../../rev10/verification/channels.csv) |
| KiCad 10 | [Project](../../rev10/kicad/19v-10rail-rev10.kicad_pro), [schematic PDF](../../rev10/19v-10rail-rev10-schematic.pdf), [board](../../rev10/kicad/19v-10rail-rev10.kicad_pcb), [Board STEP](../../rev10/19v-10rail-rev10-board.step) and [layers](../../rev10/renders/layers.pdf) |
| Engineering | [Simulation assumptions and results](../../rev10/simulation/ltspice/README.md), [design checks](../../rev10/verification/release-checks.txt), [document verification](verification/document-verification.md) and [assembly locator](../../rev10/renders/assembly-locator.pdf) |
| Complete assembly | [JLCPCB requirements](../../rev10/jlcpcb/README.md), [installation list](../../rev10/mechanical/integration-bom.csv) and [cost for two](../../rev10/verification/cost-review.md) and [JLCPCB stock coverage](../../rev10/verification/stock-review.md) |
| Pricing only | [Quotation request](../../rev10/quotation/Rev10-turnkey-RFQ.md) and [supplier package](quotation/Rev10-turnkey-RFQ.zip) |

Keep the local symbol library, Rail6 footprints, models and library tables with the project. Install the KiCad 10 standard footprints and 3D packages. Use a separate test record for each unit. JLCPCB must check the underside and return pages 1, 2, 25 and one bench-source page 3 per board. The order excludes enclosures, mounting hardware, adapters, cords and jumpers. The owner installs the standoffs and performs advanced tests, including the separate adapter checks on page 22.
