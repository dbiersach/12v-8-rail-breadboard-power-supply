# Rev 10 review and proposed updates

This archive contains review material for the Rev 10 design before the J6 changes. The linked [Rev 10 project](../../rev10/README.md) contains the current engineering files. The [release checks](../../rev10/verification/release-checks.txt) list outstanding qualification work.

Start with the [document verification](verification/document-verification.md). It gives the findings in order of importance.

| Review file | What it is | Current project |
|---|---|---|
| [Design review](verification/design-review.md) | Concerns, checks and suggestions for the design | None |
| [Document verification](verification/document-verification.md) | Wiring and results checked, and what the guides missed | None |
| [Theory guide](manual/Theory-of-Operation.pdf) and [text](manual/Theory-of-Operation.md) | 13 pages. Page 13 is new | [Theory](../../rev10/manual/Theory-of-Operation.pdf) |
| [Bench test guide](output/pdf/Rev10-Bench-Test-Guide.pdf) and [text](output/pdf/Rev10-Bench-Test-Guide.md) | 27 fillable pages. Pages 26 and 27 are new | [Test guide](../../rev10/output/pdf/Rev10-Bench-Test-Guide.pdf) |
| [Thermal study](simulation/thermal/converter_loss/README.md) and [map](verification/thermal/converter-loss-25C.png) | Board temperatures with TI's losses at U4 and U6 | [Reference model](../../rev10/simulation/thermal/README.md) |
| [Input margin report](verification/input-margin.md) | Corrected temperature and margins | [Current](../../rev10/verification/input-margin.md) |
| [Rev 10 README](Rev10-README-updated.md) | Corrected temperatures and startup limit | [Current](../../rev10/README.md) |
| [Order checklist](quotation/order-checklist.md) | Corrected temperatures and idle check | [Current](../../rev10/quotation/order-checklist.md) |
| [RFQ package](quotation/Rev10-turnkey-RFQ.zip) | Same 24 files with the 27-page test guide | [Current](../../rev10/quotation/Rev10-turnkey-RFQ.zip) |

Keep this quotation package for comparison only. Do not submit archived files to a supplier. The [checksums](quotation/review-checksums.sha256) cover the archived PDFs and ZIP.

All results are calculations or simulations. No Rev 10 board has been measured.
