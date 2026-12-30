# REV8 order checklist for two fanless prototypes

**Ready for quotation. Hold the build until the supplier confirms the complete scope and the engineering review closes.** Keep both units out of student use until qualification. No order or approval accompanies the files.

## What to send

Send the [quotation ZIP](Rev8-turnkey-RFQ.zip) for engineering review. The [one-page request](Rev8-turnkey-RFQ.pdf) summarizes the job. The archive includes the [manufacturing requirements](../jlcpcb/README.md), drawings, factory records and [installation list](../mechanical/integration-bom.csv). It excludes internal estimates, private test logs and development files.

| JLCPCB field | File inside the jlcpcb folder |
|---|---|
| PCB fabrication | [Gerber ZIP with both drill files](../jlcpcb/19v-10rail-rev8-gerbers.zip) |
| Assembly BOM | [72 manufacturer part numbers](../jlcpcb/19v-10rail-rev8-jlcpcb-bom.csv) |
| Component placement | [413 placements](../jlcpcb/19v-10rail-rev8-jlcpcb-cpl.csv) |

Only the inner ZIP belongs in the PCB upload field. The placement file in verification uses KiCad origins. Use the JLCPCB CPL above for assembly. The [checksums](REV8-checksums.sha256) use paths relative to the REV8 directory.

## Before authorizing manufacture

- [ ] Match the supplier's rear view to the [bonding drawing](../mechanical/REV8-bonding.pdf), [center coordinates](../mechanical/heatsink-positions.csv) and [inspection form on page 25](../output/pdf/Rev8-Bench-Test-Guide.pdf#page=25). With J1 on the right, measure from the rear lower left. HS1 stays behind U12, HS2 behind U5, HS3 near U18 and HS4 near U17. The [placement trials](../simulation/thermal/four_heatsinks/placement.md) use front-view coordinates and are for analysis only.
- [ ] JLCPCB confirms the [underside process and PCBA remark](../mechanical/heatsink-bonding.md) in writing. Require eight installed C286230 heatsinks for the pair, insulating 3M 8810 tape, fixture support, inspection and a signed page 25 for each unit. Hold the job if the proposed bond or sourcing is unavailable.

- [ ] JLCPCB confirms two complete, assembled units and identifies any minimum lot or surplus board charges. Obtain a firm total for the [quoted scope](Rev8-turnkey-RFQ.md) including tooling, labor, test fixtures, shipping, tax and duties. The [estimate](../verification/cost-review.md) excludes some of these charges.
- [ ] JLCPCB reserves the exact [72 lines](../verification/stock-coverage.csv), including assembly losses, and confirms 405 top-side surface-mount and eight through-hole placements per unit. Recheck allocation and prices when ordering. No substitutions or hand completion by the owner.
- [ ] The fabricator approves the four-layer stack, 70 µm outer and 35 µm inner copper, slots, tooling, drilled holes and [48 via-in-pad locations](../verification/via-in-pad-screen.csv). Confirm resin fill, planarization and copper caps. Check the 63 mask gaps at 0.20 mm, U11 paste and corner lands, and fine 0.12 mm footprint markings against the [process limits](https://jlcpcb.com/capabilities/pcb-capabilities). The board text uses at least 1 mm height and 0.15 mm strokes.
- [ ] Check the supplier overlay against the [top view](../renders/rev8-3d-top.png), [layers](../renders/layers.pdf) and [socket guide](../renders/socket-guide.pdf). Verify the origin, J1, SW1, SW2, green LED cathodes and J2 through J6. Each socket faces right with positive above ground and negative below it. Confirm reel assignments, exposed pads, wave clearance and inspection coverage.
- [ ] The supplier provides a dimensioned drawing and agrees to source, machine, install and verify both ventilated barriers, all supports, fasteners, feet and labels. Confirm access to the recessed sockets and switches, probe and sensor clearances, and at least 20 mm free below the fins. The [assembly STEP](../mechanical/REV8-four-heatsinks.step) contains approximate component envelopes. It does not define a finished guard.
- [ ] The supplier includes a Mean Well GST90A19-P1M, grounded US cord and 15 terminated leads for each unit. Confirm the [factory test service](https://jlcpcb.com/help/article/functional-test-service), equipment, startup plan, fixtures and return of pages 1, 2 and 25 plus two page 3 records per unit from the [test guide](../output/pdf/Rev8-Bench-Test-Guide.pdf).
- [ ] Resolve the prebuild items in the [engineering record](../verification/release-checks.txt), including the final stack, high-current return paths, feedback routing, package drawings and derating. Record any outstanding prototype risks and approve a limited engineering build separately.

## Before classroom use

Require the factory inspection and test records. The advanced tests cover protection, the loaded adapter, low-line recovery, asymmetric loading on J6.1, and temperatures with the supplied guards. Apply the guide's isolation rules and stop conditions. Page 24 covers student access and contact temperatures.

The [four-heatsink calculation](../simulation/thermal/four_heatsinks/README.md) estimates a 38.8 °C peak at 25 °C ambient with four 50 mA loads. Ten simultaneous 500 mA loads give 48.5 °C at that ambient and 53.5 °C at 30 °C. Switches can remain below trip while other areas run hotter. Set continuous limits only from measurements on both units.
