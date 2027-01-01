# OpAmp Breadboard Power Supply, Rev 10

**The 365 × 115 mm Rev 10 design is frozen for engineering reference. Fabrication, ordering and student use remain on hold.** Start with the [protected supply](engineering/protected/README.md) and [design review](engineering/protected/review.md). The supplier must qualify the board, guarded socket panel, leads, cooling and power source together.

![Rev 10 component side with the 19 V input on the left](engineering/protected/top.png)

## Design files

| Task | Frozen Rev 10 files |
|---|---|
| Inspect the circuit | [KiCad 10 project](engineering/protected/rev10-protected.kicad_pro) · [Schematic PDF](engineering/protected/rev10-protected.pdf) · [PCB](engineering/protected/rev10-protected.kicad_pcb) · [Layer plots](engineering/protected/layers.pdf) |
| Check assembly | [Supplier requirements](engineering/protected/assembly.md) · [Nominal BOM](engineering/protected/verification/parts.csv) · [Placements](engineering/protected/verification/placement.csv) · [Mechanical locations](engineering/protected/verification/mechanical.csv) |
| Trace the panel wiring | [25-wire schedule](engineering/protected/verification/harness.csv) · [Return paths](engineering/protected/verification/return_routes.csv) · [Return fault response](engineering/protected/README.md#what-happens-when-a-return-opens) |
| Review the simulations | [Methods and reproduction](engineering/protected/methods.md) · [Panel results](engineering/protected/verification/socket_panel.csv) · [Stress cases](engineering/protected/verification/acceptance.csv) · [Thermal estimates](engineering/protected/verification/thermal.csv) |

Keep the project libraries and [heatsink models](mechanical/rear_array/models/) in their repository locations. The 185 mm quotation package, socket guide, probe maps and bench guide describe a different assembly. Their connector and mounting drawings do not apply to this PCB.

## Input and guarded outputs

The supplier provides one Mean Well GST90A19-P1M adapter per unit (19 V DC, 4.74 A, 90 W), a 5.5 × 2.5 mm center-positive plug for J1 and a grounded US NEMA 5-15P to IEC C13 cord. Preserve protective earth. Keep the 19 V adapter away from Rev 5. The Rev B tester fits Rev 5 only.

With J1 on the left and the components facing you, J2 through J6 carry ±15 V, ±12 V, ±9 V, ±5 V and ±3.3 V from top to bottom. Each four-pin header has a pilot at pin 4, positive output at pin 3, current return at pin 2 and negative output at pin 1. J7 supplies the second return for each pair. The supplier wires each conductor independently to the guarded panel. Joining the two return wires before the socket bar can hide a break.

U604 requires two rising edges from the return scanner after the startup request. An overload requests shutdown of all ten rails. A thermal trip can clear automatically. The supplier must disconnect every source and verify discharge before changing connections or moving SW2. Start without external demand. Never parallel outputs or drive a socket from another source.

## Supplier acceptance limits

- **Voltage.** The supplier selects R112 for +5 V and R710 and R711 for ±3.3 V. Verify both the regulator voltages and the voltages at the panel under load. The [stress cases](engineering/protected/review.md#why-acceptance-screening-remains-mandatory) show why nominal values alone can fail.
- **Overload protection.** SW2 selects 25, 50, 100 or 500 mA. The 25 mA position requires a measured rising trip point of 27.5 to 29.5 mA through each shunt across the qualified temperature range.
- **Cooling.** The supplier installs six insulated supports, a ventilated guard and 16 bonded heatsinks. The qualification target is 100 mA on all ten rails at up to 22 °C ambient with 60 °C/W or less per installed sink. The [estimated board peak](engineering/protected/verification/ambient.csv) is 43.3 °C at idle and 42.9 °C at that load. The supplier must verify the 45 °C board goal and the separate 43 °C accessible-contact stop. No continuous rating has been established.

![Four rows of four heatsinks beneath the converter section](engineering/protected/bottom.png)

## Verify the frozen files

From the repository root, use Python 3.11 or later to check all 79 files against the [SHA-256 manifest](engineering/protected/freeze.sha256).

```text
python rev10/engineering/protected/verify_freeze.py
```

Run KiCad exports and simulations in a separate working copy. The [study archives](engineering/protected/methods.md) contain the LTspice circuits, relative includes and plot definitions.
