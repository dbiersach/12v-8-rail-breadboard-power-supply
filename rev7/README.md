# Rev 7 adjustable protection prototype

Use the [fillable Rev 7 bench test guide](output/pdf/Rev7-Bench-Test-Guide.pdf) to record probe readings, current trips and manual reset checks for each supply.

**Engineering hold.** This 185 × 115 mm, four-layer supply takes 19 V DC, 3.42 A through J1 (5.5 × 2.5 mm, center positive). The board uses natural airflow and copper spreading. The target of 500 mA from every rail at once below 60 °C requires bench qualification. At higher losses the hottest sensor location reaches an estimated 54.6 °C and the board hot spot reaches 57.3 °C. Any sensor can shut down the bus at a nominal 60 °C. The supply can restart automatically once all tripped sensors cool to about 50 °C.

![Component side of the compact Rev 7 supply](renders/rev7-3d-top.png)

SW2 selects a nominal load of 25, 50, 100 or 500 mA per rail. A forward overload shuts down all eight converters. LED10 through LED17 identify the affected rails. SW3 resets the latches on release. A power interruption can clear the memory and a thermal trip can restart automatically. Disconnect all sources and verify discharge before moving SW2 or wiring. Never mate the Rev B tester directly.

| Item | Files |
|---|---|
| Operation, limitations and safety | [Manual](manual/Theory-of-Operation.md) and [PDF](manual/Theory-of-Operation.pdf) |
| KiCad 10 | [Project](kicad/19v-8rail-rev7.kicad_pro), [schematic PDF](19v-8rail-rev7-schematic.pdf), [board](kicad/19v-8rail-rev7.kicad_pcb), [mechanical model](19v-8rail-rev7-board.step) |
| Electrical and thermal assumptions | [LTspice studies](simulation/ltspice/README.md) |
| Fabrication and integration | [JLCPCB files](jlcpcb/README.md), [mechanical parts](mechanical/integration-bom.csv), [factory and bench tests](verification/supplier-test-record.pdf) |
| Pricing only | [Quotation request](quotation/Rev7-turnkey-RFQ.pdf) and [complete supplier package](quotation/Rev7-turnkey-RFQ.zip) |

Use the [test point map](renders/probe-map.pdf) with the [pad coordinates](verification/probe-pads.csv). TP7 through TP14 reach the eight reservoirs. TP15 through TP22 reach the corresponding socket nets. The [cost review](verification/cost-review.md) covers the complete electronic BOM and first-build allowances.

Open the project with the KiCad 10 standard libraries and 3D packages installed. Keep the project library tables, local Rail6 footprints and models together. Use the [design checks](verification/release-checks.txt) and [placement export](verification/placement-kicad.csv) with the [layer views](renders/copper-layers.pdf). Inspect the supplier preview before any manufacturing approval. U20 through U27 use the [INA214CIDCKR](https://jlcpcb.com/partdetail/C2058326). Confirm component allocation and the operating margin of the negative channels with the supplier. The base quote covers finished board assembly, inspection and a brief powered check. The owner performs the remaining electrical and thermal tests. Classroom hardware and accessories are separate supplier items.
