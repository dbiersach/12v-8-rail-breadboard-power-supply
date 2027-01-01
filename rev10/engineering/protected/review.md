# Rev 10 engineering freeze

**January 1, 2027. Freeze the 365 × 115 mm protected design. Keep fabrication, ordering and student use on hold.** The [schematic](rev10-protected.kicad_sch), [PCB](rev10-protected.kicad_pcb), [nominal BOM](verification/parts.csv) and [guarded panel](assembly.md) define one assembly. The 185 mm board and its quotation package are separate. This review covers the frozen engineering files. No prototype measurements or supplier acceptance records exist for this assembly.

## Decision on the three design issues

| Issue | Frozen design and result | Supplier release condition |
|---|---|---|
| +5 V load regulation | R113 is 75 kΩ. R112 is a selected 0.1% resistor, nominally 10.1 kΩ. With ten constant 500 mA loads and extra path resistance, J5.3 reaches a minimum of 4.812 V in high_constant.cir. At the low regulator limit with 30 mΩ leads, j5_stress.cir reaches 4.7769 V. | Verify 5.025 to 5.115 V at TP9 relative to board GND and 4.750 to 5.250 V at the socket relative to its return. The 26.9 mV remaining in j5_stress.cir must accommodate unmodeled errors including ripple. |
| Nuisance trips on the 25 mA setting | R230 is 536 Ω and R231 is 487 Ω. The nominal calculated crossing is 28.429 mA. Ten preconnected nominal 25 mA loads with 750 µA local draw per socket start in grid_leak.cir, leak_light.cir, leak_heavy.cir and leak_fine.cir. | Require 27.5 to 29.5 mA measured through each shunt at trip across the qualified temperature range. Check startup, both overload directions and the actual optical switching delay. Reject a failing assembly. |
| Continuous loading | The qualification target is **100 mA on each of ten rails simultaneously at up to 22 °C ambient**, with the guarded assembly and 16 installed sinks at 60 °C/W or better each including the bond. This is 8.86 W nominal output. | The supplier must demonstrate thermal equilibrium and compliance at idle, under partial and imbalanced loads and at the full target load. No continuous rating applies until those measurements pass. The 500 mA position is a protection setting. |

The 120 LTspice cases comprise [43 board cases](verification/routed.csv), [43 panel cases](verification/socket_panel.csv), [28 stress cases](verification/acceptance.csv) and [six power decks](verification/power.zip). All 120 completed without reported solver warnings. The failing electrical cases below are valid simulation results. The 48 steady temperature estimates come from a separate calculation. The [methods](methods.md) document the exact windows and model limits. For example, the nominal +5 V setpoint is 0.600 V × (1 + 75 kΩ / 10.1 kΩ) = 5.05545 V. In constant500.cir the mean at the +5 V socket is 4.85526 V. The 0.20019 V difference at 0.5 A corresponds to about 0.400 Ω of effective drop per ampere, including converter droop and distribution losses.

### Why acceptance screening remains mandatory

