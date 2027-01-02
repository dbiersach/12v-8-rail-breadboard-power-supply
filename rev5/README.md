# OpAmp Breadboard Power Supply, Rev 5

Students and teachers should read the [known limitations and gotchas](known-limitations.md) before using the Rev 5 supply or Rev B tester. The guide covers burns, unexpected restarts, ground connections and load limits.

The supplier uses the [fillable bench test guide](output/pdf/Rev5-RevB-Bench-Test-Guide.pdf) to check each supply and tester pair. Page 3 covers shutdown, discharge and stop conditions.

The Rev 5 [theory guide](manual/Theory-of-Operation.md) and [PDF](manual/Theory-of-Operation.pdf) cover the supply and the [Rev B load tester](../rev5_tester_revB/kicad/). Use the [pin table](manual/Theory-of-Operation.md#p5) to check the individual outputs and the limits that apply when several rails share a load.

Rev 5 is a prototype. Before ordering, review [input surge and D1 heating](manual/Theory-of-Operation.md#p76) and the [cooling options](manual/Theory-of-Operation.md#p77). The supplier must source all parts, assemble the complete unit with its mounting hardware and verify it under load. The [hardware requirements](manual/Theory-of-Operation.md#p44) cover the tester supports, guard and masks.

![Rev 5 from the component side](renders/rev5-3d-top.png)

## Design and assembly files

| Task | Rev 5 files |
| --- | --- |
| Open the board in KiCad 10 | [Project and local libraries](kicad/), [schematic](12v-3a-to-8rail-rev5-schematic.pdf) and [netlist](12v-3a-to-8rail-rev5-kicad-netlist.net) |
| Locate a component | [Assembly map](renders/assembly-top.svg), [top view](renders/board-top.png) and [bottom view](renders/board-bottom.png) |
| Check mechanical clearances | [STEP model](12v-3a-to-8rail-rev5-board.step) and [angled view](renders/rev5-3d-front-left.png) |
| Review fabrication data | [Gerber plots and drills](gerbers/), [fabrication ZIP](jlcpcb/12v-3a-to-8rail-rev5-gerbers.zip) and [bare board test netlist](verification/12v-3a-to-8rail-rev5-d356.net) |
| Check assembly data | [Bill of materials](jlcpcb/12v-3a-to-8rail-rev5-jlcpcb-bom.csv), [placement list](jlcpcb/12v-3a-to-8rail-rev5-jlcpcb-cpl.csv) and [KiCad positions](verification/placement-kicad.csv) |
| Record supplier tests | [Test prerequisites](manual/Theory-of-Operation.md#p45) and [supplier test record](verification/supplier-test-record.md) |

## Simulations and verification

The [LTspice study](simulation/ltspice/README.md) covers the Base, Analog and Digital loads. The [TI model comparison](simulation/ltspice/manufacturer/README.md) explains which models need separate downloads. The [market comparison](manual/market-comparison.md) lists other ways to power a breadboard.

Run `python rev5/verification/verify_release.py` from the repository root with Python 3.10 or later. Compare the results with the [verification record](verification/release-checks.txt). The script reads existing KiCad reports and simulation data. It does not run KiCad or LTspice.
