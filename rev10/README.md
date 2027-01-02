# OpAmp Breadboard Power Supply, Rev 10

**The Rev 10 design is frozen. Fabrication and student use remain on hold.** The [final review](simulation/final-review.md) covers J6 fault exposure, startup trips and thermal sensing. The [quotation package](quotation/Rev10-turnkey-RFQ.zip) specifies two supplier-assembled and tested units. Supplier acceptance, component allocation, contact temperatures and operating limits remain open. See the [order checklist](quotation/order-checklist.md).

Rev 10 targets silent, fanless operation with low noise, low ripple and stable voltage under changing loads. All ten converters use nominal 500 kHz forced pulse-width modulation. The [mixed-load study](simulation/ltspice/mixed_load/README.md) estimates settled voltage changes and lists the measurements needed to qualify the outputs. Each 500 mA target applies to one rail. Simultaneous full load is a stress case.

Each board requires one [Mean Well GST90A19-P1M](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF) rated 19 V DC, 4.74 A, 90 W. The native 5.5 × 2.5 mm center-positive plug fits J1. The adapter requires a separate grounded US NEMA 5-15P to IEC C13 cord. Keep this adapter away from the 12 V Rev 5 supply. The Rev 5 supply’s Rev B tester has a different connector layout.

The [six-layer stack](verification/stackup.md) uses epoxy-filled, copper-capped vias. The 185 × 115 mm board limits the main path to about 3.36 A through U12. The adapter rating gives source capacity. It does not change the board limits. The adapter can retry after overload, and the board can restart after cooling. Preserve protective earth.

![Rev 10 component side with the power jack at left and five output sockets at right](renders/rev10-3d-top.png)

Read the [socket guide](renders/socket-guide.pdf) with J1 on the left. J2 through J6 provide ±15 V, ±12 V, ±9 V, ±5 V and ±3.3 V from top to bottom. Each recessed female socket has positive pin 3 above ground pin 2 and negative pin 1 below. The five grounds share TP4. Each signed pin has a green ON light and red TRIP light in the same row. A green light cannot verify voltage at the experiment.

