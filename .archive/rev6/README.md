# Rev 6 breadboard supply | 19 V input

**Engineering prototype. Hold for review.** The board has eight voltage outputs with a simultaneous design target of 500 mA each. Eight LMR36520FADDAR stages feed the outputs from the protected bus. The 150 × 100 mm board uses a passive aluminum heat sink. In 30 °C still air, the higher-loss model estimates a 48.3 °C hot spot with the middle cooling assumptions and 56.5 °C with weak cooling. A 6 W stress case reaches 67.5 °C with weak cooling. No continuous rating applies until a supplier qualifies the hardware. **The supply can restart automatically after cooling.**

[Turnkey quotation package](quotation/Rev6-turnkey-RFQ.zip) · [Scope and acceptance criteria](quotation/Rev6-turnkey-RFQ.pdf) · [Price schedule](quotation/price-schedule.csv)

![Component side of the 19 V prototype](renders/rev6-3d-angle.png)

Use an isolated, regulated 19 V, 3.42 A (65 W) source with a 5.5 × 2.5 mm center-positive plug. Never connect 19 V to the 12 V supply. With the components up and J1 on the left, J2 runs from +15 V at the top to -15 V at the bottom. Only pin 5 is ground. The [theory guide](manual/Theory-of-Operation.md) and [PDF](manual/Theory-of-Operation.pdf) cover current paths, limits and supplier tests.

## Design files

| File | Purpose |
|---|---|
| [KiCad 10 project](kicad/19v-8rail-rev6.kicad_pro), [schematic](19v-8rail-rev6-schematic.pdf) and [netlist](19v-8rail-rev6-kicad-netlist.net) | Open with KiCad 10 standard libraries and the local library tables. The board embeds its footprints. |
| [STEP model](19v-8rail-rev6-board.step), [top](renders/rev6-3d-top.png) and [bottom](renders/rev6-3d-bottom.png) | Component bodies include generic proxies. Verify clearances and plug reach on actual supplier samples. |
| [Assembly drawing](renders/assembly-locator.pdf), [SVG](renders/assembly-top.svg) and [copper](renders/copper-layers.pdf) | Compare component orientation and paths on all four layers. |
| [Fabrication ZIP](jlcpcb/19v-8rail-rev6-gerbers.zip), [BOM](jlcpcb/19v-8rail-rev6-jlcpcb-bom.csv) and [placements](jlcpcb/19v-8rail-rev6-jlcpcb-cpl.csv) | For quotation and engineering review only. The supplier must confirm parts and rotations. |
| [Heat sink](renders/rev6-3d-sink.png), [drawing](mechanical/passive-cooling.pdf), [one-piece STEP](mechanical/rev6-heat-sink.step), [machining profile](mechanical/sink-profile.dxf), [thermal pads](mechanical/pad-centers.csv) and [parts](mechanical/integration-bom.csv) | The STEP model shows the plate, twelve fins and eleven insulating pads. The integrator supplies and installs all hardware. |
| [PCB assembly requirements](jlcpcb/README.md) | Fabrication options, placement checks and supply status |
| [Checks](verification/release-checks.txt), [ERC](verification/erc.rpt), [DRC](verification/drc.rpt) and [test record](verification/supplier-test-record.md) | Design checks and blank supplier acceptance record |
| [LTspice](simulation/ltspice/) | Behavioral models, trace samples and calculated heat estimates |

## Rev B test cable

Direct mating puts P2.4 and P2.7 on live rails. The supplier must furnish and verify a keyed, labeled adapter. Route J2.1, .2, .3, .6, .7, .8 and .9 to P2.1, .2, .3, .5, .6, .8 and .9 respectively. At J2.5 split the cable-side ground into separate P2.4 and P2.7 sense leads and a current lead to all four P3 contacts. The sense leads share the J2 contact drop. Keep J2.4 insulated for the legacy profiles. The supplier needs a separate eight-channel fixture with its return at J2.5 for the full test.

## Supplier scope

The board quote must cover four-layer fabrication, electrical test, filled and copper-capped vias in pads, 234 surface-mount parts, three soldered through-hole connectors or controls, inspection and rework. Confirm the finished J1 slots and distinguish them from vias. The placement origin is the bottom left in millimeters. Relative to KiCad positions, J1 shifts by (-2.95, -2.35) mm to the pad extent center, J2 by (0, +10.16) mm and SW1 by (0, -2) mm. J2 rotates -90° and green indicators rotate 180°. Require a supplier overlay check of pin 1, polarity, package variants, thermal lands and paste apertures before approval.

The integrator must quote the adapter and cord, input qualification, the machined heat sink, dielectric pads, guards, labels, insulating spacers, fasteners, feet, leads, installation and documented electrical and thermal acceptance. Include masks, guards, support bars and the adapter cable if using Rev B. Test fixtures belong in the supplier's verification cost. Quote a separate customer tester only as an option. Supplier acceptance, part reservations, tooling, assembly surcharges, testing costs and delivery terms remain open. No customer fabrication, fitting, soldering or testing is part of the plan.