- In fixed_low.cir the low reference with nominal resistors and extra losses gives 4.737 V minimum on +5 V and 3.124 V mean on +3.3 V. Both fail their lower limits. In fixed_high.cir the ±3.3 V dump paths conduct before demand. Require [selection and verification](assembly.md#supplier-selection-of-the-5-v-divider) on every unit.
- In wide_early.cir the [wide tolerance calculation](verification/thresholds_wide.csv) permits a 26.677 mA crossing. The simulated unit trips at 433.206 ms during startup. The opposite calculated bound is 30.217 mA. The supplier must exclude both extremes. Neither the ordering codes nor a nominal simulation establish the actual threshold.
- At the lower accepted trip point, limit_fast.cir peaks at 27.123 mA with a 24 ms commanded ramp. At the upper accepted point, limit_negative.cir and limit_positive.cir request shutdown 12.3 and 13.3 µs after the nominal 30 mA overload begins. The times describe the trip request. The load switch, wiring and stored charge determine how long a fault can draw current.

### Temperature and usable load

The [thermal grid](verification/thermal.csv) uses six LTspice converter loss cases and accounts separately for protection and distribution losses. For 16 sinks at 60 °C/W each, the upper estimates are as follows.

| Load per rail | PCB peak at 22 °C air | PCB peak at 25 °C air |
|---|---:|---:|
| Idle | 43.3 °C | 46.3 °C |
| 25 mA | 42.7 °C | 45.7 °C |
| 50 mA | 42.7 °C | 45.7 °C |
| 100 mA | 42.9 °C | 45.9 °C |
| 250 mA | 44.0 °C | 47.0 °C |
| 500 mA | 48.0 °C | 51.0 °C |

At 22 °C the 250 mA estimate leaves less than 1 °C to the 45 °C board goal. At 100 °C/W per sink it reaches 45.3 °C. The 100 mA setting provides more margin and a matching protection position. At 25 °C even idle exceeds the goal with the specified 60 °C/W assumption. Reducing load alone cannot resolve that condition. The separate 43 °C accessible-contact stop applies to measured accessible surfaces. Do not infer touch or junction temperatures from a board peak or a nearby sensor.

## Electrical and mechanical review

- The adapter specification is 19 V DC center positive at J1. Preserve protective earth. L5 separates the input and board returns. U4 and U6 use negative thermal-pad nets. The [pad checks](geometry.py) cover shunt polarity, monitor references, switch orientation, clamp polarity, divider nets and the two return banks. The [source, cable and line tests](verification/acceptance.zip) include a loaded step from 19.338 to 18.6 V in continuous100.cir and continuous250.cir. At 100 mA the largest simulated socket error during the line step is 1.21% or less.
- [U1](https://www.ti.com/lit/ds/symlink/lmr51420.pdf#page=5) senses upstream of the output path. R112, R113, R230 and R231 retain the 0603 footprints. The [signed paths](verification/routes.csv) and [return paths](verification/return_routes.csv) preserve the routed copper. The [INA296A4](https://www.ti.com/lit/ds/symlink/ina296a.pdf#page=2) uses pins 8 and 1 for IN+ and IN−. The [TLV1704](https://www.ti.com/lit/ds/symlink/tlv1704.pdf#page=7) temperature limit motivates the wider offset case.
- Each of ten open wires raises its own test node in the [panel cases](verification/socket_panel.zip). A return open before startup blocks enable. Forcing every switch on hides a break in blind_bar.cir. Keep the 25 conductors separate to their specified terminations. The [clock traces](verification/clock_edges.csv) show two qualifying edges and no enable pulse in the stalled startup cases. After a running clock stops the watchdog permits about 37.4 ms of continued operation.
- The six-layer [layout plots](layers.pdf), [ERC](verification/erc.rpt) and [DRC with schematic parity](verification/drc.rpt) cover the routed PCB. KiCad reports no enabled-rule errors or warnings and no open pads. The 15 fabrication files match the local engineering ZIP. There are 940 electronic placements, six supports and 16 rear sink sites. The [STEP model](rev10-protected.step) omits ten DDF monitor bodies and the external guarded assembly. Clearance, paste, via filling and capping, sink bonding, thermal cycling and the complete mounted assembly need supplier approval.
- The [inductive fault cases](README.md#coils-and-motors) cover a limited winding model. A break at the winding can defeat a board-mounted diode. Sustained regeneration, reverse drive, clamp temperature and [TLV1805](https://www.ti.com/lit/ds/symlink/tlv1805.pdf#page=4) behavior below its operating supply remain unqualified. No live rewiring or blind shorts. Require source isolation, verified discharge, energy limits and supplier stop procedures.
- The averaged decks cannot qualify switching ripple, loop stability, inductor saturation, capacitor bias, switch safe operating area or simultaneous faults. The supplier owns these checks, sourcing, assembly, calibration and all testing. The [cost screen](assembly.md#two-board-parts-comparison) excludes unavailable parts, labor, screening losses, hardware, tooling and delivery.

## Freeze verification

The [manifest](freeze.sha256) identifies the protected design, local heatsink models, assembly outputs, study inputs, generators and review records. Run `python verify_freeze.py` with Python 3.11 or later from this directory to compare local files byte for byte. The frozen study archives contain the exact LTspice inputs and plots. The generator scripts depend on the surrounding Rev 10 repository. Run simulations and exports in a separate copy. The freeze excludes private simulator data, application settings and the separate quotation package. Any subsequent design change needs an explicit decision to reopen the design.
