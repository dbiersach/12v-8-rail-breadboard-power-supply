# Cost of two complete Rev 8 supplies

The planning subtotal is **$683 to $983 for two boards and accessories**, including a $1.95 heatsink allowance. The full price remains open. Add the required 3M 8810, die cutting, bonding, inspection, extra support height, qualification, any extra via treatment, freight, duties, taxes and custom fixtures. The assembled electronics account for about $431 to $541. JLCPCB has yet to confirm the assembled price, test coverage, delivery of accessories or installation of protective hardware. These figures use US dollars and the December 30, 2026 public parts listings. No stock is reserved.

## JLCPCB Standard assembly for two boards

| Cost for the pair | Basis | USD |
|---|---|---:|
| Material | 826 fitted components plus 397 estimated extras | 137.48 |
| Lot setup | Setup 25.56, stencil 8.21, through-hole labor setup 3.58, placement review 0.45 | 37.80 |
| Feeder loading | 72 groups at 1.53 | 110.16 |
| Production supports | Two fixtures at 8.21 | 16.42 |
| Basic test engineering | One setup | 16.00 |
| Assembly, inspection and packing | Two boards, details below | 18.65 |
| Basic functional test time | 15 minutes each at 8 per hour, both screens combined | 4.00 |
| Bare PCB lot | Four layers, 185 × 115 mm, ENIG, 2 oz outer copper, filled and capped vias | 90 to 200 |
| **Two populated boards with a factory screen** | **About $215 to $270 each before rounding the lot** | **431 to 541** |

U19 and C93 use two existing feeder groups. At current quantity prices, the four additional placements for a pair cost 2 × ($0.1098 + $0.0042) = $0.2280 in material. Sixteen additional surface-mount joints cost about $0.026 for the pair. These charges cover the electrical assembly.

### Four required heatsinks per unit

