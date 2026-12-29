# Rev 7 turnkey quotation request

## One complete 19 V classroom supply

**Request for pricing and engineering review only. Do not order materials, fabricate or ship.** Quote one complete, assembled and tested prototype. Identify minimum lot size, spare boards and unused components separately. No customer-supplied parts, tools, installation or test labor are available.

![Component layout including selector and reset](../renders/rev7-3d-top.png)

The 185 × 115 mm board uses natural convection. Quote the four-layer PCB and all 347 fitted components, mounting hardware, guard, feet, labels, adapter with cord, leads, test fixtures, integration, inspection and reports. Exclude heat sinks, thermal interface sheets and fans from the base price.

Identify the prime contractor responsible for the ready-to-use unit. Name any partner and list exceptions, design changes, setup charges, minimums, attrition, lead time, freight and taxes separately in the [price schedule](price-schedule.csv). Quote the optional Rev B accessory separately. If a requirement cannot be met, mark it as excluded. Do not transfer work to the customer.

Release depends on a separate written decision. In particular, the continuous load, transient protection and temperature limits remain unverified.

## Board assembly and sourcing

Review the inner [fabrication ZIP](../jlcpcb/19v-8rail-rev7-gerbers.zip), [parts list](../jlcpcb/19v-8rail-rev7-jlcpcb-bom.csv), [placement file](../jlcpcb/19v-8rail-rev7-jlcpcb-cpl.csv) and [assembly notes](../jlcpcb/README.md). Return an annotated placement preview and a list of unaccepted parts before quoting production.

| Operation | Supplier responsibility |
|---|---|
| PCB | Confirm 1.6 mm FR-4, ENIG, four layers with 70/35/35/70 µm copper, filled and copper-capped vias in lands, slot plating, hole size, mask and paste openings. Test every net. |
| Procurement | Source all 66 groups. Confirm eight INA214CIDCKR monitors (C2058326), U36 (C30878) and D50 through D53 (C426766). Verify U12 pad 25 via fill and copper caps. |
| Assembly | Fit 343 front SMT parts. Install and solder J1, J2, SW1 and SW2. Include any manual operations. Inspect polarity, pad 1, coplanarity, wetting, voids and switch travel. |
| Control checks | Verify SW2 bridges 1 to 3, 2 to 4, 3 to 5 and 4 to 6 in label order. Confirm SW3 action and the eight fault LED positions. |
| Inspection | Supply the net test, optical and X-ray results, board photographs and an exceptions list. Include rework and retest. |
| Integration | Fit all [mechanical parts and accessories](../mechanical/integration-bom.csv). Supply dimensioned drawings of the proposed supports, guard and actuator access for review. |

Confirm every MPN against the [catalog snapshot](../verification/catalog-check.csv). Do not omit parts when the stock or machine match fails. Report alternative sources and costs for approval. Use the [STEP model](../19v-8rail-rev7-board.step) for planning and manufacturer drawings for fit. The selector body, slider and several package models are approximate.

## Installation and acceptance

Use the lower-left corner of the component-side view as (0, 0) in millimeters. Mount the board horizontally at the four 3.5 mm holes on centers (6, 6), (179, 6), (6, 109) and (179, 109). Allow at least 20 mm clear space underneath with no conductive backplate. Secure insulated supports and non-slip feet. Verify stability under cable insertion. Include the cost of all machining, insulating spacers, fasteners and installation.

Fit a ventilated insulating guard above the components. Leave both faces open to natural airflow and avoid any obstruction of J1, J2 or SW1. Provide insulated access at SW2 (108, 7.8) and SW3 (145, 7.5). Prevent the guard from pressing SW3. Keep all lights visible. Check travel, clearance, heat and label alignment against the actual components. Supply the final guard drawing and fastener lengths.

Apply durable labels for 19 V center positive, SW1, all four ranges, reset, the eight outputs, GND, fault LEDs and automatic thermal restart. Check the front marking “Dave Biersach 2027” and the warning against direct Rev B connection. Deliver it with SW1 off, SW2 at 25 mA and the adapter disconnected.

### Required evidence

Use the [supplier test record](../verification/supplier-test-record.pdf) and [manual](../manual/Theory-of-Operation.pdf). Quote a protected test fixture, independent electronic loads and a 30 °C still-air test. Record all 32 trip cases, input transients, reset behavior, loaded voltages and temperatures with the delivered guard and feet.

The target is simultaneous 500 mA on all eight rails without a shutdown and with every board location below 60 °C. The higher-loss estimate reaches 59.5 °C at U12 and 56.6 °C at U14. Quote separate verification of 60 °C shutdown and 50 °C automatic restart at U14, U15 and U16. Keep all protections active. Do not heat a loaded board to force a trip. If qualification fails, stop and report the measured load, temperature and location. Do not add cooling hardware, reduce the rating or ship a failed unit without review.

Provide a dated test report, serial number, list of actual parts, inspection photos, calibrated instrument details and the complete accessory list. Include protective packaging. Quote any unverified dependency separately.
