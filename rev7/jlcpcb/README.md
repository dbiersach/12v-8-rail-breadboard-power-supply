# Rev 7 fabrication and assembly

**Request a quote only.** The [fabrication ZIP](19v-8rail-rev7-gerbers.zip) contains ten Gerber layers, separate plated and nonplated drill files and the job file. The [electronic BOM](19v-8rail-rev7-jlcpcb-bom.csv) and [component placement list](19v-8rail-rev7-jlcpcb-cpl.csv) cover 341 fitted parts. Submit the [outer package](../quotation/Rev7-turnkey-RFQ.zip) for engineering review only. A PCB order would use the inner fabrication ZIP.

## Sourcing and scope

The [catalog snapshot](../verification/catalog-check.csv) lists 70 exact matches for 341 fitted references. Verify allocation, minimums, attrition, fees and assembly acceptance before any release. U20 through U27 require [INA214CIDCKR](https://jlcpcb.com/partdetail/C2058326). U36 requires OPA333AIDBVR. D50 through D53 require BAS70H,115. Do not substitute a different gain, grade or package.

Quote 185 × 115 mm, four-layer 1.6 mm FR-4, ENIG, 70 µm outer and 35 µm inner copper. Confirm [available fabrication tolerances](https://jlcpcb.com/capabilities/pcb-capabilities/), 0.15 mm outer tracks and gaps, 0.20 mm drilled vias, mask webs, finished annular rings and the stack in writing. Require resin fill, planarization and copper caps for vias in pads. U12 pad 25 has nine 0.20 mm drilled vias on a 0.8 mm grid. Inspect the five adjacent ground vias and the filled via at U23 pin 2. Confirm planarity, copper caps and paste coverage. Inspect the J1 plated slots, SW2 anchors and four 3.5 mm nonplated mounting holes. Test against the [IPC-D-356 netlist](../verification/19v-8rail-rev7-d356.net).

## Converters and test pads

Fit six LMR51420XFDDCR (C5752071) and two LM76003RNPR (C470958). Verify pin 1 on each package against the [converter table](../verification/converter-checks.csv) and drawings. The RNP30 STEP body approximates the envelope and omits the leads. Inspect the segmented paste and six 0.20 mm vias under each pad 31. U6 sits on -12V_REG and U4 on -15V_REG. Keep both isolated from mounting hardware and all other returns.

Preserve all 29 front ENIG probe pads without paste. Fill and copper-cap the 0.25 mm via at TP2. Check fixture access, legibility and continuity against the [map](../renders/probe-map.pdf) and [coordinates](../verification/probe-pads.csv) before fitting the guard. The [catalog quantities](../verification/catalog-check.csv) include the estimated loss for a 50-board comparison. Use the per-board BOM for quotes at other quantities.

## Thermal switch connections

Fit TMP302ADRLR (C2877557) at U14, U15 and U16. Check the [sensor connections](../verification/thermal-switches.csv) against the schematic and copper before assembly. Pins 1 and 2 connect to GND_IN. Pin 3 connects to ENABLE. Pins 4, 5 and 6 connect to THERM_BIAS. The pin settings select 60 °C shutdown and 10 °C hysteresis. Preserve automatic restart near 50 °C and the warning on the board. Leave thermal qualification to the owner. The normal load test stops at a board temperature of 60 °C even if no sensor has tripped.

## Assembly review

Install 337 front surface-mount parts and solder J1, J2, SW1 and SW2 through the board. TP1 through TP29 and the corner holes take no components. Check paste windows, solder voids and the negative regulator pads by optical and X-ray inspection as applicable. Compare the [assembly drawing](../renders/assembly-locator.pdf) and [component view](../renders/rev7-3d-top.png) with the supplier overlay.

The placement origin is the bottom left, in millimeters. Align the Gerber profile at X = 30 mm and Y = -133 mm with placement (0, 0). Use the profile centerline. The 0.05 mm stroke accounts for the job file extent of 185.05 × 115.05 mm. Relative to the [KiCad positions](../verification/placement-kicad.csv), J1 shifts (-2.95, -2.35) mm, J2 shifts (0, +10.16) mm and SW1 shifts (0, -2) mm. J2 rotates -90° and green LEDs rotate 180°. Verify all rotations, cathodes, exposed pads and pin 1 marks, especially LED10 through LED17, the SC70-6 monitors, U36, the four clamp cathodes, optocouplers and SW2. The STEP file uses approximate bodies for some parts. Use component drawings to verify fit, switch travel, pin assignments and jack insertion.

Quote a brief unloaded voltage check on every assembled board as a separate line in the base price. Use pages 1 and 2 of the [test record](../verification/supplier-test-record.pdf). The owner performs the remaining tests. Exclude dedicated tooling for functional testing unless separately approved.

The [integration list](../mechanical/integration-bom.csv) and [test record](../verification/supplier-test-record.md) cover all work beyond board assembly. Quote any classroom integration separately with all hardware installed. The quote excludes a heat sink and fan. JLCPCB's [mechanical assembly](https://jlcpcb.com/help/article/introduction-smt-mechanical-assembly-components) and [functional testing](https://jlcpcb.com/help/article/functional-test-service) descriptions do not confirm acceptance of this project.
