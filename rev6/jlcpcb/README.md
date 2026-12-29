# Rev 6 fabrication and assembly requirements

**Engineering hold.** The [fabrication ZIP](19v-8rail-rev6-gerbers.zip), [BOM](19v-8rail-rev6-jlcpcb-bom.csv) and [placements](19v-8rail-rev6-jlcpcb-cpl.csv) describe a prototype for review. The [acceptance record](../verification/supplier-test-record.md) has no hardware measurements.

## Turnkey quotation

The [complete quotation package](../quotation/Rev6-turnkey-RFQ.zip) includes the board files, mechanical drawings, test requirements and price schedule. The outer ZIP is for engineering review. Only the inner Gerber ZIP contains board fabrication data. The BOM and CPL cover the populated board. The integrator also supplies and installs the entire cooling assembly and guard.

Request written acceptance of the [mechanical work](https://jlcpcb.com/help/article/introduction-smt-mechanical-assembly-components) and [functional tests](https://jlcpcb.com/help/article/functional-test-service). For JLCPCB review, use the assembly sequence in the [quotation request](../quotation/Rev6-turnkey-RFQ.pdf) as the detailed PCBA remark. Confirm a named supplier for machining, integration and full-load tests. Catalog matching alone leaves those services unconfirmed.

## PCB supplier

Quote four copper layers on 1.6 mm FR-4. The finished outline measures 150 × 100 mm. Use the KiCad stack as a thickness target with 70 µm outer copper and 35 µm inner copper. Confirm the available [four-layer process](https://jlcpcb.com/features/4-layer-pcb), stack, finished hole sizes, clearances, mask dams and via treatment in writing. Do not silently substitute lighter copper.

Fill and copper-cap vias in lands, including the 0.20 mm drilled thermal vias. Verify via planarity, inspection and any process surcharge. Check the three plated J1 slots, the four Ø3.5 mm nonplated mounting holes, the thermal-pad paste windows and the cutout clearances shown in the [cooler drawing](../mechanical/passive-cooling.pdf). Use the [net test](../verification/19v-8rail-rev6-d356.net) and optical and X-ray inspection where applicable.

Fit 234 surface-mount parts on the front. The supplier also sources and solders J1, J2 and SW1. Include hand or selective soldering in the quote if required. TP1 through TP6 are bare test lands. H1 through H4 are mounting holes. The mechanical materials are separate from the assembly BOM.

## Placement review

The origin is the lower left viewed from the component side. Coordinates are millimeters. Relative to the [KiCad file](../verification/placement-kicad.csv), J1 moves by (-2.95, -2.35), J2 by (0, +10.16) and SW1 by (0, -2) to use pad centers. J2 rotates -90° and the green indicators rotate 180°. The supplier must overlay the placement preview on the [assembly drawing](../renders/assembly-locator.pdf) and confirm pin 1, polarity and body offsets. J2.9 is +15 V and J2.1 is -15 V. Check connector overhang and plug engagement using the actual parts.

Compare U1 through U7 and U13 to the DDA0008B drawing for [LMR36520FADDAR](https://www.ti.com/lit/ds/symlink/lmr36520.pdf). Confirm the forced-PWM suffix. Check U14 through U16 against the DRL package of the [TMP302A](https://www.ti.com/lit/ds/symlink/tmp302.pdf). Some STEP bodies are dimensional proxies, including the fuses, sensor packages, switches and regulators. Use the manufacturer drawings for inspection.

## Sourcing and completion

The [catalog check](../verification/catalog-check.csv) compares each public listing with the single-board requirement. Inventory changes and excludes attrition, minimum quantities, supplier approval and fees. Obtain a new allocation before scheduling assembly. Component substitutions require electrical and mechanical review.

The board fabricator's scope ends at an assembled, inspected and electrically checked PCB unless separately contracted. The integrator must provide the [mechanical and electrical items](../mechanical/integration-bom.csv), machining, fitting, protective guard, thermal and functional qualification, rework if needed and signed reports. Require one ready-to-use unit. Quote the optional tester separately. No quote, reservation or purchase accompanies these files.