For a +9 V circuit, J4.3 supplies +9 V and J4.2 carries the return. Leave J4.1 unused. The [outer contacts span 18 V](manual/Theory-of-Operation.md#voltage-between-socket-pins). Check the amplifier's total supply limit and input and output ranges.

The [classroom guide to known limitations](known-limitations.md) ranks the hazards and explains what students and teachers should do when a lead comes loose, the supply stops or the readings look wrong.

Disconnect every source and verify discharge before wiring or moving SW2. A forward overload requests shutdown of all ten rails. SW3 releases the fault memory on reset. A thermal trip can clear automatically. The 25, 50, 100 and 500 mA settings are nominal per-rail targets. R55 is 5.36 kΩ, 1% (C25973). The [low-line study](verification/input-margin.md) predicts regulation at 500 mA on all ten rails. A continuous rating requires bench verification of protection, voltage and temperature with the specified adapter and actual standoffs.

## Fanless cooling for Rev 10

The open board uses the six copper layers and natural convection. The supplier mounts [16 XSD188-541 heatsinks](mechanical/open-board.md) on the underside in a 4 × 4 grid with 27 mm centers. Keep the 7 mm gaps clear. The 45 °C board temperature is a design goal. The contact and component temperature limits in the test guide apply independently.

![REV10 underside with J1 on the right](renders/rev10-3d-bottom.png)

[Angled underside view](renders/rev10-3d-bottom-angle.png) · [Heatsink positions](mechanical/heatsink-positions.csv)

With the [16 heatsinks](simulation/lm76003/installed_sinks.csv) and an allowance for regulator bias current, the model estimates a peak board temperature of 45.2 °C at idle and 49.1 °C with ten 500 mA loads in 25 °C air. The [hottest sensor pad](simulation/thermal/sensor_sites/README.md) reaches 36.3 °C under that load. With the guard modeled at 30 °C ambient, the board peak reaches 59.8 °C and the hottest sensor pad reaches 47.2 °C. The 45 °C design goal is separate from the provisional 43 °C contact stop.

The supplier must install the [35 mm M3 standoffs](mechanical/open-board.md), verify clearance and qualify the final cooling arrangement on a nonconductive surface.

Both faces are exposed. Keep hands, loose metal and unused leads away from both faces during operation. The 60 °C trip cannot prevent a contact burn. Apply page 24 of the [test guide](output/pdf/Rev10-Bench-Test-Guide.pdf) before classroom use.

See the [release checks](verification/release-checks.txt) for input bypass distances, passive symbol limits and supplier qualification requirements.

## Electrical studies and project files

The [ten-rail load steps](simulation/ltspice/rail_steps/README.md) show how the leads affect voltage at the load. A 1 µs change with 500 nH in each lead drives the modeled ±3.3 V and ±5 V outputs outside the provisional ±5% window. The supplier must qualify the actual leads, load capacitance and protection response together.

U2 and U13 target +3.329 and -3.338 V before the output filters. R118 is 23.2 kΩ and R123 is 178 Ω. C324 and C325 add 22 µF per rail before F13 and F14. D55 and D56 carry flyback current through the fuses while a winding remains connected to J6. They cannot block an external supply. The [J6 flyback study](simulation/ltspice/j6_flyback/README.md) estimates a 110 mV change from 25 to 500 mA on either rail with the modeled leads. The [asymmetry study](simulation/ltspice/asymmetry/README.md) covers the shared return and divider limits. See the [ten-rail switching study](simulation/ltspice/switching/README.md) for model limitations.

The [J6 monitor study](simulation/ltspice/j6_flyback/monitor/README.md) predicts 19.76 mA peak at a U23 input with Rev 10 off and a reversed 5 V source connected through 1 Ω. On the negative side, the U24 local ground can rise above its supply and reference. The models cannot establish whether either device survives. The supplier must verify fault behavior separately from normal forward overloads.

On the 25 mA setting, the [startup model](simulation/ltspice/startup/README.md) predicts that 10 µF of external capacitance alone can request shutdown on +12 V or any negative rail. With 10 µF and 20 mA of steady demand per rail, the [ten-rail simulation](simulation/ltspice/startup/range100/README.md) predicts five channels above threshold at 50 mA and none at 100 mA. At 12 µF and 20 mA, the -15 V switching model exceeds the 100 mA threshold for 5.54 µs with reduced internal capacitance and precharge. Actual latch response requires measurement.

Start without external demand. Never parallel outputs or drive a socket from another source. A preconnected load can stall the bus or trip a low range while charging. See [startup and reverse current](simulation/ltspice/startup/README.md).

The six 15 µH positions use [Sunlord MWSA1004S-150MT](verification/inductor-review.md), JLCPCB C151872. L1, L4, L9 and L10 use 10 µH MWSA1004S-100MT (C408487). L7 uses a separate 10 µH MWSA1205S-100MT input choke (C408516). Check all three reel IDs against the placement list.

| Topic | Rev 10 files |
|---|---|
| Operation and safety | [Theory PDF](manual/Theory-of-Operation.pdf) and [text](manual/Theory-of-Operation.md) |
| Open-board mounting | [Standoffs and clearance](mechanical/open-board.md) and [underside view](renders/rev10-3d-bottom.png) |
| Two-dimensional temperature maps | [Full load](verification/thermal/REV10-temperature-maps.pdf), [25 °C](verification/thermal/plugtyp-25C.png), [reduced airflow](verification/thermal/reduced-25C.png) and [50 mA cases](verification/thermal/REV10-50mA-maps.pdf) |
| Python thermal model | [Instructions](simulation/thermal/README.md), [solver](simulation/thermal/board_model.py), [color maps](simulation/thermal/temperature_maps.py) and [surface peaks](verification/thermal/surface-temperatures.csv) |
| Testing | [Fillable guide](output/pdf/Rev10-Bench-Test-Guide.pdf), [text](output/pdf/Rev10-Bench-Test-Guide.md), [probe map](renders/probe-map.pdf) and [channel table](verification/channels.csv) |
| KiCad 10 | [Project](kicad/19v-10rail-rev10.kicad_pro), [schematic PDF](19v-10rail-rev10-schematic.pdf), [board](kicad/19v-10rail-rev10.kicad_pcb), [Board STEP](19v-10rail-rev10-board.step) and [layers](renders/layers.pdf) |
| Engineering | [Simulation assumptions and results](simulation/ltspice/README.md), [design checks](verification/release-checks.txt) and [assembly locator](renders/assembly-locator.pdf) |
| Complete assembly | [JLCPCB requirements](jlcpcb/README.md), [installation list](mechanical/integration-bom.csv) and [cost for two](verification/cost-review.md) and [JLCPCB stock coverage](verification/stock-review.md) |
| Pricing only | [Quotation request](quotation/Rev10-turnkey-RFQ.md) and [supplier package](quotation/Rev10-turnkey-RFQ.zip) |

Keep local symbols, Rail6 footprints, models and library tables with the project. Install KiCad 10 standard footprints and 3D packages. The supplier must install all hardware, supply the adapter, grounded cord and leads, and return a [test record](output/pdf/Rev10-Bench-Test-Guide.pdf) for each board. Complete pages 1, 2 and 25 before page 3. Apply page 24 contact limits throughout.
