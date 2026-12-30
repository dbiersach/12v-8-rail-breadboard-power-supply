# REV8 underside heatsinks for two engineering prototypes

**Required manual assembly by JLCPCB.** Confirm sourcing, the bonding process, fixture support, pricing and inspection in writing before accepting the build. Stop if either material or the work is unavailable. No fan, loose parts, substitutions or customer installation. Use [JLCPCB secondary processing](https://jlcpcb.com/help/article/introduction-smt-mechanical-assembly-components) and select **Advanced Options > PCBA remark > Yes**. Include the following instruction.

> Install four XSD1690-058 (C286230) per PCB with single-layer 3M 8810 insulating thermal transfer tape on the underside after soldering. Use the REV8 bonding drawing and heatsink positions. No holes or solder for HS1 to HS4. Confirm material, process, retention and insulation before build. Return page 25 for each board before powered tests. Hold for engineering review if unsupported.

## Materials and placement

| Per board | Required supply and operation |
|---|---|
| 4 | [XSD XSD1690-058, C286230](https://jlcpcb.com/partdetail/C286230), 14 × 14 × 10 mm nominal, flat base and pin fins. Verify the [dimensioned drawing](https://datasheet.lcsc.com/datasheet/pdf/22497e17c59d832a190246c1e5161e64.pdf?productCode=C286230) and lot. |
| 4 | [3M 8810](https://multimedia.3m.com/mws/media/122119O/3m-thermally-conductive-adhesive-transfer-tape-88xx-series-tds.pdf?fn=78690099987.PDF), 0.25 mm nominal, one factory-cut full-base piece per sink. Match the actual flat base. Keep adhesive within its perimeter. |
| 1 set | Production support fixture, alignment tooling, qualification coupons, installation, photos, inspection, retention evidence and packaging. Include spares and process losses in the quote. |

The [bonding drawing](REV8-bonding.pdf) controls placement. Use the [coordinate file](heatsink-positions.csv) only for mechanical installation. With the bottom facing the observer and J1 on the right, measure X from the left and Y from the bottom. The [assembled STEP](REV8-four-heatsinks.step) and [underside view](../renders/rev8-underside-angle-heatsinks.png) show approximate envelopes. The STEP simplifies fin tips and corner radii and excludes the guard. HS3 and HS4 sit 6 mm toward the top edge from U18 and U17. Preserve the back legend.

## Process and acceptance

1. Before fabrication, confirm a planar, sealed bond surface at all four positions. Review all vias under the bases. Preserve required filled and copper-capped vias, intact solder mask and electrical isolation. Identify any additional filling, capping or tooling cost. No ink, added order code, label, pad opening, exposed copper, solder or protrusion may enter a bond. Do not scrape the mask.
2. Complete soldering, cleaning, optical inspection and X-rays before bonding. Confirm that the approved process is compatible with the cured mask and the sink finish. Follow the 3M data sheet for preparation, temperature, pressure and dwell. Support the populated PCB in a fitted nest that avoids loads on components, joints and fins. Do not bend the PCB.
3. Use one continuous tape layer, remove both liners and avoid trapped air. Position each center within ±0.5 mm per axis, edges parallel within 1°, fins facing away from the PCB. Verify full seating, no rocking or lifted edges, no excessive pressure on parts and no electrical path to another sink or conductor. The finish and solder mask alone cannot guarantee insulation.
4. Qualify the unsupported downward bond on representative coupons with the same solder mask, topography and finish. Submit retention limits, dwell, hot aging, thermal cycling and transport tests for approval before production. Verify electrical isolation using an approved low-energy fixture with a reliable contact to the metal. An oxide surface can give a false open reading. Do not puncture the board mask. Reject any detached, moving or electrically connected sink. The supplier must resolve failures before shipment.
5. Keep all four heatsinks behind a ventilated insulating barrier designed to contain a detached sink. Allow a nominal 32 mm from PCB underside to the nearest obstruction below the fins. Maintain at least 20 mm clear from the lowest fin after tolerances and deflection. Protect against finger access and contact with conductors. Provide isolated sensor access beside the bases without disturbing the bonds. Verify stability and shipping protection with the taller supports.
6. Return photos before and after bonding, lot traceability, actual centers, clearances and the test evidence on [page 25](../output/pdf/Rev8-Bench-Test-Guide.pdf) per serial number. Complete the unpowered checks before page 3. The supplier performs both factory voltage screens. Advanced performance testing remains outside the factory quote.
