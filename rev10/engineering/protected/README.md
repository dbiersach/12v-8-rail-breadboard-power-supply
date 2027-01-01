# Rev 10 protected outputs and underside cooling

**Rev 10 is frozen for engineering reference. Fabrication and student use remain on hold.** See the [design review](review.md) and [freeze manifest](freeze.sha256). The qualification target is 100 mA per rail at 22 °C ambient. The board tests each of ten return conductors while the others carry current through a common bar at the sockets. The [guarded panel](assembly.md#guarded-socket-bar) is required. In simulation the return check detects a single open lead even at zero load. The supplier must calibrate +5 V and ±3.3 V and verify their drift. Nominal resistor values alone can put J5 and J6 outside ±5%. The [185 mm supply](../../kicad/) has a different output circuit, socket layout and mounting pattern. Keep its quotation and probe maps separate.

The [KiCad 10 project](rev10-protected.kicad_pro) contains the [schematic](rev10-protected.kicad_sch) and [365 × 115 mm six-layer PCB](rev10-protected.kicad_pcb). The extra width accommodates the ten output paths, switches and protection. The input and converter section occupies the left side. See the [circuit drawing](rev10-protected.pdf), [layer plots](layers.pdf), [STEP assembly](rev10-protected.step) and [mechanical locations](verification/mechanical.csv).

![Rev 10 converter and protection components](top.png)

## How the outputs start and shut down

1. R421 through R430 charge C431 through C440 through 680 Ω per rail. A 15 V step initially draws 22.1 mA and dissipates 0.331 W in the resistor. Each [TLV1704AIPWR](https://www.ti.com/lit/ds/symlink/tlv1704.pdf) at U501, U512, U523, U534 and U545 checks one signed pair and watches both channels for reverse current. The charge checks compare divided voltages to V_ZERO. They cannot measure a 2 mV residual across the charging resistors. The 150 kΩ timing resistor, 10 kΩ pull-up and 1 µF capacitor allow extra settling time before bypass.
2. U20 through U27, U51 and U52 use [INA296A4IDDFR](https://www.ti.com/lit/ds/symlink/ina296a.pdf) monitors. At 25 mA the 50 mΩ shunt develops 1.25 mV. A gain of 100 gives 125 mV above the nominal 0.5 V zero. U53 ([REF3433IDBVR](https://www.ti.com/lit/ds/symlink/ref34.pdf)) sets the reference. U54 ([TLV70036DDCR](https://www.ti.com/lit/ds/symlink/tlv700.pdf)) supplies 3.6 V. The -15 V channel therefore sees about 18.6 V across its monitor supply. The supplier must check voltage extremes and startup sequencing. R230 and R231 are 536 Ω and 487 Ω, each 0.1%.
3. U556 through U558 monitor five return pilots against a voltage window. U559 (SN74HC132PWR) latches a fault and U560 (SN74HC14PWR) controls the delay and optical drives. The bypass closes before the load switches. EL357N(B)(TA)-G optocouplers translate the drive to each signed rail. MMBT3904 and MMBT3906 transistors discharge the gates on shutdown. The supplier must verify startup latch state, reset with charge present, partial bias loss and actual switch turnoff.
4. The converters retain forced pulse-width modulation. R401 through R410 and C411 through C420 form 1 kΩ and 5.1 nF sense filters. Each load path uses two opposing MOSFETs with common sources. Q601 through Q606 add parallel devices to J6 to reduce conduction loss. The [copper estimate](verification/routes.csv) excludes the shunt and MOSFETs. Current sharing, linear-mode heating, feedback coupling and ripple need measurements on the complete assembly.

## What happens when a return opens

With J1 on the left and the component side up, J2 through J6 carry ±15, ±12, ±9, ±5 and ±3.3 V. Each captive four-pin header runs from pin 4 at the top to pin 1 at the bottom. Pin 4 senses the remote return, pin 3 supplies the positive rail, pin 2 carries return current and pin 1 supplies the negative rail. The supplier must terminate each pilot at its own remote socket return and conceal the board headers behind a guard.

The [25-wire schedule](verification/harness.csv) adds five independent current leads on J7. J7.1 pairs with J2.2 and J7.5 pairs with J6.2. The supplier runs the two current leads for each socket pair to separate lugs on one continuous copper bar. All ten leads stay separate up to the bar. A splice can hide a break from the detector.

[U601](https://www.ti.com/lit/ds/symlink/cd74hc4017.pdf) counts pulses from [U602](https://www.ti.com/lit/ds/symlink/sn74hc14.pdf). U602 and U603 open one return switch per count. Odd counts test J2.2 through J6.2 via Q612 through Q616. Even counts test J7.1 through J7.5 via Q647 through Q651. Between transitions the other nine wires carry the return current. When Q616 opens, a healthy J6.2 stays near board common through the bar. A break lets the 10 kΩ pull-up charge the 1 nF test capacitor on RET6. Q626 pulls SAFE low and U559 latches shutdown. Charging to 2.5 V from 5 V takes about 6.93 µs once the switch stops conducting. Gate delay and scan phase add time.

| Rev 10 [panel cases](verification/socket_panel.csv) | Simulated response |
|---|---|
| open2 through open5, grid_return and open7 through open11 | All ten single breaks cause a trip request. For breaks at 444 ms, the delay ranges from 0.043 to 4.544 ms. |
| grid_return and return_fine | With unequal nominal 25 and 2.5 mA loads on J6, the negative socket reaches -3.370 V. Both time steps give a trip delay of about 0.544 ms. |
| open_idle, open_balanced and blind_bar | The detector responds at zero load and with balanced loads. Forcing every return switch on while carry continues hides the break. |
| before_start and pilot_open | A return open at power-up blocks enable. An open J6 pilot during operation requests a trip in 2.2 µs. |
| one_sided and negative_only | With all five positive rails drawing 500 mA each, the idle negative socket reaches -3.396 V during the break. With negative loads only, the idle positive socket reaches +3.396 V. |
| [added_path and late_break](verification/acceptance.csv) | A 1 mΩ ground path from the bar leaves detection intact. A break just after the J6.2 test slot takes 4.543 ms to detect. |

These times assume a 0.5 ms slot and a 5 ms cycle. A break beyond the bar, a split bar, a shorted return MOSFET or multiple faults require separate evaluation. Stored charge can remain after shutdown. Isolate every source and verify discharge before handling.

## What permits startup

[U604](https://www.ti.com/lit/ds/symlink/sn74hc74.pdf) clears both flip-flops while PASS is low. After PASS rises, the first rising edge of U601 carry sets FRESH. The next rising edge sets QUALIFIED and allows Q556 to drive the output optocouplers. Q631 and Q632 check for missing pulses during operation.

The [edge and pulse counts](verification/clock_edges.csv) cover 180 through 454 ms. In grid25.cir the request arrives at 399.179 ms. Carry edges at 400 and 405 ms qualify the outputs and RUN crosses 2.5 V at 405.014 ms. In clock_stop.cir, clock_one.cir, clock_high.cir, clock_never.cir and frozen_one.cir the outputs stay disabled throughout the saved interval. In clock_running.cir and frozen_run.cir the last rising edge occurs at 410 ms. RUN falls at 447.399 ms. The watchdog therefore allows about 37.4 ms of continued operation in those cases. The [logic model](methods.md) omits flip-flop recovery time, metastability and supply sequencing. Verify the actual switching times and behavior when the clock resumes.

## Positive 5 V regulation

U1 senses +5V_REG at TP9 before the bead, U11, R202, switches and cable. The supplier [selects R112](assembly.md#supplier-selection-of-the-5-v-divider) with R113 at 75 kΩ. The 10.1 kΩ nominal value gives 5.055 V at TP9 for 0.600 V feedback. At J5.3 the minimum in high_constant.cir is 4.812 V with extra losses. The [stress case](verification/acceptance.csv) j5_stress.cir gives 4.777 V with the regulator at 5.025 V, 30 mΩ leads and extra losses. The fixed_low.cir case with nominal parts reaches 4.737 V and fails the 4.750 V lower limit.

## J6 regulation margin

The [LMR51420 data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf#page=5) gives a 0.591 to 0.609 V feedback reference range. R118 and R117 are 22.6 kΩ and 5.05 kΩ. R123 and R122 are 174 Ω and 39 Ω. The supplier [selects R710 and R711](assembly.md#supplier-calibration-of-the-33-v-pair) in parallel with R117 and R122. At a 0.600 V reference, 158 kΩ and 1.10 kΩ give +3.371 and -3.372 V before distribution losses. U13 references feedback to its own negative rail.

The [calibration calculation](verification/trim.csv) and [selection bounds](verification/trim_limits.csv) include resistor and meter errors at calibration. Each assembled board must maintain 3.355 to 3.380 V magnitude at both regulators over the qualified operating range. At the sockets the provisional ±5% range is 3.135 to 3.465 V in magnitude.

| Rev 10 deck | Positive socket | Negative socket | Condition |
|---|---:|---:|---|
| constant500.cir | +3.194 V | -3.214 V | 500 mA constant demand on each rail |
| low_ref.cir | +3.194 V | -3.212 V | Low reference with supplier selection |
| weak_corner.cir | +3.174 V | -3.197 V | Low reference with selection, 15% extra copper resistance and 50% extra switch resistance |
| screen_low.cir | +3.159 V | -3.182 V | Both regulators at 3.355 V with extra losses |
| return_stress.cir | +3.152 V | -3.375 V | Five positive 500 mA loads, 3.355 V regulators, 30 mΩ leads, return copper and half socket capacitance |
| fixed_low.cir | +3.124 V | -3.148 V | Nominal trim retained at the low reference with extra losses |

The [stress cases](verification/acceptance.csv) distinguish a calibrated unit from a unit fitted with nominal values. In fixed_high.cir the nominal trim at the high reference gives 64.3 and 71.4 mA peak dump currents before the load step. In screen_high.cir the 3.380 V endpoint gives zero modeled dump current with the same 0.5% low clamp threshold. A single room-temperature measurement cannot establish drift, yield or stability.

The [5 ms scan](verification/scan_cycle.csv) gives 0.907 and 0.949 mV peak-to-peak on the positive and negative sockets with five positive resistive loads sized for 500 mA each. With constant positive loads and [individual return trace resistance](verification/return_routes.csv), return_copper.cir gives 1.083 and 1.085 mV. Ten balanced constant loads give about 0.002 mV on each side. The averaged model omits converter switching noise.

## Coils and motors

D401 through D410 are [SS34 diodes](https://jlcpcb.com/partdetail/C8678) at the outputs. Pin 1 connects to the positive jack on positive rails and to board common on negative rails. When both wires remain connected, current can circulate through the diode while the switches open. A break at the winding interrupts that path. The supplier must provide a [local clamp at a fixed-polarity winding](../../simulation/ltspice/rail_steps/inductive/README.md) for any supplied inductive fixture.

Each channel also has a [TLV1805DBVR](https://www.ti.com/lit/ds/symlink/tlv1805.pdf), [LM4041AIM3-1.2/NOPB](https://www.ti.com/lit/ds/symlink/lm4041-n.pdf), AO3400A and a 2512 dump resistor. The comparator draws power from the output. J6 can fall below the comparator's 3.3 V minimum supply. Verify recovery, reverse supply stress, comparator delay, diode leakage, gate voltage and the pulse ratings of the resistor and MOSFET. A driven motor can keep supplying energy after cutoff. At 15.45 V a 30 Ω dump would dissipate 7.96 W continuously. The assembly lacks a qualified sustained regeneration limit and independent dump overtemperature protection.

## Simulated voltage and fault response

The [43 panel decks](verification/socket_panel.zip) model the board with its guarded socket assembly. The [signed results](verification/socket_panel.csv) report each socket relative to its local return. The [43 board cases](verification/cases.zip) and [board table](verification/routed.csv) use lumped lead allowances without the panel capacitors. In the board-only one_sided.cir case, the idle negative socket reaches -3.424 V during the break. The [28 additional cases](verification/acceptance.zip) examine conductor continuity and proposed supplier limits. A blank trip time means no trip request through 454 ms. Use the [behavioral studies](../../simulation/ltspice/rail_steps/protected_outputs/README.md) separately for timing and ripple sensitivity.

| Rev 10 deck | LTspice result |
|---|---|
| grid25.cir, light_cap.cir, heavy_cap.cir | Ten nominal 25 mA resistive loads present at startup. The early-trip cases start without tripping with 10, 8 and 12 µF effective reservoir capacitance. |
| grid_leak.cir, broken.cir | The 750 µA local load starts without tripping at the base early corner. An open +15 V charging path prevents turn-on. |
| grid50.cir, grid100.cir, late.cir | The 50 and 100 mA steps run without tripping. A nominal 30 mA negative load on the 25 mA setting at the late corner requests a trip in 12.6 µs. |
| grid500.cir, bare500.cir | With ten resistive loads sized for 500 mA, J6.3 settles at +3.199 V with sinks and +3.198 V without. |
| constant500.cir, high_loss.cir | Ten constant 500 mA loads give +3.194 V and -3.214 V at J6. Adding 15% trace resistance and 50% MOSFET resistance to the resistive case gives +3.182 V. |
| grid_stall.cir | A 1 mH, 3 Ω winding across J6.3 and its return reaches 580 mA. Shutdown starts after 241 µs and the diode limits the modeled negative excursion to -0.458 V. |
| motor.cir, motor_slow.cir | The same winding with 4.2 V initial back EMF requests a trip in 84.9 µs. A 0.33 or 5 µs dump time constant gives +3.440 or +3.444 V peak. |

The [threshold calculation](verification/thresholds.csv) evaluates 8,192 combinations per setting. At the 25 mA setting, the base range is 27.332 to 29.548 mA. The [wider error range](verification/thresholds_wide.csv) is 26.677 to 30.217 mA. The wide_early.cir stress case trips during startup at 433.206 ms. The supplier must verify a 27.5 to 29.5 mA rising trip point on every channel across the qualified temperature range.

In limit_fast.cir the 24 ms ramp with 750 µA local load per socket gives a 27.123 mA peak without a trip at the lower acceptance endpoint. At the upper endpoint, limit_negative.cir and limit_positive.cir request shutdown in 12.3 and 13.3 µs under nominal 30 mA overloads. See the [model assumptions](methods.md#trip-range-and-startup) before interpreting the thresholds.

## Sixteen underside heatsinks

![Four rows of four sinks below the converter end](bottom.png)

HS1 through HS16 use 14 × 14 × 10 mm envelopes on 22.5 mm centers. The STEP offsets place each 0.25 mm insulating bond and 25 pins below the PCB. The [mechanical table](verification/mechanical.csv) gives both views for this board. The rear coordinates in the [185 mm study](../../mechanical/rear_array/README.md) apply only to that board.

The [48 thermal cases](verification/thermal.csv) use the [pad losses](verification/pad_losses.csv) and the actual six copper plots, holes and 1,882 vias. The [thermal calculation](thermal.py) uses a 1 mm grid, 25 °C air and 8 W/(m²·K) on exposed faces. Each sink replaces the air film at its bond. The assumed resistance includes the bond and sink. The table uses the upper 3.2 mA monitor assumption.

| Condition | Bare front | Front with 16 sinks at 60 °C/W each | Rear PCB with sinks | Hottest sensor site with sinks |
|---|---:|---:|---:|---:|
| Idle | 51.6 °C | 46.3 °C | 37.1 °C | 34.4 °C |
| Ten 100 mA loads | 50.9 °C | 45.9 °C | 37.2 °C | 34.4 °C |
| Ten 250 mA loads | 52.6 °C | 47.0 °C | 38.3 °C | 35.3 °C |
| Ten 500 mA loads | 58.9 °C | 51.0 °C | 42.3 °C | 41.1 °C |

At 22 °C ambient and 60 °C/W per installed sink, the [calculated front peak](verification/ambient.csv) is 43.3 °C at idle and 42.9 °C at 100 mA per rail. At 25 °C ambient, the full-load front peak ranges from 48.7 to 53.1 °C for 30 to 100 °C/W per sink. Even the lowest estimate exceeds the 45 °C target. The 43 °C accessible-contact stop applies separately. The calculation excludes sustained fault heat, trapped air, guard restrictions and bond variation. Board temperature does not establish component junction or exposed fin temperature.

## Supplier scope and verification

See [assembly and cost requirements](assembly.md) and [simulation methods](methods.md). The [ERC](verification/erc.rpt) and [DRC with schematic parity](verification/drc.rpt) reports cover the enabled KiCad checks. Passive symbol pins limit electrical rule coverage. The [Gerbers and drills](gerbers/) and local engineering ZIP describe this PCB only. Do not submit the package, power a prototype, or reproduce the simulated faults by live rewiring. The supplier must qualify the complete unit under a revised test plan with current limits, energy limits, discharge checks and stop conditions.
