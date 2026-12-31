# REV9 six-layer stack and manufacturing checks

Use the [schematic](../19v-10rail-rev9-schematic.pdf), [layer plots](../renders/layers.pdf) and [Gerber package](../jlcpcb/19v-10rail-rev9-gerbers.zip) together. Specify a 185 × 115 mm routed profile, 1.6 mm FR-4, ENIG, 70 µm outer and 35 µm inner copper, green mask and white legend. Use epoxy filling, planarization and copper caps. Confirm the finished stack and copper thicknesses with JLCPCB before release. The dielectric thicknesses below are thermal model inputs, not a controlled impedance order.

| Copper layer | Copper thickness | Role | Nominal dielectric below |
|---|---:|---|---:|
| F.Cu | 70 µm | Components, switching paths and local power | 0.1500 mm |
| In1.Cu | 35 µm | GND and GND_IN zones with routing | 0.4250 mm |
| In2.Cu | 35 µm | Separate GND and GND_IN return and spreading zones | 0.1558 mm |
| In3.Cu | 35 µm | Separate GND and GND_IN return and spreading zones | 0.4250 mm |
| In4.Cu | 35 µm | +19V_BUS and GND_IN zones with routing | 0.1500 mm |
| B.Cu | 70 µm | Routing and heat spreading under four insulated bonds | |

Copper and dielectric total 1.5858 mm before the two nominal 0.0071 mm mask coatings. The supplier must report actual core and prepreg thicknesses. Recalculate the thermal model if these differ materially. [JLCPCB fabrication capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) describe the filled and plated via process.

The two central return layers follow the In1.Cu zone boundaries and connect through existing plated holes. Preserve the separation of GND_IN and GND at L5. Do not extend a common ground plane over both nets. Verify current return continuity and the input filter on the processed files. Keep the U4 and U6 exposed pads on -15V_REG and -12V_REG. Check clearance to each return plane and keep heatsinks electrically isolated.

The original four copper artwork layers match REV8 in order on F.Cu, In1.Cu, In4.Cu and B.Cu. The two solder masks, top paste, outline, drilled holes, routing commands for slots, IPC-D-356 records and all placement coordinates match. These comparisons omit file headers. Identical artwork does not establish identical impedance, noise or filter response. Verify startup, feedback stability, switching ripple, asymmetric loads and protection with the [bench guide](../output/pdf/Rev9-Bench-Test-Guide.pdf).

The open-board model estimates surface temperatures from the actual copper plots and REV8 electrical losses. It gives no credit for conduction through the epoxy. Compare measurements at U12, U5, U17, U18, the four switches and the heatsink bases under the same load and ambient conditions.
