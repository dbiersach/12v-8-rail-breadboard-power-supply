# REV8 mounting on an open bench

Use four equal **M3 standoffs with 35 mm bodies** per board. The [non-plated drill file](../gerbers/19v-10rail-rev8-NPTH.drl) specifies four unthreaded 3.5 mm holes on 173 × 103 mm centers, 6 mm from each adjacent edge. M4 studs do not fit. The [bonding drawing](REV8-bonding.pdf) shows the underside and the four heatsinks. The board order excludes the supports and accessories.

## Hardware for two boards

The [Hxchen M3 × 35 mm + 6 mm pack](https://www.amazon.com/Hxchen-Female-Thread-Standoff-Spacer/dp/B083GLFDQF) lists 20 brass posts, 5 mm across the flats. The male stud passes through the PCB from below. Its 6 mm length adds no height under the board. The pack lists only the posts.

| Item | Per board | Pair |
|---|---:|---:|
| Male-female M3 standoff | 4 | 8 |
| Matching standard M3 hex nut | 4 | 8 |
| Thin insulating M3 washers, one on each face | 8 | 16 |

For brass posts, use thin nylon washers (about 0.5 mm thick and 7 mm outside diameter). Verify full nut engagement with the actual board and washer thicknesses. Use a stable, nonconductive, nonslip surface. Keep metal fasteners clear of all conductors. The mounting holes provide no ground connection.

## Fit before applying power

1. Follow [page 1 of the guide](../output/pdf/Rev8-Bench-Test-Guide.pdf#page=1). Disconnect all sources, verify discharge and allow the board to cool. Inspect all bonds and account for every piece of hardware.
2. Place one washer above the brass shoulder, pass the stud upward, then fit the top washer and nut. Keep the flat female end down. Tighten evenly without bending the board. Check that the fittings clear pads, components and solder joints on both sides.
3. Allow 10 mm for each sink and 0.25 mm for its tape. A 35 mm body leaves 24.75 mm nominal clearance before washers. Check **at least 20 mm** from the lowest fin to the bench after mounting. This is the project's airflow allowance. The numerical model does not predict airflow from height.
4. Check for rocking, sliding and tipping under normal connector forces while unpowered. Verify isolation of the hardware. Keep both faces clear of tools, wires and fingers during operation. Stop and isolate for a loose support, displaced sink or any sign of contact.

The owner installs the standoffs. No enclosure or fan is fitted. The separate 19 V GST90A19-P1M and grounded US cord remain necessary for normal operation. Use properly rated terminated leads for loads. The supplier uses its own bench fixture and returns the bond record and electrical screen. Check actual temperatures, accessible conductors, short-circuit risk and stability on both boards before considering student access. Standoffs provide clearance only.
