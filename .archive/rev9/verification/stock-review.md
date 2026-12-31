# Rev 9 component availability for two assembled supplies

The [REV9 quote](quoted-parts.csv) lists 543 extra pieces across the 72 matched lines. Use that file for purchase quantities and the [cost review](cost-review.md) for fees. The coverage figures below use catalog estimates.

The REV8 JLCPCB stock snapshot for the identical parts lists enough stock for all 72 [BOM lines](../jlcpcb/19v-10rail-rev9-jlcpcb-bom.csv) on December 30, 2026. The INA214CIDCKR has the lowest coverage at 132 complete lots. The 15 µH Sunlord C151872 has 10,128 pieces available for 844 complete lots of twelve. The [quotation request](../quotation/Rev9-turnkey-RFQ.md) calls for confirmation of the exact parts. The stock table does not establish a reservation. Confirm allocation before purchase.

The [ranked worksheet](stock-coverage.csv) lists every reference, JLCPCB part number, placement method, price and stock count. Each board takes 405 surface-mount and eight wave-soldered parts. For each line, add the listed loss once to twice the fitted quantity, then divide stock by that total and round down. This yields 826 fitted parts and 397 estimated extras. It assumes separate two-board orders. A larger order can have different loss allowances and prices. [Preorder minimums](two-board-cost.csv) apply separately if sourcing requires them.

## Separate mechanical allocation

