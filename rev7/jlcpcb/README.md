# Rev 7 fabrication and assembly

**Request a quote only.** The [fabrication ZIP](19v-8rail-rev7-gerbers.zip) contains ten Gerber layers, separate plated and nonplated drill files and the job file. The [electronic BOM](19v-8rail-rev7-jlcpcb-bom.csv) and [component placement list](19v-8rail-rev7-jlcpcb-cpl.csv) cover 343 fitted parts. Submit the [outer package](../quotation/Rev7-turnkey-RFQ.zip) for engineering review only. A PCB order would use the inner fabrication ZIP.

## Sourcing and scope

The [catalog snapshot](../verification/catalog-check.csv) lists 64 exact part matches and one unconfirmed line. U20 through U27 require eight MAX49925XATB+T sensors. The empty LCSC field requires [global sourcing review](https://jlcpcb.com/help/article/how-to-use-jlcpcb-global-sourcing-parts-service) or procurement through an approved integrator. Confirm the exact suffix, package and cost including minimum quantities and assembly attrition. No stock is reserved. No substitutions without review.

Quote 185 × 115 mm, four-layer 1.6 mm FR-4, ENIG, 70 µm outer and 35 µm inner copper. Confirm [available fabrication tolerances](https://jlcpcb.com/capabilities/pcb-capabilities/), 0.15 mm outer tracks and gaps, 0.20 mm drilled vias, mask webs, finished annular rings and the stack in writing. Require resin fill, planarization and copper caps for vias in pads. Inspect the J1 plated slots, SW2 anchors and four 3.5 mm nonplated mounting holes. Test against the [IPC-D-356 netlist](../verification/19v-8rail-rev7-d356.net).

## Assembly review

Install 339 front surface-mount parts and solder J1, J2, SW1 and SW2 through the board. TP1 through TP6 and the corner holes take no components. Check paste windows, solder voids and the negative regulator pads by optical and X-ray inspection as applicable. Compare the [assembly drawing](../renders/assembly-locator.pdf) and [component view](../renders/rev7-3d-top.png) with the supplier overlay.

The placement origin is the bottom left, in millimeters. Align the Gerber profile at X = 30 mm and Y = -133 mm with placement (0, 0). Use the profile centerline. The 0.05 mm stroke accounts for the job file extent of 185.05 × 115.05 mm. Relative to the [KiCad positions](../verification/placement-kicad.csv), J1 shifts (-2.95, -2.35) mm, J2 shifts (0, +10.16) mm and SW1 shifts (0, -2) mm. J2 rotates -90° and green LEDs rotate 180°. Verify all rotations, cathodes, exposed pads and pin 1 marks, especially LED10 through LED17, the sensor TDFNs, optocouplers and SW2. The STEP file uses approximate bodies for some parts. Use component drawings to verify fit, switch travel, pin assignments and jack insertion.

The [integration list](../mechanical/integration-bom.csv) and [supplier acceptance record](../verification/supplier-test-record.md) cover all work beyond board assembly. Require a named integrator for any exclusions. The quote excludes a heat sink and fan. JLCPCB's [mechanical assembly](https://jlcpcb.com/help/article/introduction-smt-mechanical-assembly-components) and [functional testing](https://jlcpcb.com/help/article/functional-test-service) descriptions do not confirm acceptance of this project.
