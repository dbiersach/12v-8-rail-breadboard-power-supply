# Rev 10 manufacturing requirements for quotation

Quote two open, fully populated REV10 boards. JLCPCB must source, install and solder all [417 parts per board](19v-10rail-rev10-jlcpcb-bom.csv) in the [placement file](19v-10rail-rev10-jlcpcb-cpl.csv). No customer-supplied parts, omitted placements, loose board hardware or substitutions. Identify any unsupported operation before accepting the job. This package authorizes no build.

## Underside inspection

Attach the [engineering package](../quotation/Rev10-turnkey-RFQ.pdf) and supporting files under Other requirements. Use the [board model](../19v-10rail-rev10-board.step) and [underside view](../renders/rev10-3d-bottom.png) for inspection. Inspect the through-hole solder joints before bonding 16 XSD188-541 heatsinks (C286200) to the underside. Follow the [installation instructions](../mechanical/open-board.md) and [positions](../mechanical/heatsink-positions.csv). Quote this mechanical work separately from the 417 soldered parts. Complete the inspection record on page 25 before power.

## Fabrication

Confirm the [six-layer stack](../verification/stackup.md) and layer order F.Cu, In1.Cu, In2.Cu, In3.Cu, In4.Cu, B.Cu. Keep GND_IN separate from GND. Confirm the epoxy-filled and copper-capped process at all 48 sites. Do not substitute copper paste, solder-mask plugging or tenting. Return depaneled boards without tooling rails.

