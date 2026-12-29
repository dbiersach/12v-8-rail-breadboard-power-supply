# Rev 7 assembled board quotation request

## Fully assembled boards for bench evaluation

**Pricing and engineering review only. Do not buy materials, fabricate or ship.** Quote lots of 2 and 5 fully assembled boards. Show a separate 50-board comparison. Identify spare boards, setup charges, minimums, attrition, lead time, freight and taxes in the [price schedule](price-schedule.csv). Include a separate line for a brief powered check of every unit.

![Component layout including selector and reset](../renders/rev7-3d-top.png)

JLCPCB supplies the 185 × 115 mm four-layer PCB and all 341 fitted parts. Include every connector and switch, soldering, inspection, rework, retest and protective packaging. Return an exception list before release. The customer has no manufacturing, assembly or rework capability.

The owner performs the remaining electrical, load, fault and temperature tests after delivery. Exclude a dedicated functional test fixture and full qualification from the base price. State any tooling required for assembly or the brief check separately. No production release or classroom approval is implied.

## Board assembly and sourcing

Review the inner [fabrication ZIP](../jlcpcb/19v-8rail-rev7-gerbers.zip), [parts list](../jlcpcb/19v-8rail-rev7-jlcpcb-bom.csv), [placement file](../jlcpcb/19v-8rail-rev7-jlcpcb-cpl.csv) and [assembly notes](../jlcpcb/README.md). Return an annotated placement preview and a list of unaccepted parts before quoting production.

| Operation | Supplier responsibility |
|---|---|
| PCB | Confirm 1.6 mm FR-4, ENIG, four layers with 70/35/35/70 µm copper, filled and copper-capped vias in lands, slot plating, hole size, mask and paste openings. Test every net. |
| Procurement | Source all 70 groups. Confirm eight INA214CIDCKR monitors (C2058326), U36 (C30878) and D50 through D53 (C426766). Check the six C5752071 and two C470958 converters. Verify filled and capped vias at U12, U4, U6, TP2 and U23. |
| Assembly | Fit 337 front SMT parts. Install and solder J1, J2, SW1 and SW2. Include manual operations. Leave TP1 through TP29 free of paste and check pad access. Inspect polarity, pad 1, coplanarity, wetting, voids and switch travel. |
| Control checks | Verify SW2 bridges 1 to 3, 2 to 4, 3 to 5 and 4 to 6 in label order. Confirm SW3 action and the eight fault LED positions. |
| Inspection | Supply the net test, optical and X-ray results, board photographs and an exceptions list. Include rework and retest. |
| Powered check | Follow pages 1 and 2 of the [test record](../verification/supplier-test-record.pdf). Record all eight signed voltages at J2 with no external load, input current and any fault indication. |

Confirm every MPN against the [catalog snapshot](../verification/catalog-check.csv). Do not omit parts when the stock or machine match fails. Report alternative sources and costs for approval. Use the [STEP model](../19v-8rail-rev7-board.step) for planning and manufacturer drawings for fit. The selector body, slider and several package models are approximate.

## Scope of the powered check

Use an existing current-limited isolated bench source, a compatible center-positive plug, insulated test contacts and a voltmeter. Follow the [bench precautions](../manual/Theory-of-Operation.pdf) and the [test record](../verification/supplier-test-record.pdf). If this check is unavailable, identify the exclusion and provide a price for fabrication and assembly alone. Do not substitute a powered test with inspection or report a skipped check as a pass.

Provide the inspection record, per-board readings and exceptions. Set SW1 off and SW2 to 25 mA after disconnecting power and verifying discharge. Leave the boards ready for bench evaluation. Do not wire a load, run fault or thermal tests, fit a heat sink, or send loose parts for customer installation.

### Separate classroom hardware

The base price excludes the adapter, jumper set, guard, supports, feet and other [classroom items](../mechanical/integration-bom.csv). If offered, price these separately, including supplier machining, fitting, fasteners, installation and final drawings. No heat sink or fan is specified.

The four 3.5 mm holes have centers at (6, 6), (179, 6), (6, 109) and (179, 109) mm from the lower left. Use insulating supports with at least 20 mm clearance below the board. Keep both faces ventilated. Preserve access to J1, J2, SW1, SW2 and SW3 and visibility of indicators, polarity, restart warnings and the Dave Biersach 2027 marking. Keep the guard clear of the reset actuator.

The customer must approve any change in scope or component substitution separately.
