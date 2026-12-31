# Rev 10 review and proposed updates

This folder holds a review of the [Rev 10 supply](../rev10/README.md) and updated copies of its documents. The files in rev10 are the originals and are unchanged. Nothing here changes the circuit or the board.

Start with the [document verification](verification/document-verification.md). It gives the findings in order of importance.

| Review file | What it is | Original |
|---|---|---|
| [Design review](verification/design-review.md) | Concerns, checks and suggestions for the design | None |
| [Document verification](verification/document-verification.md) | Wiring and results checked, and what the guides missed | None |
| [Theory guide](manual/Theory-of-Operation.pdf) and [text](manual/Theory-of-Operation.md) | 13 pages. Page 13 is new | [12 pages](../rev10/manual/Theory-of-Operation.pdf) |
| [Bench test guide](output/pdf/Rev10-Bench-Test-Guide.pdf) and [text](output/pdf/Rev10-Bench-Test-Guide.md) | 27 fillable pages. Pages 26 and 27 are new | [25 pages](../rev10/output/pdf/Rev10-Bench-Test-Guide.pdf) |
| [Thermal study](simulation/thermal/converter_loss/README.md) and [map](verification/thermal/converter-loss-25C.png) | Board temperatures with TI's losses at U4 and U6 | [Original model](../rev10/simulation/thermal/README.md) |
| [Input margin report](verification/input-margin.md) | Corrected temperature and margins | [Original](../rev10/verification/input-margin.md) |
| [Rev 10 README](Rev10-README-updated.md) | Corrected temperatures and startup limit | [Original](../rev10/README.md) |
| [Order checklist](quotation/order-checklist.md) | Corrected temperatures and idle check | [Original](../rev10/quotation/order-checklist.md) |
| [RFQ package](quotation/Rev10-turnkey-RFQ.zip) | Same 24 files with the 27-page test guide | [Original](../rev10/quotation/Rev10-turnkey-RFQ.zip) |

Send a supplier only one of the two RFQ packages. They have the same filename and differ only in the test guide. The [checksums](quotation/review-checksums.sha256) cover the updated PDFs and package.

All results are calculations or simulations. No Rev 10 board has been measured.
