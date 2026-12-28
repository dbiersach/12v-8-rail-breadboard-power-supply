# Rev 6 breadboard supply

Rev 6 is an unbuilt prototype for engineering review. The board takes isolated, regulated 12 V DC at J1 and supplies seven voltages with a common return. U12 controls the rise of the main input, and C71 and C72 delay the two inverters. J2 is the only output socket. The [Rev B load tester](../rev5_tester_revB/kicad/) requires a [test cable](#rev-b-test-cable). Never plug it directly into the board. Use the [Rev 6 theory guide](manual/Theory-of-Operation.md) or its [Rev 6 PDF](manual/Theory-of-Operation.pdf).

**Hold for engineering review before ordering.** The files specify a populated board. They do not establish stock, assembly acceptance, fixture compatibility, safety, a continuous rating or a finished instrument. There is no supplier quote. The supplier or an integrator must deliver a complete assembled and tested unit with no customer fabrication, fitting, rework or testing.

![Rev 6 from the component side](renders/rev6-3d-top.png)

## Fabrication and assembly data

| File | Purpose |
| --- | --- |
| [Gerber ZIP](jlcpcb/12v-3a-to-8rail-rev6-gerbers.zip) | Four copper layers, two masks, two silkscreens, front paste, profile, job file and separate PTH and NPTH drills |
| [BOM](jlcpcb/12v-3a-to-8rail-rev6-jlcpcb-bom.csv) | Per-board quantities, manufacturer part numbers and 56 LCSC codes |
| [Component placement list](jlcpcb/12v-3a-to-8rail-rev6-jlcpcb-cpl.csv) | 158 top placements with centers in mm and rotations in degrees |
| [KiCad project](kicad/12v-3a-to-8rail-rev6.kicad_pro) and [schematic](12v-3a-to-8rail-rev6-schematic.pdf) | KiCad 10 sources, local libraries and electrical reference |
| [Assembly locator](renders/assembly-locator.pdf) and [fabrication view](renders/assembly-top.svg) | Component side, jack on the left. Check pad 1 against the schematic and footprint. |
| [Copper plots](renders/copper-layers.pdf), [front](renders/board-top.png) and [rear](renders/board-bottom.png) | Layer review. The rear PNG looks from underneath. |
| [STEP assembly](12v-3a-to-8rail-rev6-board.step) and [oblique view](renders/rev6-3d-front-left.png) | Preliminary fit check. J1 has a generic jack body. U11 and U12 have RUN proxy bodies on custom RPW lands. Use the actual manufacturer drawings for fit and land inspection. |
| [IPC-D-356](verification/12v-3a-to-8rail-rev6-d356.net) and [schematic netlist](12v-3a-to-8rail-rev6-kicad-netlist.net) | Bare board electrical test reference and schematic connectivity |
| [Verification record](verification/release-checks.txt) and [LTspice study](simulation/ltspice/README.md) | Digital checks, model assumptions and unverified conditions |
| [Supplier test record](verification/supplier-test-record.md) | Blank inspection and qualification record for an assembled unit |

Only the three files in [jlcpcb](jlcpcb/) belong in the PCB and assembly upload fields. Keep the ZIP separate from the BOM and CPL. Do not mix revisions. The plots in [gerbers](gerbers/) are the unpacked archive. Consult the [JLCPCB assembly file guide](https://jlcpcb.com/help/article/advice-for-bom-and-cpl-files-preparation) and [via covering options](https://jlcpcb.com/help/article/pcb-via-covering) at quotation.

## Board and stencil requirements

- The profile spans 105 × 77 mm with corner cutouts. Specify 1.6 mm four-layer FR-4, ENIG, green mask and white legend. The job file targets 35 µm outer copper and 15.2 µm inner copper. The outer dielectric gaps are 0.2104 mm and the core is 1.065 mm. Confirm the supplier stack and thickness tolerances.
- Require filled and copper capped via-in-pad construction. The 16 plated 0.20 mm T1 via drills sit under U3, U4 and U7. Confirm treatment of the other 0.30 mm T2 vias and any process surcharge. Leave all component drills and three plated J1 slots open. H1 through H4 are 3.5 mm nonplated mounting holes. Gerber data alone cannot specify the filling process.
- The top stencil has paste for 155 surface mount parts. Each TPS259470ARPWR has 16 paste openings, including split apertures over pads 5 and 6. Check stencil thickness, bridging and voids by inspection and X-ray. The U3 exposed pad is GND. U4 and U7 exposed pads are −15V_PRE and −5V_PRE. U2, U5 and U6 tabs are +3V3_OUT, GND and −15V_PRE respectively.
- Fit and solder J1, SW1 and J2 as through-hole parts. Verify stock, orientation, process and any hand assembly charges at the supplier. No bottom placements. Leave R22 through R25 and C57 through C60 empty. TP1 through TP6 and SH1 through SH8 are bare pads. No shield cans are specified.
- Inspect C1, C19, C33, C47 and C64 polarity. C33 and C47 positives face GND. D15 pad 1 is the cathode on +12V_SW. D2 must be the bidirectional SMBJ13CA even though the generic SMB pattern has a bar. Inspect all rectifiers and LEDs. Do not substitute a unidirectional input TVS.

## Placement review

The [KiCad positions](verification/placement-kicad.csv) use the lower left auxiliary origin, positive Y upward. Gerbers and drill files share KiCad’s original origin. Verify registration against the outline, J1 slots, H1 to H4 and J2. The CPL applies the following center offsets in mm.

| Part | ΔX | ΔY | Rotation added |
| --- | --- | --- | --- |
| J1 | −3.000 | −2.325 | 0° |
| J2 | 0 | +10.160 | −90° |
| SW1 | 0 | −2.000 | 0° |
| U5 and U6 | −1.350 | 0 | 0° |
| U3 | 0 | 0 | −90° |
| LED1 through LED7 | 0 | 0 | 180° |

All other offsets are zero. The supplier must compare each library preview with the footprint pin map, including U11 and U12 pin 1, LED8 polarity and SW1 operation. From the component side J1 and SW1 face left and J2 opens to the right with pin 1 at the bottom. Check cable orientation and full engagement. No vendor preview, part reservation or DFM approval is on record.

## Rev B test cable

A Rev B tester plugged directly into J2 would leave the load bank floating. Even with all seven voltages correct at idle, a load could feed current into another output. The test supplier must provide and verify one reusable cable per test station. Quote the fixture separately from the per board price. No test cable is needed for normal breadboard use.

| Supply end | Tester end | Function |
| --- | --- | --- |
| J2 pins 1, 2, 3, 5, 6, 8, 9 | P2 pins 1, 2, 3, 5, 6, 8, 9 respectively | Seven separate outputs |
| J2.7 | P2.7 only | Meter reference at TST3 |
| J2.4 | P3 pins 1 through 4 together | Load return from TST10 |
| Cable terminal at J2.4 | Separate sense lead to P2.4 | TST6 measures the voltage on the cable side of the return contact |

The supplier sources a nine pin male plug for J2 and female connectors for P2 and P3, all on 2.54 mm centers. With components facing up, pin 1 is at the bottom of each row. Provide insulated leads, a rated branch connection at the J2.4 terminal, an insulated splice at P3, strain relief, pin 1 marks and a guide that prevents reversal or offset. Keep J2.7 separate from the return throughout the cable. Verify fit and continuity with power removed [before loading](manual/Theory-of-Operation.md#p49).

For breadboard use, J2.4 and J2.7 both connect to output ground. At the individual [test limits](manual/Theory-of-Operation.md#p5), positive rails alone could return 0.25 + 0.50 + 0.10 + 0.50 = 1.35 A. The negative rails alone could draw 1.10 A in the opposite direction. Both totals assume the shared limits also hold. [JLCPCB lists 3 A for J2](https://jlcpcb.com/partdetail/hanxia-HX_PM2_54_1x9P_WCY/C22438150). That catalog value cannot establish a safe current for a jumper, a breadboard strip or a group of adjacent loaded contacts. Qualify the full path, including uneven sharing and temperature rise, before release.

## Delivery and release conditions

| Responsible party | Work to include in the quote |
| --- | --- |
| PCB assembler | Source every BOM line, fabricate and electrically test the board, solder both assembly types, clean, inspect, X-ray hidden joints and supply inspection results. Confirm minimum quantities, parts charges and any sourcing or process exclusions. |
| Instrument integrator | Supply a certified isolated 12 V DC, 3 A adapter with 5.5 × 2.1 mm center positive plug, cable, strain relief and all insulating supports, mounting hardware, washers, spacers, screws and feet. Assemble and verify fit. Provide labeled output leads with insulated returns for the intended application. |
| Enclosure supplier or integrator | For an enclosed instrument, supply the [Hammond 1591XXSSBK](https://www.hammfg.com/files/parts/pdf/1591XXSSBK.pdf), measure the assembled hardware, dimension and machine openings, install the board and lid and check plug engagement and actuator clearance. Quote machining and finish separately. No cutout coordinates are authorized by the STEP model. |
| Test supplier | Provide the assembled [Rev B tester](../rev5_tester_revB/jlcpcb/) or an equivalent qualified fixture and run the [bench sequence](manual/Theory-of-Operation.md#p45). A Rev B fixture needs the [test cable](#rev-b-test-cable), its own connectors, two support bars, insulating spacers, feet, screws, washers, nuts, guard and three correctly oriented [masks](../rev5_tester_revB/mechanical/). Include installation and verification of all contacts and blocked switch positions. |

A separately delivered tester, alternative cases, guarded vents and heat sinks are optional and require separate prices. The qualified fixture and testing remain required. The costs of all items, minimum quantities, inspection, shipping and any extra operations remain unquoted. If a PCB assembler excludes any operation, a supplier must accept responsibility for that work before release.

1. **Review component margins.** Confirm that SW1 operates reliably at the divider current of about 27 µA. Specify the Yageo SR1206JR-7T1R5L for R56 ([C7084861](https://jlcpcb.com/partdetail/C7084861)). Check the [pulse study](simulation/ltspice/README.md#r56-pulse-rating) against the actual cable, source, contact bounce, repetition rate and board temperature. Review substitutions against the applicable pulse curve. Check J1 contact life, actual D2 clamping voltage, input slew rate, U12 transient thermal capacity, fast trip, reverse limits and overvoltage recovery. Use the [TPS25947 limits](https://www.ti.com/lit/ds/symlink/tps25947.pdf) for both polarities. With 12 V remaining on OUT, the absolute lower IN limit is −9 V over the full junction temperature range, or −10 V from −10 °C to 125 °C. A reversed 12 V plug violates either limit. Verify that rising and falling input slew rates stay below 100 V/µs and 10 V/µs respectively. Resolve any missing pulse rating or stock issue before assembly.
2. **Qualify the supply and fixture.** Use the [test sequence](manual/Theory-of-Operation.md#p45), including discharge before rewiring, no live mains work and no uncontrolled shorts. Require independent scope records of C64, TP1, TP3, current, rail sequence and shutdown. Check ripple valleys, loop stability, reverse feed, load steps, switching peaks, loss, inductor saturation at temperature and capacitor bias. Keep GND_IN separate from output ground except through L5. Retain protective earth.
3. **Record results before delivery.** Test unloaded and under each allowed mask, first in open air and then with the intended case fastened. Include the underside, jack and U12 in the thermal record. Stop for acceleration of heating, a component at 80 °C or a connector or accessible surface at 50 °C. Observe lower applicable limits. Require a signed test report with trace files, deviations, serial or build identification and a list of unperformed tests. These limits are provisional.

## Checking the design files

Use KiCad 10.0.9 with the project-local tables and standard libraries. Regenerate ERC and DRC with zone refill and schematic parity after any edit. Regenerate the PDFs, netlist, placement data, copper plots, Gerbers, drills, IPC file, STEP and BOM together. The [verification script](verification/verify_release.py) reads the saved files relative to its location. Run `python rev6/verification/verify_release.py` from the repository root with Python 3.10 or newer. It checks this exact revision and the saved reports. It cannot run supplier inspection or confirm an online placement preview.