[JLCPCB C286230](https://jlcpcb.com/partdetail/C286230) lists XSD1690-058 at $0.1947 each. Eight fitted parts cost $1.5576. With two listed extras, ten cost $1.9470. Confirm the manual assembly allowance and any minimum purchase. The $431 to $541 electronics subtotal excludes this mechanical item. The $250 to $440 accessory allowance excludes the four bonds and any extra support height.

Request separate one-time prices for the support fixture, cutting tooling, process development and coupon qualification. Recurring prices must cover sinks, tape, installed labor, inspection, retention, taller supports and packing. A preorder minimum of 47, if required, would cost $9.15 in sink material instead of $1.95 at the listed unit price. Catalog support for wave soldering does not confirm the adhesive process. The [mechanical requirements](../mechanical/heatsink-bonding.md) control. No supplier has confirmed the installed price.

The [parts worksheet](two-board-cost.csv) includes the quantity break, stock, assembly method, loss count and catalog link for each part. The calculation adds the listed loss once per group to twice the fitted quantity. A separate preorder minimum can apply when parts need advance purchase. The 72 listings cover the modeled quantities. See the [stock comparison](stock-review.md) and [coverage by part](stock-coverage.csv). The FOJAN pair at R250 and R251 costs $0.21 for the two boards including three extras. Check allocation, packaging multiples and attrition again at quotation.

The [Standard rate table](https://jlcpcb.com/help/article/pcb-assembly-price) gives the basis for the $180.38 in lot charges including test engineering. Setup and feeder charges can recur on each order. The remaining $22.65 for two boards covers the following operations.

- Allow 1,136 numbered surface-mount lands at $0.0016 per joint per board. Use the $0.0164 manual joint rate as a placeholder for 27 numbered through-hole joints. Confirm wave pricing, SW2 anchors, panel requirements and any handling fee.
- Allow four X-ray sites per board at $1.64 each for U4, U6, U11 and U12. Allow $0.50 plus $0.00003 per square centimeter for each 212.75 cm² board.
- The [functional test service](https://jlcpcb.com/help/article/functional-test-service) needs a separate quote. Budget for pages 1 through 3 of the [unit record](../output/pdf/Rev8-Bench-Test-Guide.pdf) with existing equipment, including two copies of page 3 per board. The time estimate assumes both screens fit into 15 minutes total per board. An extra 15 minutes per board adds $4 to the pair at this rate. Production supports do not provide electrical test connections.

The guard allowance assumes ventilated protection on both faces, including underside and edge access. Confirm the cost of barriers and access checks with the supplier. Additional tooling or testing is unpriced. The $90 to $200 fabrication range carries the same allowance as Rev 7, including unused bare boards. A supplier panel quote, extra test tooling, an assembly minimum above two or a change in copper, mask or via process can change the total. The [Rev 7 estimate](../../rev7/verification/cost-review.md) for a pair was $406 to $516 including a shorter test. The estimates use different catalog snapshots.

## Required for two finished units

| Additional cost for both units | USD allowance |
|---|---:|
| Two Mean Well GST90A19-P1M adapters and two grounded US NEMA 5-15P to IEC C13 cords | 80 to 140 |
| Thirty terminated, insulated and color-coded leads including ten returns | 20 to 40 |
| Two machined guards with installed spacers, fasteners, labels, feet and fit inspection | 100 to 180 |
| One-time drawing, machining setup and integration planning | 50 to 80 |
| **Additional budget** | **250 to 440** |

The [Mean Well GST90A19-P1M](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF) is the required external 19 V, 4.74 A, 90 W adapter. [Newark](https://www.newark.com/mean-well/gst90a19-p1m/adaptor-ac-dc-19v-4-74a/dp/44AC5185) lists $35.75 each. A [Same Sky AC-C13 NA cord](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/AC-C13-NA/3479176) at $5.89 each brings the retail comparison to $83.28 for two complete adapter sets. These references fall within the $80 to $140 allowance. Do not add them to the total a second time. JLCPCB must quote sourcing, plug inspection and both factory voltage screens. The price comparison does not authorize a separate purchase.

These are planning allowances. The [installation list](../mechanical/integration-bom.csv) defines the scope. JLCPCB must identify the exact parts it can source and install, confirm [mechanical assembly](https://jlcpcb.com/help/article/introduction-smt-mechanical-assembly-components) and quote both finished units. Hold the design if any required item would ship loose for customer installation. The owner performs the advanced tests. The estimate excludes an optional load tester, qualification labor, redesign and custom test equipment.

## R122 and R123 at U13

The [divider study](../simulation/ltspice/asymmetry/README.md) uses 0.1% thin-film parts. At 0.600 V, opposing 1% tolerances can increase the target magnitude by 56 mV before reference error. Opposing 0.1% tolerances contribute about 5.5 mV. The extra precision protects the small margin at the ends of the jumpers.

| 0603 SMT pair | Stock, lower / upper | Unit prices | Pair material for two boards with losses |
|---|---:|---:|---:|
| [TNPW060339R0BEEA](https://jlcpcb.com/partdetail/C4311743) and [RT0603BRD07180RL](https://jlcpcb.com/partdetail/C705730) | 640 / 10,667 | $0.0987 / $0.0388 | 4 and 10 pieces, $0.7828 fitted pair |
| [TNPW060339R0BEEA](https://jlcpcb.com/partdetail/C4311743) and [RT0603BRE07180RL](https://jlcpcb.com/partdetail/C705816) | 640 / 3,292 | $0.0987 / $0.0313 | 4 and 10 pieces, $0.7078 with ±50 ppm/°C at R123 |
| [RT0603BRE0739RL](https://jlcpcb.com/partdetail/C861875) and [RT0603BRE07180RL](https://jlcpcb.com/partdetail/C705816) | 16 / 3,292 | $0.0287 / $0.0313 | 8 and 10 pieces, $0.5426 |
| [0603WAF390JT5E](https://jlcpcb.com/partdetail/C23154) and [0603WAF1800T5E](https://jlcpcb.com/partdetail/C22828) | 54,132 / 1,999,683 | $0.0019 / $0.0015 | 12 each, $0.0408, 1% |
| [RT0603BRD0739RL](https://jlcpcb.com/partdetail/C861370) and [RT0603BRD07180RL](https://jlcpcb.com/partdetail/C705730) | 5 / 10,667 | $0.0352 / $0.0388 | 10 each, $0.7400, short five 39 Ω parts |

JLCPCB lists both fitted parts for SMT placement. At R123, two placements and eight estimated extras cost $0.3880. The ±25 ppm/°C part costs $0.0750 more per order than the ±50 ppm/°C alternative. Both use one feeder and the same two pads. The tighter grade halves R123’s drift allowance and has more listed stock. A separate preorder of C705730 could require 292 pieces.

At R122, the Vishay and Yageo options differ in stock and drift. The lot requires two fitted parts plus two for estimated loss. The 640 listed pieces cover 160 such lots. The Yageo C861875 listing covers two lots of eight. Neither listing reserves stock. Compared with C861875 at R122 alone, the Vishay part adds $0.1652 per pair of boards with no extra feeder or joint charge. Its temperature coefficient of ±25 ppm/°C halves the R122 drift allowance. The supplier checks both reel IDs and the land pattern during setup. Confirm allocation before release. A separate preorder could require 117 pieces of C4311743.

The lower-cost 1% pair leaves too little voltage margin. The 25 ppm/°C Yageo C861370 lacks enough stock for assembly losses. JLCPCB also lists [FH TD03G39R0BT](https://jlcpcb.com/partdetail/C657309) at $0.0359 with no stock and [KOA RN731JTTD39R0B25](https://jlcpcb.com/partdetail/C186362) at $0.2044 with no stock in the assembly check. The estimate excludes extra qualification time.

## R55 and the input protection limit

The [5.36 kΩ resistor](https://jlcpcb.com/partdetail/C25973) costs $0.0192 for two boards including ten estimated extras. The same footprint, placement count and number of feeder loads apply. The 6.04 kΩ comparison costs $0.0228 on the same basis. The $0.0036 saving rounds to zero cents.

| 0603 option | Listed stock | Price each | Limit at 90% response and 102% resistance | Assessment |
|---|---:|---:|---:|---|
| [0603WAF6041T5E](https://jlcpcb.com/partdetail/C25977) | 53,457 | $0.0019 | 2.630 A | Below modeled low-line demand |
| [0603WAF5601T5E](https://jlcpcb.com/partdetail/C23189) | 524,995 | $0.0020 | 2.836 A | Below modeled demand with added losses |
| [0603WAF5491T5E](https://jlcpcb.com/partdetail/C23069) | 4 | $0.0029 | 2.893 A | Insufficient stock including losses |
| [0603WAF5361T5E](https://jlcpcb.com/partdetail/C25973) | 39,761 | $0.0016 | 2.963 A | Selected, 117 mA margin in loss.cir |
| [0603WAF5101T5E](https://jlcpcb.com/partdetail/C23186) | 11,245,079 | $0.0014 | 3.114 A | Reusing a feeder saves about $1.55 but raises the high-limit case to 3.962 A near the 4 A choke rating |

See the [input current study](input-margin.md) for the high-side limits and remaining checks. Cost differences use unrounded lot prices.

## Four 10 µH converter inductors per board

Eight [MWSA1004S-100MT](https://jlcpcb.com/partdetail/C408487) cost $2.2936 for both boards, including zero listed losses. Eight [MWSA1005S-100MT](https://jlcpcb.com/partdetail/C17700185) cost $2.5384. The 1004S saves $0.2448 per order and $0.1224 per board. Feeder, placement and joint counts are identical. This comparison excludes qualification labor. L7 uses [MWSA1205S-100MT](https://jlcpcb.com/partdetail/C408516) at $0.5612 per board. See the [stock comparison](stock-review.md) and [current estimates](inductor-review.md).

## Six 15 µH inductors per board

Twelve [Sunlord MWSA1004S-150MT](https://jlcpcb.com/partdetail/C151872) cost $2.8104 for the pair. JLCPCB lists no extra loss for this line. The [1005S alternative](https://jlcpcb.com/partdetail/C17700186) costs $3.3948 for twelve. The 1004S saves $0.5844 per order of two boards with the same number of feeders, placements and joints. See the [fit and current calculations](inductor-review.md). No extra qualification labor or tooling is included.

## Material choices for this lot

The [selection record](selection.csv) covers each group. The figures below compare parts for two boards including listed losses. Candidates have no substitution approval. A different package, divider, thermal layout or control mode requires a separate cost and qualification review.

| Fitted choice | Candidate and listed stock | Decision |
|---|---|---|
| 11 HCTL [PM254-1-03-W-8.5](https://jlcpcb.com/partdetail/C2897385) for $1.07 | 13 [2.54-1*3PFemale](https://jlcpcb.com/partdetail/C146243) for $0.88, stock 31,125, or 13 [PM2.54-1*3](https://jlcpcb.com/partdetail/C5116529) for $1.04, stock 9,178 | The right-angle socket keeps insertion at the edge and conductors recessed. Both cheaper choices face up. |
| 16 LMR51420XFDDCR for $16.57 | 16 [LMR51430XFDDCR](https://jlcpcb.com/partdetail/C5219260) for $15.89, stock 3,778 | The 3 A alternative saves $0.68 for the pair before qualification. Retain the 2 A part until inverting startup, control, noise and losses pass review. |
| Four LM76003RNPR for $12.75 | Four [LMR36520FADDAR](https://jlcpcb.com/partdetail/C1858395) for $11.14, stock 5 | Keep the 60 V devices and footprint on the two largest negative spans. Potential material savings of $1.62 cannot cover new routing, support parts and qualification. |
| 20 INA214CIDCKR for $17.51 | 20 [INA214AIDCKR](https://jlcpcb.com/partdetail/C105240) for $12.93, stock 23,380 | Pay $4.58 for the 0.5% versus 1% [gain error limit](https://www.ti.com/lit/ds/symlink/ina210.pdf) over the specified interval. Check offset at the lowest setting independently. |
| Six TLV1704AIPWR for $9.77 | 20 [TLV1701AIDBVR](https://jlcpcb.com/partdetail/C130035) for $14.95, stock 4,652 | Quad packages save $5.19 in parts and 14 placements across two boards. |
| Two OPA333AIDBVR for $2.16 | Two [OPA333AIDBVT](https://jlcpcb.com/partdetail/C2057352) for $3.50, stock 493 | The cheaper packaging option saves $1.34. |

Two [TPS26630RGER](https://jlcpcb.com/partdetail/C1850276) cost $23.79. Any replacement must preserve reverse control, shutdown, current limiting and heat spreading. The listed choices remain provisional until electrical margins, soldering, operating temperature, reliability and stock pass review. The comparisons do not establish a market-wide minimum.
