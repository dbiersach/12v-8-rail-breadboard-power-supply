# Rev 7 component and assembly costs

Prices are planning estimates in US dollars using the December 29, 2026 public catalog. No supplier has quoted, reserved or accepted this build. The [comparison](cost-review.csv) covers every group in the 66-group baseline at c6f63e8 and all 70 groups in the [production BOM](../jlcpcb/19v-8rail-rev7-jlcpcb-bom.csv). Each row includes a direct catalog link. The [small-lot worksheet](small-lot-cost.csv) applies the same method to 2 and 5 boards.

## Assembled boards with a brief powered check

| Cost per lot | 2 boards | 5 boards |
|---|---:|---:|
| Parts including estimated losses | $118.58 | $270.00 |
| Assembly setup, feeders, placement, fixtures, joints, X-ray and packing | $178.68 | $187.58 |
| Bare board fabrication allowance | $90 to $200 | $90 to $200 |
| Brief no-load check | $18.67 | $22.67 |
| Estimated lot | $406 to $516 | $570 to $680 |
| Estimated per board | **$203 to $258** | **$114 to $136** |

The assembler supplies all components, both slide switches and both connectors installed. The [quote request](../quotation/Rev7-turnkey-RFQ.md) asks for a price per board with inspection and all eight signed voltages checked. The owner performs the remaining tests. No custom test fixture or qualification labor is included. Freight, duties, taxes, extra supplier minimums, classroom hardware, adapter and leads are separate. A passed voltage check does not establish safety at full load.

The fabrication allowance is a budget assumption for a small panel lot, including any unused bare boards, 185 × 115 mm four-layer construction, 70 µm outer copper, ENIG and filled, planarized, copper-capped vias. Confirm this line and any minimum assembly lot before relying on the estimate.

[JLCPCB Standard assembly rates](https://jlcpcb.com/help/article/pcb-assembly-price) give $25.56 setup, $8.21 stencil, $3.58 hand-solder setup, $0.45 placement review and 70 feeder loads at $1.53. Allow $16.42 for production supports, separate from electrical test equipment. Count 951 numbered surface-mount lands at $0.0016 and 21 through-hole joints at $0.0164 per board. Allow $0.50 plus $0.00003 per square centimeter packed. Estimate X-ray at four sites per board (U4, U6, U11 and U12), $1.64 each at eight sites or $0.82 at twenty. Actual rules, joint counts, eligible parts and handling charges depend on supplier review.

[JLCPCB functional testing](https://jlcpcb.com/help/article/functional-test-service) lists about $16 for engineering and $8 per operator hour. Assume ten minutes per board and existing equipment. The factory must confirm time, equipment, access and the [spot check](supplier-test-record.pdf). No powered test is implied by standard inspection alone.

## Savings at 50 boards

Multiply each per-board quantity by 50, add the listing's loss count once per group, then apply the corresponding quantity break to all pieces. The revised lot has 17,050 fitted parts plus 387 estimated extras. All 70 [catalog titles and listed stock counts](catalog-check.csv) cover the revised quantities at this snapshot. Allocation, packing multiples, yields and purchase minimums remain open.

| Group | Baseline lot | Revised lot |
|---|---:|---:|
| Eight converters per board | $755.52 | $400.00 |
| Other parts | $1,719.36 | $1,717.51 |
| All parts | $2,474.88 | $2,117.51 |
| Parts per board | $49.50 | $42.35 |

The [LMR36520FADDAR](https://jlcpcb.com/partdetail/C1858395) price of $1.8888 is hypothetical at 400 pieces because only 34 were listed. Six [LMR51420XFDDCR](https://jlcpcb.com/partdetail/C5752071) at $0.6275 and two [LM76003RNPR](https://jlcpcb.com/partdetail/C470958) at $2.1175 cost $8 per board. Stock was 429 for 300 required and 697 for 100 required. The 60 V parts serve the two largest negative spans. See the [converter settings](converter-checks.csv) and [loss assumptions](../simulation/ltspice/README.md).

The $357.37 material saving includes divider and bypass changes. Four more feeders add $6.12 per lot. Fourteen additional SMT lands per board add $1.12 for 50. That leaves about $350.13 per lot or $7.00 per board before changes in inspection, via processing and qualification. If only the two new large regulators add X-ray charges at $0.49 per site, deduct $49 more, leaving $6.02 per board. A one-time redesign, stencil review or qualification premium exceeding those savings would erase the first-lot benefit. Obtain the incremental quote separately.

## Other purchasing decisions

The [group worksheet](cost-review.csv) records the price, designators and decision for each part. The review screens costs and consolidation opportunities. It does not qualify every available substitute. No additional substitution has manufacturer and bench evidence sufficient for release.

- The [LMR51430XFDDCR](https://jlcpcb.com/partdetail/C5219260) at $0.7484 adds $36.27 for 300 devices. The lower [LMR33630ADDAR](https://jlcpcb.com/partdetail/C841384) price of $0.3693 would save $77.46 on those sites but changes [light-load operation](https://www.ti.com/lit/ds/symlink/lmr33630.pdf). The [LMR51625XFDDCR](https://jlcpcb.com/partdetail/C45262767) listing had only 16 pieces.
- U12 accounts for $472.60 per lot. A replacement must provide reverse control, input protection and verified pulse and thermal margins. Retain the [TPS26630RGER](https://jlcpcb.com/partdetail/C1850276) pending an equivalent design and tests.
- Switching to [INA214AIDCKR](https://jlcpcb.com/partdetail/C105240) would save $83.68 on 400 pieces. [TI's gain error limit](https://www.ti.com/lit/ds/symlink/ina210.pdf) over the specified sense interval increases from 0.5% to 1%. Keep the C grade and qualify the full operating range.
- Eight [TLV1701AIDBVR](https://jlcpcb.com/partdetail/C130035) per board cost $224.20 for 50 boards before losses, against $105.55 for two quad devices per board. The [OPA333AIDBVT](https://jlcpcb.com/partdetail/C2057352) reel option at $1.2973 costs more than $0.8284 for the fitted reel. The [EL357N(A)](https://jlcpcb.com/partdetail/C142286) listing had no stock.
- The 2,400 fitted 22 µF capacitors cost $107.70 including allowance. Require bias curves and ripple tests before reducing count. Changing an inexpensive timing resistor can shift a protection threshold even when both parts fit the same land pattern. Keep the pulse-rated R56 and R57 until an alternative passes the applicable pulse envelope.
