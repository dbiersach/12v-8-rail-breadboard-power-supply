# REV10 order checklist for two fanless prototypes

**Hold the request and the build.** The [U4 and U6 study](../simulation/lm76003/README.md) predicts temperatures above the design target. Confirm the supplier scope and thermal test limits before release. Keep both units out of student use.

## Board-only package for scope review

Review the [quotation ZIP](Rev10-turnkey-RFQ.zip) for excluded work. The [one-page request](Rev10-turnkey-RFQ.pdf) summarizes the job. The archive includes the [manufacturing requirements](../jlcpcb/README.md), drawings, factory records and [installation list](../mechanical/integration-bom.csv). It excludes internal estimates, private test logs and development files.

| JLCPCB field | File inside the jlcpcb folder |
|---|---|
| PCB fabrication | [Gerber ZIP with both drill files](../jlcpcb/19v-10rail-rev10-gerbers.zip) |
| Assembly BOM | [72 manufacturer part numbers](../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) |
| Component placement | [417 placements](../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) |

Only the inner ZIP belongs in the PCB upload field. The placement file in verification uses KiCad origins. Use the JLCPCB CPL above for assembly. The [checksums](REV10-checksums.sha256) use paths relative to the REV10 directory.

Require Review Before Payment. Disable automatic confirmation of both production artwork and parts placement. Select six layers with epoxy-filled and copper-capped vias. Attach the RFQ ZIP under Other requirements and Function test. Ask for separate prices for depaneling and the basic factory test. Request a hold on unsupported operations and all substitutions.

## Before authorizing manufacture

- [ ] Obtain written confirmation of the manual artwork and placement holds before payment. Check the final overlay, including the coordinate offset between the placement file and the Gerbers.

- [ ] Check the [rear view](../renders/rev10-3d-bottom.png) against the supplier preview. Require clear mounting holes, intact mask, trimmed leads and page 25 of the [inspection record](../output/pdf/Rev10-Bench-Test-Guide.pdf#page=25).

- [ ] JLCPCB confirms two fully populated boards and identifies any minimum lot or surplus board charges. Obtain a firm total for the [quoted scope](Rev10-turnkey-RFQ.md) including tooling, labor, test fixtures, shipping, tax and duties. The [estimate](../verification/cost-review.md) excludes some of these charges.
- [ ] JLCPCB reserves the exact [72 lines](../verification/stock-coverage.csv), including assembly losses, and confirms 409 top-side surface-mount and eight through-hole placements per unit. Recheck allocation and prices when ordering. No substitutions or hand completion by the owner.
- [ ] The fabricator approves the six-layer stack, 70 µm outer and 35 µm inner copper, slots, tooling, drilled holes and [48 via-in-pad locations](../verification/via-in-pad-screen.csv). Confirm epoxy resin fill, planarization and copper caps. Check the 63 mask gaps at 0.20 mm, U11 paste and corner lands, and fine 0.12 mm footprint markings against the [process limits](https://jlcpcb.com/capabilities/pcb-capabilities). The board text uses at least 1 mm height and 0.15 mm strokes.
- [ ] Check the supplier overlay against the [top view](../renders/rev10-3d-top.png), [layers](../renders/layers.pdf) and [socket guide](../renders/socket-guide.pdf). Verify the origin, J1, SW1, SW2, green LED cathodes and J2 through J6. Each socket faces right with positive above ground and negative below it. Confirm reel assignments, exposed pads, wave clearance and inspection coverage.
- [ ] Confirm the mounting holes and underside clearances against the [STEP model](../19v-10rail-rev10-board.step). Require a supplier to source and fit the supports, insulating washers, fasteners, feet, guard, 16 XSD188-541 heatsinks (C286200) per unit and insulating thermal bonds. Include adapters, grounded cords and output leads. Price enclosure options separately. Confirm the complete installation list and request drawings of the guard and supports.
- [ ] Confirm the [factory test service](https://jlcpcb.com/help/article/functional-test-service), insulated test supports, startup plan and bench source. Require pages 1, 2, 25 and one page 3 per board from the [test guide](../output/pdf/Rev10-Bench-Test-Guide.pdf).
- [ ] Resolve the prebuild items in the [engineering record](../verification/release-checks.txt), including the final stack, high-current return paths, feedback routing, package drawings and derating. Record any outstanding prototype risks and approve a limited engineering build separately.

## Before classroom use

Require the factory inspection and test records. The supplier must perform advanced tests covering protection, the loaded adapter, low-line recovery, asymmetric loading on J6.1, and temperatures on [supplier-installed standoffs](../mechanical/open-board.md). Apply the guide's isolation rules and stop conditions. Page 24 covers student access and contact temperatures.

The [cooling study without heatsinks](../simulation/lm76003/README.md) predicts 53.2 or 57.6 °C at 25 °C ambient under ten 500 mA loads. Require the supplier to document idle U4 and U6 temperatures before any load qualification and resolve excessive temperatures. Set continuous limits from measurements on both units. A thermal switch can stay below its trip point while the PCB is too hot to touch.
