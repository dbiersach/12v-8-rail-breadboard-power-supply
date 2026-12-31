# REV10 mounting on an open bench

Use four equal **M3 standoffs with 35 mm bodies** per board. The [fabrication ZIP](../jlcpcb/19v-10rail-rev10-gerbers.zip) specifies four unthreaded 3.5 mm holes on 173 × 103 mm centers, 6 mm from each adjacent edge. M4 studs do not fit. Use the [underside view](../renders/rev10-3d-bottom.png) and [board STEP](../19v-10rail-rev10-board.step) to check clearance. The supplier sources and installs the [complete hardware list](integration-bom.csv). Submit guard, base and fastener drawings for approval before fabrication.

## Hardware for two boards

The [Hxchen M3 × 35 mm + 6 mm pack](https://www.amazon.com/Hxchen-Female-Thread-Standoff-Spacer/dp/B083GLFDQF) lists 20 brass posts, 5 mm across the flats. The male stud passes through the PCB from below. Its 6 mm length adds no height under the board. The pack lists only the posts.

| Item | Per board | Pair |
|---|---:|---:|
| Male-female M3 standoff | 4 | 8 |
| Matching standard M3 hex nut | 4 | 8 |
| Thin insulating M3 washers, one on each face | 8 | 16 |

For brass posts, use thin nylon washers (about 0.5 mm thick and 7 mm outside diameter). Verify full nut engagement with the actual board and washer thicknesses. Use a stable, nonconductive, nonslip surface. Keep metal fasteners clear of all conductors. The mounting holes provide no ground connection.

## Supplier inspection before applying power

1. Follow [page 1 of the guide](../output/pdf/Rev10-Bench-Test-Guide.pdf#page=1). Disconnect all sources, verify discharge and allow the board to cool. Inspect both faces and account for every piece of hardware.
2. Place one washer above the brass shoulder, pass the stud upward, then fit the top washer and nut. Keep the flat female end down. Tighten evenly without bending the board. Check that the fittings clear pads, components and solder joints on both sides.
3. Keep the gap below the board open for natural convection. Measure the distance from the lowest soldered lead to the bench. Allow for the board thickness, washers and actual pin projection. A 35 mm standoff sets the nominal board height. The thermal model does not derive airflow from this height.
4. Check for rocking, sliding and tipping under normal connector forces while unpowered. Verify isolation of the hardware. Keep both faces clear of tools, wires and fingers during operation. Stop and isolate for a loose support, loose fastener or any sign of contact.

The supplier fastens the posts to the insulating base and installs nonslip feet and a ventilated guard. Verify stud engagement, access to the sockets and protection against contact with hot or live parts. No enclosure or fan is fitted. The separate 19 V GST90A19-P1M and grounded US cord remain necessary for normal operation. Use properly rated terminated leads for loads. The supplier uses its own bench fixture and returns the underside inspection record and electrical screen. Check actual temperatures, accessible conductors, short-circuit risk and stability on both boards before considering student access. Standoffs provide clearance only.
