# Rev 6 | Turnkey quotation request

## One complete 19 V bench supply

**Quotation only.** Please quote one fully assembled, tested and ready-to-use Rev 6 prototype. This request authorizes no purchases, tooling, fabrication, assembly or shipment. Identify the company that will take responsibility for the complete delivery, including any subcontracted work.

![Component side of the board and cooler before guards and feet](../renders/rev6-3d-angle.png)

### Can you supply and fit the complete cooling assembly?

Confirm in writing whether you can source the custom one-piece heat sink, cut and install all eleven insulating pads, control compression, install the supports and guard, and qualify the finished unit. Include a mechanical partner if necessary. Name each partner and state who handles transport, inspection and rework.

| Item | Required delivery |
|---|---|
| Electronics | One 150 × 100 mm four-layer PCBA, all 237 parts fitted, including J1, J2 and SW1 |
| Cooling | Passive aluminum cooler, dielectric pads, all mounting hardware, nonslip feet and vented guard |
| Connections | Isolated 19 V, 3.42 A adapter, matching certified cord and nine labeled output leads |
| Qualification | Supplier fixture, measurements, signed test record, as-built parts list and photographs |

No customer-supplied parts, fitting, soldering, rework or testing. Flag every exclusion. If you can offer only a partial service, identify the missing operations and quote your scope separately. A separate written release is required before any work begins.

## Fabrication and assembly instructions

### Circuit board

Use the [fabrication archive](../jlcpcb/19v-8rail-rev6-gerbers.zip), [parts list](../jlcpcb/19v-8rail-rev6-jlcpcb-bom.csv) and [placement file](../jlcpcb/19v-8rail-rev6-jlcpcb-cpl.csv) together. Quote Standard PCBA or an equivalent service. Confirm 1.6 mm FR-4, ENIG, 70 µm outer and 35 µm inner copper. Review 0.15 mm minimum trace width, via-in-pad fill and copper caps, the three plated J1 slots and four unplated mounting holes. Keep slots and mounting holes open.

Source and fit 234 front surface-mount parts and solder all three through-hole parts. Confirm part suffixes, availability, polarity, pin 1 and rotations against the [assembly drawing](../renders/assembly-locator.pdf). Check the bare board against the supplied net test. Quote solder inspection, exposed-pad X-ray inspection, rework and retest. Send any proposed substitution or process change for written review before use.

### Assembly sequence for the integrator

1. Compare the [one-piece STEP](../mechanical/rev6-heat-sink.step), [profile](../mechanical/sink-profile.dxf) and [drawing](../mechanical/passive-cooling.pdf). Quote black anodized 6063-T5 with a 3 mm base and twelve integral 20 mm fins. Return a drawing with tool radii, finish, contact-face flatness and tolerances. Deburr edges and inspect all reliefs and bores.

2. Dry-fit the unpowered board. Check solder tails, switch travel, socket access, jack engagement and clearances at the three reliefs. Fit eleven 12 × 12 × 1 mm electrically insulating pads rated at least 6 W/(m·K). Use the [center table](../mechanical/pad-centers.csv) as viewed through the board from above. Do not mirror the table.

3. Submit the pad part number, dielectric rating, compression curve and allowable clamping force. Fit four 0.90 mm insulating stops and insulated M3 hardware. Tighten gradually across opposite corners to the approved torque. Verify contact at all eleven sites, the 0.90 mm installed gap, fastener engagement and board bow. Check electrical isolation to every net. Anodizing alone cannot provide isolation.

4. Fit four bonded 40 mm nonslip supports. Keep at least 15 mm of clear air beneath the fin tips. Verify adhesion, stability and clearance. Design, supply and fit a vented finger guard with insulated mounts. Preserve airflow, switch access, plug clearance and visible indicators. Label the output order, input rating and automatic restart hazard.

5. Provide the adapter and nine identified male mating leads with suitable breadboard ends. Check the 5.5 × 2.5 mm center-positive plug and the full 2 A return path. Confirm the destination cord type before supply. Submit the final assembly drawing with overall dimensions, clearances and all [integration items](../mechanical/integration-bom.csv).

## Qualification and quotation response

### Supplier qualification

Use the [Theory of Operation](../manual/Theory-of-Operation.pdf) and [supplier test record](../verification/supplier-test-record.pdf). Submit a staged test plan with voltage, ripple, stability, component and fault criteria for review. Include fixture design, safe load dissipation, calibrated instruments and test labor. Work only with isolated, current-limited DC. Disconnect all power and verify discharge before changing connections. SW1 leaves the input live. The circuit can restart automatically.

| Check | Evidence required for one complete prototype |
|---|---|
| Loading | Signed voltage and ripple at 18.05, 19.00 and 19.95 V input. Eight independent 500 mA loads together, then each polarity separately for the 2 A return. |
| Protection | Controlled input interruption with the plug seated, inrush, recovery, overload response, backfeed and separate checks of all three temperature switches. |
| Still air at 30 °C | Guard and feet installed, no fan. Log once per minute until drift is below 1 °C over 15 minutes. Map both PCB faces, pad regions, components, connectors and accessible surfaces. |
| Provisional limits | Stop at 60 °C anywhere on the PCB, 80 °C on a component, 50 °C on a connector or accessible part, or any lower part limit. A thermal trip under load fails qualification. |
| Power balance | Report jack and socket power together. Target at least 88% nominal efficiency, at most 6 W loss and at most 3.5 °C/W mean board rise per watt. |

In the weak-cooling simulation, 6 W of loss gives a 67.5 °C hot spot. Stop the physical test at the first limit. Do not force 6 W of dissipation. Report the highest passing condition, any failed or omitted tests and a corrective proposal before shipment.

### Return with the quote

Complete the [price schedule](price-schedule.csv). State currency, validity, lead time, minimum lot, surplus disposition, shipping terms, destination assumptions, taxes, warranty and exclusions. Separate one-time costs from recurring unit costs. Give a total for one ready-to-use unit, including minimum charges, and price the optional Rev B tester separately. Identify any pending engineering decisions.

Return a named engineering contact, marked-up assembly preview and written feasibility assessment. The supplier retains responsibility for the load fixture. Only quote the optional tester and its cable if offered. Never mate the tester directly to Rev 6.
