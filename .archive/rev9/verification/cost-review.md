# REV9 pricing for two fully populated open boards

JLCPCB lists **$685.34 USD** for five six-layer PCBs and two assembled units under Review Before Payment on December 30, 2026. This estimate excludes work that requires a separate quote. No payment or production approval accompanies the request.

| Item | USD |
|---|---:|
| Five PCBs including $33.00 engineering and $0.00 via covering | 166.96 |
| Two standard top-side assemblies | 291.38 |
| Merchandise | 458.34 |
| UPS Express Saver DDP | 62.13 |
| Customs duties and taxes | 160.43 |
| Duty and tax disbursement | 4.44 |
| Posted total | 685.34 |

The six-layer panel measures 185 × 125 mm with temporary tooling rails. Each finished board measures 185 × 115 mm. The quote specifies 1.6 mm Tg155 FR-4, 2 oz outer copper, 1 oz inner copper, ENIG, epoxy fill and copper caps. The $19.41 small-drill and $18.07 Kelvin test charges remain. Compared with the $512.86 REV8 PCB line, fabrication costs $345.90 less. The posted difference including freight and taxes is $475.35 against $1,160.69 for REV8. Both estimates precede custom work.

## Assembly and part quantities

The [quoted lines](quoted-parts.csv) match all 72 JLCPCB codes and 413 placements per board in the [BOM](../jlcpcb/19v-10rail-rev9-jlcpcb-bom.csv). JLCPCB quotes 1,369 pieces for 826 placements plus 543 extras. The [stock screen](stock-review.md) uses 397 estimated extras. Use the quoted quantities for pricing. Confirm manufacturer suffixes and allocation before purchase. No substitutions are authorized.

The assembly calculator lists setup at $25.75, stencil at $8.27, feeder loading at $105.40 and placement review at $0.45 per job. Ask which charges recur on a repeat run. Parts total $140.5954 for two boards. SMT labor costs $5.72, hand soldering $3.61, manual assembly $1.07 and packaging $0.51. The calculator displays $291.39 with rounded parts pricing. Using the unrounded parts total gives $291.3754, consistent with the $291.38 in order history.

The fitted R123 uses Yageo RT0603BRD07180RL at $0.0389 each. The [catalog comparison](../../rev8/verification/cost-review.md) lists RT0603BRE07180RL at $0.0313 with twice the temperature coefficient. At 20 quoted pieces, the hypothetical saving is $0.152 before fees. Keep the specified ±25 ppm/°C part.

## Unpriced work and release conditions

The calculator lists $2.32 for depaneling under advanced options. Confirm its inclusion in the final invoice. The [RFQ](../quotation/Rev9-turnkey-RFQ.md) requests separate pricing for eight C286230 heatsinks, 3M 8810, bonding, inspection and basic factory testing. Require written acceptance and prices for labor and fixtures. The board quote excludes adapters, cords, standoffs, jumpers and advanced testing.

Automatic parts placement approval is disabled. The PCB form has “Confirm Production file” set to “No.” The written request calls for a hold. Before payment, require a manual artwork hold with no automatic approval and inspect the final panel and placement overlay against the [checklist](../quotation/order-checklist.md). The preview uses JLCPCB's automatic coordinate alignment.
