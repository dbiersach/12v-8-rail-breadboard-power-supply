# REV10 six-layer stack and manufacturing checks

Use the [schematic](../19v-10rail-rev10-schematic.pdf), [layer plots](../renders/layers.pdf) and [Gerber package](../jlcpcb/19v-10rail-rev10-gerbers.zip) together. Specify a 185 × 115 mm routed profile, 1.6 mm FR-4, ENIG, 70 µm outer and 35 µm inner copper, green mask and white legend. Use epoxy filling, planarization and copper caps. Confirm the finished stack and copper thicknesses with JLCPCB before release. The dielectric thicknesses below are thermal model inputs, not a controlled impedance order.

| Copper layer | Copper thickness | Role | Nominal dielectric below |
|---|---:|---|---:|
| F.Cu | 70 µm | Components, switching paths and local power | 0.1500 mm |
| In1.Cu | 35 µm | GND and GND_IN zones with routing | 0.4250 mm |
| In2.Cu | 35 µm | Separate GND and GND_IN return and spreading zones | 0.1558 mm |
| In3.Cu | 35 µm | Separate GND and GND_IN return and spreading zones | 0.4250 mm |
| In4.Cu | 35 µm | +19V_BUS and GND_IN zones with routing | 0.1500 mm |
| B.Cu | 70 µm | Routing and heat spreading on the exposed underside | |

Copper and dielectric total 1.5858 mm before the two nominal 0.0071 mm mask coatings. The supplier must report actual core and prepreg thicknesses. Recalculate the thermal model if these differ materially. [JLCPCB fabrication capabilities](https://jlcpcb.com/capabilities/pcb-capabilities) describe the filled and plated via process.

The two central return layers follow the In1.Cu zone boundaries and connect through existing plated holes. Preserve the separation of GND_IN and GND at L5. Do not extend a common ground plane over both nets. Verify current return continuity and the input filter on the processed files. Keep the U4 and U6 exposed pads on -15V_REG and -12V_REG. Check clearance to each return plane and check hardware isolation.

The [fabrication files](../jlcpcb/19v-10rail-rev10-gerbers.zip) define the wider J6 routes and the ground vias at C324 and C325. Check mask, paste and the return paths against the processed supplier plots. Verify startup, feedback stability, switching ripple, asymmetric loads and protection with the [bench guide](../output/pdf/Rev10-Bench-Test-Guide.pdf).

The [LM76003 surface model](thermal/Rev10-LM76003-surfaces.pdf) uses the Rev 10 copper plots. Compare U4, U6, U12, the converter rows, four switches and rear copper under identical loads and ambient conditions.