[JLCPCB C286230](https://jlcpcb.com/partdetail/C286230) lists 855 XSD1690-058 heatsinks. Two supplies require eight plus a provisional two extras. These parts have a flat base and fit the checked rear clearances. The 12 mm thermal comparison does not establish a purchasable JLCPCB assembly. The [14 mm installation](../mechanical/heatsink-bonding.md) requires written acceptance of the secondary operation, 3M 8810 sourcing, tooling, qualification and inspection. Neither the 72 electrical lines nor their feeder fees include these items. The tape price and availability through JLCPCB remain unconfirmed.

## Parts with the least coverage

This table includes parts with fewer than 250 two-board lots available or fewer than 2,000 pieces. These cutoffs help rank the review. They do not predict a shortage. Quantities include estimated losses. Costs are US dollars for both boards.

| Fitted part and JLCPCB listing | Stock | Needed | Complete lots | Material USD |
|---|---:|---:|---:|---:|
| [INA214CIDCKR](https://jlcpcb.com/partdetail/C2058326) | 2,656 | 20 | 132 | 17.5060 |
| [LM76003RNPR](https://jlcpcb.com/partdetail/C470958) | 539 | 4 | 134 | 12.7548 |
| [TNPW060339R0BEEA](https://jlcpcb.com/partdetail/C4311743) | 640 | 4 | 160 | 0.3948 |
| [LMR51420XFDDCR](https://jlcpcb.com/partdetail/C5752071) | 3,428 | 16 | 214 | 16.5968 |
| [TLV1704AIPWR](https://jlcpcb.com/partdetail/C181596) | 1,732 | 6 | 288 | 9.7674 |
| [TPS26630RGER](https://jlcpcb.com/partdetail/C1850276) | 1,022 | 2 | 511 | 23.7882 |
| [MWSA1205S-100MT](https://jlcpcb.com/partdetail/C408516) | 1,617 | 2 | 808 | 1.1224 |

## Four temperature switches

JLCPCB lists [TMP302ADRLR](https://jlcpcb.com/partdetail/C2877557) and [CC0603KRX7R9BB104](https://jlcpcb.com/partdetail/C14663) for SMT assembly. The two boards need eight switches and 87 capacitors including 15 spare capacitors for assembly losses. The listings show 37,683 and 52,103,661 pieces respectively. U19 and C93 share their reels with the other three switch circuits.

## R250 and R251 in the auxiliary supply

The [schematic](../19v-10rail-rev9-schematic.pdf) and [board](../kicad/19v-10rail-rev9.kicad_pcb) connect D46 to R250, R251 and U35 pin 1 in series. C247 and U35 return to GND_IN. The [placements](../jlcpcb/19v-10rail-rev9-jlcpcb-cpl.csv) use identical top-side 2512 lands. Each pad measures 1.225 × 3.35 mm and the gap is 4.70 mm.

| 47 Ω option | Stock | Fitted + loss | Unit USD | Lot USD | Decision |
|---|---:|---:|---:|---:|---|
| [FOJAN FRC2512F47R0TS](https://jlcpcb.com/partdetail/C3000771) | 27,821 | 4 + 3 | 0.0300 | 0.2100 | Fitted, 1% |
| [UNI-ROYAL 25121WF470JT4E](https://jlcpcb.com/partdetail/C474245) | 1,041 | 4 + 4 | 0.0367 | 0.2936 | Same nominal ratings, less stock |
| [RTT2547R0FTE](https://jlcpcb.com/partdetail/C333631) | 3,927 | 4 + 8 | 0.0462 | 0.5544 | More expensive and less stock than FOJAN |
| [25121WJ0470T4E](https://jlcpcb.com/partdetail/C15261) | 142,206 | 4 + 8 | 0.0212 | 0.2544 | 5% tolerance widens the voltage drop range |

The [FOJAN listing](https://jlcpcb.com/partdetail/FOJAN-FRC2512F47R0TS/C3000771) covers the seven pieces required for two boards. Confirm reel allocation before purchase.

The [FOJAN FRC sheet, printed pages 2 through 5](https://datasheet.lcsc.com/datasheet/pdf/10b101aabc31b8d52f24ab595abb1b9f.pdf) and [UNI-ROYAL sheet](https://datasheet.lcsc.com/datasheet/pdf/0a975aaa49b7c97f38a963127be4a823.pdf) specify 1 W at 70 °C, 200 V working ceiling and ±100 ppm/°C at 47 Ω. Both have 6.35 mm nominal length and 0.50 mm nominal underside termination length. FOJAN’s nominal width is 3.10 mm versus 3.20 mm. Verify solder fillets on the production overlay. Both use thick film. Thermal noise at equal resistance and temperature is unchanged. The model omits excess noise and heating.

For a single 47 Ω resistor the power limit at 70 °C corresponds to 6.86 V continuous. The lower FOJAN overload ceiling of 400 V versus 500 V does not govern here. Both specify a short overload test at 2.5 times rated voltage, about 17.1 V for five seconds at 47 Ω. This test does not establish repetitive pulse capability.

## Startup and steady current through each resistor

The [Rev 9 LTspice model](../simulation/ltspice/README.md) uses the same 47 Ω at both sites. The nominal sum is 94 Ω. With both parts at the same tolerance limit the sum spans 93.06 to 94.94 Ω before temperature drift. The three runs below use the existing decks and [supply.inc](../simulation/ltspice/supply.inc) in LTspice 26.2.1. All 82 logged measurements per deck match the same nominal circuit. No switching or thermal model distinguishes resistor manufacturers.

| Deck | Peak current | Peak power per resistor | First millisecond per resistor | Minimum U35 input, 245 to 275 ms |
|---|---:|---:|---:|---:|
| [full.cir](../simulation/ltspice/full.cir) | 205.2 mA | 1.98 W | 0.629 mJ | 16.89 V |
| [loss.cir](../simulation/ltspice/loss.cir) | 194.1 mA | 1.77 W | 0.606 mJ | 16.58 V |
| [upper.cir](../simulation/ltspice/upper.cir) | 215.7 mA | 2.19 W | 0.645 mJ | 18.84 V |

For the first millisecond, integrate 47 Ω times the square of I(R250) with trapezoids over saved samples. Both resistors carry the same current. At the highest modeled peak, 0.2157 A × 47 Ω gives 10.14 V across each. The settled 3.355 mA at 274 to 275 ms gives 0.53 mW per part. The brief peak exceeds 1 W. Confirm pulse duty, startup and fault heating on the open board before continuous use. Follow the [bench guide](../output/pdf/Rev9-Bench-Test-Guide.pdf), including the isolation and stop rules on page 1 and tests on pages 7, 19 and 21.

## Six 15 µH converter inductors

L2, L3, L8, L11, L12 and L13 use [Sunlord MWSA1004S-150MT](https://jlcpcb.com/partdetail/C151872). See the [footprint, thermal and current review](inductor-review.md) for the six pad pairs and load conditions. JLCPCB lists the part for SMT assembly. Confirm twelve pieces plus any quoted attrition. The SMMS1040 option saves $0.0570 per pair but has a 55 mΩ winding limit and needs separate qualification.

| 15 µH option | Stock | Lot quantity | Unit USD | Lot USD | Winding and current comparison |
|---|---:|---:|---:|---:|---|
| [MWSA1004S-150MT](https://jlcpcb.com/partdetail/C151872) | 10,128 | 12 | 0.2342 | 2.8104 | Fitted, 45 mΩ maximum, 7 A typical saturation |
| [MWSA1005S-150MT](https://jlcpcb.com/partdetail/C17700186) | 503 | 12 | 0.2829 | 3.3948 | 42 mΩ maximum, 7.5 A typical saturation |
| [FXL1040-150-M](https://jlcpcb.com/partdetail/C475916) | 13,811 | 12 | 0.2777 | 3.3324 | [45 mΩ winding limit](https://datasheet.lcsc.com/datasheet/pdf/113b516de4611fe02a7bb7634907c9e1.pdf) |
| [SMMS1040-150M](https://jlcpcb.com/partdetail/C149596) | 17,759 | 13 | 0.2118 | 2.7534 | [55 mΩ maximum](https://datasheet.lcsc.com/datasheet/pdf/d0d5acb256e849938d6708ba4d0d5b6c.pdf) |
| [IHLP4040DZER150M11](https://jlcpcb.com/partdetail/C511026) | 4,163 | 12 | 0.9473 | 11.3676 | [40.9 mΩ typical, 45 mΩ maximum](https://datasheet.lcsc.com/datasheet/pdf/b73056d53b94c8347f04ed1a4273ddf3.pdf) |

## Four 10 µH converters and the input choke

L1, L4, L9 and L10 use [MWSA1004S-100MT](https://jlcpcb.com/partdetail/C408487). Eight parts cost $2.2936 at $0.2867 each. The 3,885 listed pieces cover 485 two-board orders. The [MWSA1005S-100MT](https://jlcpcb.com/partdetail/C17700185) alternative lists 1,941 pieces at $0.3173. Its winding limit of 28 mΩ saves about 2.85 mW across the four windings at full load. See the [converter calculations](inductor-review.md). A separate preorder of C408487 could require 32 pieces.

[GSM1040-100-M](https://jlcpcb.com/partdetail/C51933849) lists 29,740 at $0.2158 each with a 30 mΩ limit. Potential savings are $0.5672 per pair before any loss allowance or qualification cost. Its fit, hot performance and noise require separate qualification. Use C408487 for the four converters.

L7 carries the combined input current. Use [MWSA1205S-100MT](https://jlcpcb.com/partdetail/C408516), 22 mΩ maximum. Both 1004S and 1005S converter options exceed that resistance. The [Coilcraft XAL1010-103MED](https://www.coilcraft.com/en-us/products/power/high-voltage-inductors/xal/xal1010/xal1010-103/) uses a different package. [JLCPCB](https://jlcpcb.com/partdetail/C6358489) lists 2,158 at $10.1746 each in the small quantity tier. Keep the fitted input choke.

## Current sensing and protection

- The [INA214AIDCKR](https://jlcpcb.com/partdetail/C105240) has 23,380 listed but doubles the [gain error allowance](https://www.ti.com/lit/ds/symlink/ina210.pdf) from 0.5% to 1%. Keep INA214CIDCKR at the ten shunts. [INA214CQDCKRQ1](https://jlcpcb.com/partdetail/C2060540) lists only two. [INA214CIRSWR](https://jlcpcb.com/partdetail/C2867164) uses a different package.
- The [LM76003RNPT](https://www.ti.com/product/LM76003/part-details/LM76003RNPT) reel option shares the RNP package. [JLCPCB](https://jlcpcb.com/partdetail/C2071132) lists two at $6.4739 each. U4 and U6 need four for the pair. Keep LM76003RNPR.
- The [LMR51430XFDDCR](https://jlcpcb.com/partdetail/C5219260) lists 3,778 and changes the current class. Keep the 2 A forced-PWM parts until fault current, inverting startup and thermal performance are qualified. The [TLV1704AQPWRQ1](https://jlcpcb.com/partdetail/C702103) lists only 78. Keep the fitted quad comparators and U12’s TPS26630RGER latch and current limit.
- R122 retains [Vishay TNPW060339R0BEEA](https://jlcpcb.com/partdetail/C4311743). The [asymmetric-load study](../simulation/ltspice/asymmetry/README.md) includes the 25 ppm/°C temperature coefficient. Its 640 listed pieces cover 160 lots.
- R123 uses [Yageo RT0603BRD07180RL](https://jlcpcb.com/partdetail/C705730), 180 Ω, 0.1%, ±25 ppm/°C. JLCPCB lists 10,667 pieces for SMT assembly. Each two-board order requires two placements and an estimated eight extras, so the listed stock covers 1,066 orders. See the [price comparison](cost-review.md).