The [fabrication ZIP](19v-10rail-rev10-gerbers.zip) includes twelve Gerber layers, separate plated and nonplated drill files and the job file. Use the profile centerline, 185 × 115 mm, six-layer 1.6 mm FR-4, 70 µm outer and 35 µm inner copper, green mask, white legend and ENIG. Verify [process limits](https://jlcpcb.com/capabilities/pcb-capabilities), including 0.15 mm tracks and spaces, 0.20 mm minimum via drill, solder mask webs, paste, annular rings, J1 slots, SW2 anchors and four 3.5 mm nonplated holes. Confirm the stack and any proposed mask web removals before release. The job file includes the 0.05 mm outline stroke in its bounding box. Use the 185 × 115 mm profile centerline for routing and registration.

The front mask has 63 gaps at 0.20 mm, the published minimum pad spacing for a 2 oz solder mask bridge. U11 corner pins 1, 4, 7 and 10 each have two overlapping shapes on the same pin. Preserve the separation between distinct pins. Confirm stencil apertures, mask registration and solder clearance at U11. Text height is at least 1.00 mm and text strokes are at least 0.15 mm. Some footprint graphics use 0.12 mm lines. Confirm that polarity and orientation marks survive fabrication. Send the processed legend and mask preview for approval if any detail will change.

Use epoxy resin to fill, planarize and copper-cap all vias in pads. Verify all [48 drill locations intersecting front mask openings](../verification/via-in-pad-screen.csv) on the production artwork. Include the exposed TP2 site. Keep the plated component holes, slots and four mounting holes open. Inspect nine vias under U12 pad 25 and six each under U4 and U6 pad 31. Keep U4 pad 31 on -15V_REG and U6 pad 31 on -12V_REG isolated from hardware. Verify paste coverage and voids. Test the bare board against the [IPC-D-356 file](../verification/19v-10rail-rev10-d356.net).

## Component side and soldering

Fit [FOJAN FRC2512F47R0TS](https://jlcpcb.com/partdetail/C3000771) at R250 and R251. Both are 47 Ω, 1%, 1 W, 2512. Check the reel ID and the two placements in the auxiliary supply. Confirm allocation of twelve [Sunlord MWSA1004S-150MT](https://jlcpcb.com/partdetail/C151872) inductors plus any factory loss allowance for the two boards. Verify the 1004S series, 15 µH value and 4.0 mm maximum height at L2, L3, L8, L11, L12 and L13.

Fit [Sunlord MWSA1004S-100MT](https://jlcpcb.com/partdetail/C408487) at L1, L4, L9 and L10 (10 µH, 30 mΩ maximum). Confirm eight pieces for the pair plus any factory losses. The two converter values share the same footprint. Verify the feeder assignments by part number. Use only [MWSA1205S-100MT](https://jlcpcb.com/partdetail/C408516) at L7 (10 µH, 22 mΩ maximum, two pieces per order). Confirm all three reel IDs, placement overlays and solder fillets before release.

Install D55 and D56 (MDD SS34, C8678) with the band on pad 1. D55 faces +3V3_CL at its cathode. D56 faces GND at its cathode. Verify continuity from J6.3 through F13 to D55 pin 1 and from J6.1 through F14 to D56 pin 2. Check fuse continuity independently of the socket test pads.

Install 409 surface-mount parts on top. The eight wave-solder positions are J1 (C381115), J2 through J6 (C2897385), SW1 (C226259) and SW2 (C22435638). Confirm insertion, wave pallet clearance, solderability and full actuator travel. SW3 is surface mount. Leave TP1 through TP33 exposed with no paste or parts. Use the [probe map](../renders/probe-map.pdf) and [pad coordinates](../verification/probe-pads.csv) for fixture access.

The placement origin is the lower left in millimeters. Use the JLCPCB CPL for placement. The KiCad file serves only as a coordinate cross-check. Match the CPL origin to the profile at Gerber X = 30 mm and Y = -133 mm. Relative to [KiCad](../verification/placement-kicad.csv), shift J1 by (-2.95, -2.35) mm, SW1 by (0, -2) mm and J2 through J6 by (0, +2.54) mm. Socket rotations in the placement file are 90°, a -90° adjustment. Green LEDs use a 180° adjustment. Confirm the library rotations against the [assembly locator](../renders/assembly-locator.pdf), [top view](../renders/rev10-3d-top.png), manufacturer drawings and placement preview. Some STEP bodies show approximate envelopes.

With J1 left and components up, face all five [HCTL sockets](https://datasheet.lcsc.com/datasheet/pdf/257354a5e367715fc15840c0c48ae88f.pdf) toward the right edge. Center contacts sit at X = 175.25 mm, Y = 98.5, 78.5, 58.5, 38.5 and 18.5 mm respectively. The positive pin 3 sits above center ground pin 2. Negative pin 1 uses the square pad below it. Verify full insertion, 1.02 mm holes and 2.54 mm pitch. Compare the [socket guide](../renders/socket-guide.pdf) to the actual part.

Fit [RT0603BRD0723K2L](https://jlcpcb.com/partdetail/C861244) at R118 (23.2 kΩ) and [RT0603BRD07178RL](https://jlcpcb.com/partdetail/C861166) at R123 (178 Ω). Both are Yageo 0603, 0.1%, ±25 ppm/°C, top side, 180°. Their X coordinate is 47.350 mm. Y is 77.350 and 37.850 mm respectively. Keep Vishay TNPW060339R0BEEA (C4311743, 39 Ω) at R122. Verify all three reel IDs. Fit CL31A226KAHNNNE (C12891) at C324 and C325, X 69.100 mm, Y 80.050 and 40.550 mm, top, 90°. Inspect pad 1 on +3V3_OUT and -3V3_OUT respectively. Pad 2 returns to GND.

Verify the [J1 legend](../renders/j1-adapter.png) on the finished assembly. The 19 V DC and 4.74 A markings specify the adapter. Keep the 5.5 × 2.5 mm size and center-positive marking visible. Check the back legend for the same voltage, current and polarity.

Verify R55 against the reel label before loading. Use [UNI-ROYAL 0603WAF5361T5E](https://jlcpcb.com/partdetail/C25973), 5.36 kΩ, 1%, 0603 at (18.650, 86.950) mm. Include reel traceability and the fitted value in each inspection record. Pin 1 connects to U12 pin 10. Pin 2 returns to GND_IN. Preserve the 3.36 A nominal U12 setting, 4 A F1, L5, SW2 ranges, shunts and thermal shutdown. The external adapter rating does not set the board current limit.

Check every pin 1, cathode, clamp, shunt pickup and thermal pad. Verify U20 through U27 and U51 through U52 use INA214CIDCKR. Confirm U14, U15, U16 and U19 use TMP302ADRLR with pins 1 and 2 on GND_IN, pin 3 on ENABLE and pins 4 through 6 on THERM_BIAS. Fit C90 through C93 as 100 nF bypass capacitors. Confirm U19 pin 1 and C93 polarity-independent placement next to U5. Check Q2 and Q3 polarity, U36, the optocoupler pairs and the interlock with SW1 off.

## Board delivery and factory records

Quote Standard PCBA and [functional testing](https://jlcpcb.com/help/article/functional-test-service). Identify the supplier responsible for every item in the [installation list](../mechanical/integration-bom.csv). Itemize fixture, setup and tooling costs. Flag any work that requires a separate integrator. No owner assembly or testing is available.

Use an insulated fixture with clearance under all joints. Follow the [test guide](../output/pdf/Rev10-Bench-Test-Guide.pdf). Return pages 1, 2 and 25 before the bench-source test on page 3. Include photos, optical inspection and applicable X-rays. Obtain limits and fixture approval before power. Hold any failed board. The supplier must qualify each complete assembly, including the paired adapter, pages 4 to 24 and 26 to 29. Report skipped tests and reasons.

Protect sockets, leads and switches in transit. Deliver each unit with supports, fasteners, guard and feet installed. Include a grounded cord, adapter, terminated leads and signed results. Verify fit and temperatures in the final configuration.
