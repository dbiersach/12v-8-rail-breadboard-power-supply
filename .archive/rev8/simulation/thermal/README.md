# REV8 board temperatures and cooling studies

**Use the [four bonded heatsinks study](four_heatsinks/README.md) for the specified assembly.** Its [maps](../../verification/thermal/REV8-four-heatsinks.pdf) show the 14 mm bases. The data below describe the board without heatsinks and alternative cooling assumptions.

## Bare board reference at ten simultaneous 500 mA loads

At 19 V at J1 and 30 °C ambient, the model predicts a 59.0 °C front peak near U5 (+12 V) and a 54.8 °C rear peak near U12 (electronic fuse). The 1.0 °C margin to the provisional 60 °C board stop is smaller than the changes from varying the grid or cooling assumptions. A continuous rating requires measured performance in the final assembly.

[Both sides and close-ups](../../verification/thermal/REV8-temperature-maps.pdf) · [Surface temperatures](../../verification/thermal/surface-temperatures.csv) · [Bench guide, pages 1, 20, 21 and 24](../../output/pdf/Rev8-Bench-Test-Guide.pdf)

![Full-load temperature map of the entire REV8 board](../../verification/thermal/full-board-30C.png)

The dots locate component centers. Tags show estimated pad averages, which can differ from the hottest cell within a footprint. In the [paired views](../../verification/thermal/plugtyp-30C.png) crosses mark the hottest surface cells. The underside view flips the board around its vertical axis. Both axes refer to the lower left on the component side. The front peak lies at (41.25, 102.25) mm and the rear peak at (16.25, 90.25) mm. The 0.5 mm grid sets the precision of these coordinates.

| Air and case | Front mean / peak | Rear mean / peak | U14 | U15 | U16 | U19 |
|---|---:|---:|---:|---:|---:|---:|
| [20 °C](../../verification/thermal/plugtyp-20C.png) | 36.2 / 49.0 | 35.9 / 44.8 | 42.9 | 39.3 | 37.6 | 41.7 |
| [25 °C](../../verification/thermal/plugtyp-25C.png) | 41.2 / 54.0 | 40.9 / 49.8 | 47.9 | 44.3 | 42.6 | 46.7 |
| [30 °C](../../verification/thermal/plugtyp-30C.png) | 46.2 / 59.0 | 45.9 / 54.8 | 52.9 | 49.3 | 47.6 | 51.7 |
| [30 °C, extra loss without shutdown](../../verification/thermal/loss-30C.png) | 54.5 / 77.6 | 54.0 / 69.3 | 65.7 | 59.8 | 56.9 | 64.1 |

All temperatures are in °C. The switch columns give board temperatures averaged over solder pads. Fixed heat and cooling coefficients make ambient changes shift every cell equally. The extra-loss projection assumes indefinite operation with shutdown omitted. A switch could interrupt power first. Do not reproduce that stress case on hardware.

## Why the input area heats up

![Input components, local losses and pad estimates](../../verification/thermal/input-detail-30C.png)

U12 carries about 2.501 A. With 31 mΩ in the electrical model, the internal switch dissipates about 2.501² × 0.031 = 0.194 W. The [TPS26630RGER data sheet](https://www.ti.com/lit/ds/symlink/tps2663.pdf) lists 30.44 mΩ typical at 25 °C junction temperature. The assumption of 53 mΩ and the higher current in loss.cir raise this loss to 0.429 W. The nine vias under exposed pad 25 help conduct heat into the board.

In the linear model, multiply each [site loss](sources.csv) by the U12 response to 0.1 W in [local_response.csv](local_response.csv) and divide by 0.1 W. U12 itself accounts for 7.0 °C of its 27.4 °C pad rise. L5 contributes 2.6 °C, Q2 contributes 2.0 °C, L6 contributes 1.5 °C, L7 contributes 1.7 °C and F1 contributes 1.0 °C. Heat from the remaining circuitry accounts for the balance. U14 dissipates about 0.019 mW. It senses heat arriving from nearby copper.

The modeled U12 pad reaches 57.4 °C, compared with 52.9 °C at U14. Neither value represents the temperature of a surface students can reach. Avoid contact with both exposed faces. The 60 °C electrical trip cannot prevent contact burns. [DGUV Table 5](https://publikationen.dguv.de/widgets/pdf/download/article/3866#page=69) gives a one-minute burn threshold of 51 °C for uncoated metal. Apply the separate provisional 43 °C screen on page 24 to surfaces students can hold. Verify the material, duration, measurement uncertainty and applicable limits.

## What the four switches cover

| Front switch | X, Y in mm | Adjacent components | Center distances |
|---|---|---|---|
| U14 | 26.80, 84.80 | U12 and U5 | 9.9 and 22.6 mm |
| U15 | 41.00, 31.75 | U6 (-12 V) and U13 (-3.3 V) | 9.8 and 10.8 mm |
| U16 | 86.00, 31.75 | U4 (-15 V) and U7 (-5 V) | 9.8 and 10.8 mm |
| U19 | 41.90, 104.80 | U5 (+12 V) | 3.3 mm |

The [schematic](../../19v-10rail-rev8-schematic.pdf), [pad nets](../../verification/19v-10rail-rev8-d356.net), [fitted BOM](../../jlcpcb/19v-10rail-rev8-jlcpcb-bom.csv) and [placement list](../../jlcpcb/19v-10rail-rev8-jlcpcb-cpl.csv) identify four top-side TMP302ADRLR switches. Each has pins 1 and 2 on GND_IN, pin 3 on ENABLE and pins 4, 5 and 6 on THERM_BIAS. C90 through C93 provide 100 nF each. The first three sit 2.7 mm from their switches. C93 sits 2.9 mm from U19. The nominal rising threshold is 60 °C with 10 °C hysteresis. [TI specifies](https://www.ti.com/lit/ds/symlink/tmp302.pdf) up to ±2 °C trip error under its test conditions and up to ±0.5 °C/V supply dependence. The modeled bias relative to GND_IN is 2.333 V nominal and 2.120 V in the extra-loss case. Each switch responds to its own die temperature. Its output gives no temperature readout.

U19 shares the ENABLE line, THERM_BIAS and GND_IN. Its return stays separate from U5 pin 1 on GND. The [TI TMP302 data sheet](https://www.ti.com/lit/ds/symlink/tmp302.pdf) gives a 1.4 to 3.6 V operating range and 8 µA typical, 15 µA maximum per device. For four switches at 15 µA each, the 20 kΩ / 3 kΩ divider drops an additional (60 minus 32) µA × 2.609 kΩ = 73 mV relative to the model. At fixed source voltage, that leaves about 2.05 V in the extra-loss case before tolerance and other leakage. Verify the bias across line and temperature, startup and discharge, ENABLE leakage, shutdown and release. The model omits switching noise, actual sensor dynamics and production tolerances.

Python adds 0.10 W to one site at a time to distinguish local heating from the general rise. Each table entry is an increase in °C.

| Extra heat at | Source pads | U14 | U15 | U16 | U19 |
|---|---:|---:|---:|---:|---:|
| U12 | 3.59 | 1.54 | 0.44 | 0.29 | 0.78 |
| U3 | 4.48 | 0.38 | 0.33 | 0.35 | 0.58 |
| U4 | 3.22 | 0.29 | 0.52 | 1.01 | 0.30 |
| U5 | 4.66 | 0.72 | 0.41 | 0.34 | 1.64 |
| U6 | 3.35 | 0.44 | 1.15 | 0.53 | 0.37 |

U19 responds 2.26 times as strongly to local U5 heat as U14 does. Its pads nevertheless sit 7.3 °C below the nominal U5 area peak. No switch closely tracks U3. A switch senses its own die, so the test engineer must measure hot spots directly.

## Cooling options for a 45 °C board target

![Three cooling cases with a common scale](../../verification/thermal/cooling-comparison-30C.png)

This comparison starts with no heatsink or fan. The [cooling sweep](cooling.csv) compares hypothetical changes at 30 °C ambient using identical sources. Each rear patch replaces the air film over a 12 × 12 mm square with an assumed net 60 K/W path from the board to air, distributed uniformly across that area. The approximation includes the bond and sink in one resistance. It omits fin geometry, lateral conduction within the sink and obstruction of surrounding airflow.

| Location behind the board | U12 pad | U14 pads | Front mean | Highest surface cell |
|---|---:|---:|---:|---:|
| No sink | 57.4 °C | 52.9 °C | 46.2 °C | 59.0 °C |
| U12 | 52.1 °C | 48.6 °C | 45.0 °C | 56.9 °C |
| U14 | 53.5 °C | 48.8 °C | 45.0 °C | 56.9 °C |
| U5 | 55.4 °C | 50.9 °C | 45.0 °C | 56.7 °C |
| U12 and U5 | 50.7 °C | 47.2 °C | 44.0 °C | 55.9 °C |

The [U12 sensitivity sweep](input_sink.csv) varies the same rear patch from 30 to 60 to 100 K/W. U12 reaches 48.7, 52.1 and 54.0 °C, respectively. The corresponding board peaks are 56.3, 56.9 and 57.6 °C. Lower resistance means better cooling. All three cases miss the 45 °C goal. The sink is electrically isolated in this calculation and has no specified commercial counterpart.

At 60 K/W, a rear sink behind U12 lowers its pad by 5.3 °C, while the peak moves near U18 and drops only 2.1 °C. Behind U14, the sink cools the switch more than the source. Direct package-top bonding would require a different thermal model. TI lists junction-to-case thermal resistances of 23.2 K/W at the top and 2.8 K/W at the bottom for the U12 RGE package. The [U5 SOT-23 package](https://www.ti.com/lit/ds/symlink/lmr51420.pdf) has a 52.4 K/W top figure. [TI explains the test conditions](https://www.ti.com/lit/an/spra953d/spra953d.pdf). These figures alone cannot predict the benefit of a bonded heatsink. [JLCPCB treats heatsinks as secondary mechanical processing](https://jlcpcb.com/help/article/introduction-smt-mechanical-assembly-components). The [14 mm assembly](../../mechanical/heatsink-bonding.md) requires supplier confirmation.

| Assumed heat transfer per face, W/(m²·K) | Peak at nominal loss | Peak at extra loss, shutdown omitted |
|---|---:|---:|
| 12 | 48.8 °C | 62.0 °C |
| 16 | 46.8 °C | 58.3 °C |
| 20 | 45.6 °C | 56.1 °C |
| 24 | 44.7 °C | 54.8 °C |
| 30 | 43.8 °C | 53.4 °C |
| 40 | 42.9 °C | 52.0 °C |
| 60 | 41.9 °C | 50.4 °C |

The airflow sweep estimates heat transfer needed to approach 45 °C. REV8 has no fan. For 30 °C air, the lowest tested uniform coefficient meeting the 45 °C board target at nominal loss is 24 W/(m²·K). Even 30 W/(m²·K) leaves little margin. These coefficients describe heat transfer, not fan flow ratings. A supplier would need to design, install and verify guarded airflow across both faces, including blocked vents and fan failure. A passive alternative would require reducing losses and improving heat spreading at several sites. With the same cooling and a uniform reduction in all losses, the linear model requires about 3.739 W × 15 / 28.99 = 1.94 W total to reach 45 °C. This is a design target, not a prediction for particular replacements. Retain the protection settings and require measurements before selecting a cooling design.

## From ten loads to board heating

[plugtyp.cir](plugtyp.cir) and [loss.cir](loss.cir) copy the corresponding [REV8 averaged electrical studies](../ltspice/README.md) with extra saved vectors and power measurements. They use the same [supply model](../ltspice/supply.inc) and require no third-party device libraries. LTspice 26.2.1 runs Gear at 27 °C with UIC and a 1 µs maximum step for 275 ms. Each load ramps from zero to 500 mA over 251 to 252 ms. Each balanced pair has its own 35 mΩ return to TP4. The input reference is TP2. The 274 to 275 ms average sets a constant heat source for a separate steady-state calculation. The 275 ms electrical interval says nothing about thermal settling time.

| Electrical case | Loaded J1 | Input current | Jack power | Socket power | Board loss |
|---|---:|---:|---:|---:|---:|
| plugtyp | 19.00 V | 2.505 A | 47.604 W | 43.864 W | 3.739 W |
| loss | 17.38 V | 2.850 A | 49.530 W | 43.864 W | 5.666 W |

Nominal nameplate demand is 2 × (15 + 12 + 9 + 5 + 3.3) V × 0.500 A = 44.3 W. The electrical model gives slightly lower loaded socket voltages in aggregate. For example, 47.603611 W at J1 minus 43.864230 W delivered gives 3.739381 W of heat. The external adapter, cable and loads dissipate their own losses off the board. The nominal source uses a 35 mΩ source and 100 mΩ cable with the source adjusted to get 19 V at J1. The extra-loss deck assumes 18.05 V before the cable, 200 mΩ cable resistance, half the scaled capacitances, 53 mΩ in U12 and an additional 1.5 W on the bus. It is a sensitivity case outside the nominal plug range.

[heat_sources.py](heat_sources.py) allocates [LTspice branch results](measurements.csv) to [component positions and milliwatts](sources.csv). Each converter loses its input power minus delivered power. Mean winding current squared times the fitted 30 or 45 mΩ winding resistance goes to the inductor, and the remainder goes to the regulator. See the [inductor review](../../verification/inductor-review.md) for ripple and current limits. The additional 1.5 W splits equally across the ten regulators. The model shares each lumped 20 mΩ output path equally between shunt and socket sites, divides series losses by resistance and splits grouped bias loads across the associated devices. U12 receives the remaining power imbalance of less than 0.2 mW per case. The allocation does not resolve switching ripple, individual core losses, actual contact resistance or temperature feedback.

## Heat flow and uncertainty

[board_model.py](board_model.py) solves steady heat balance on four 370 × 230 grids. The [KiCad copper plots](../../renders/layers.pdf), [drill and stack files](../../jlcpcb/19v-10rail-rev8-gerbers.zip), [placement coordinates](../../verification/placement-kicad.csv) and pad nets set the geometry. The model uses 70, 35, 35 and 70 µm copper and 0.2104, 0.9554 and 0.2104 mm dielectric gaps. Copper conductivity is 390 W/(m·K) and laminate conductivity is 0.30 W/(m·K) by assumption. At 50 µm raster resolution the solver counts continuous copper strips between adjacent cell centers. It approximates 736 via barrels with 20 µm plating and connects each inner layer when copper covers over 20% of the surrounding 0.5 mm square. It masks the four mounting holes. It omits heat flow through hardware, through-hole leads, edges and cables.

Heat enters the front copper through pad overlap, using pad 25 for U12 and pad 31 for U4 and U6. For eight SOT-23 converters a common node links the pads. Its assumed conductance scale uses the reciprocal of the 23.3 K/W junction-to-board figure in the [LMR51420 data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf). This is an approximate way to share lead heat. The model does not calculate junction temperatures or direct cooling of package bodies.

The [installation specification](../../mechanical/integration-bom.csv) excludes an enclosure. Allow at least 20 mm below the fins on the open board. The model assumes still air and linear heat loss from each face, combining natural convection and radiation. The coefficients below are sensitivity assumptions in W/(m²·K), pending measured performance of the final assembly. See [TI AN-2020](https://www.ti.com/lit/an/snva419c/snva419c.pdf) for background on board cooling.

| At 30 °C with 3.739 W | Front / back coefficient | Front peak | Rear peak | U14 pads |
|---|---|---:|---:|---:|
| Reference guard | 5 / 6 | 59.0 °C | 54.8 °C | 52.9 °C |
| Restricted cooling | 3 / 4 | 68.9 °C | 65.1 °C | 63.1 °C |
| Better cooling | 8 / 8 | 53.3 °C | 48.7 °C | 46.9 °C |

At the reference cooling rates, 1.717 W leaves the front and 2.022 W leaves the back. The solver checks the heat balance to 0.0000001 W. The mean rise agrees with the simple estimate of 3.739 W divided by 0.185 m × 0.115 m × 11 W/(m²·K), about 16 °C.

The local maximum does not converge across the tested grids. With the same cooling, the 1 mm grid gives 61.7 °C near U12 and the 1.25 mm grid gives 59.1 °C near U5. At 0.5 mm, allowing copper to spread heat by area fraction across gaps gives 54.2 °C, while removing the SOT-23 lead coupling gives 65.6 °C. These cases test modeling choices. They provide no statistical bounds. Actual air movement, bench clearance, material properties, dissipation and thermal lag require measurements.

## Reproduce the maps

Use Python 3.12 with NumPy, SciPy, Pillow and ReportLab, plus Poppler's pdftoppm on PATH. The scripts resolve paths from their own folder. Run these commands in this directory with the REV8 tree intact.

    python board_model.py
    python board_model.py --cooling
    python board_model.py --input-sink
    python temperature_maps.py

The first command reads the saved electrical results and writes the heat sources, [balance and sensitivity cases](balance.csv), [nominal pads](plugtyp_pads.csv), [extra-loss pads](loss_pads.csv), local responses and four rise grids. Each grid starts at (0.25, 0.25) mm. Columns advance in X and rows in Y by 0.5 mm, in the same physical coordinates on both faces. Add the air temperature to the rise in kelvins. NaN marks mounting holes. The second command writes cooling.csv and the 20 and 30 W/(m²·K) rise grids. The third writes the U12 comparison and the 60 K/W front grid. The fourth exports the PDF, seven PNGs and summary CSV.

To refresh the electrical inputs, run LTspice in batch mode with -b on each thermal deck. Keep the relative include and matching plot files. Place plugtyp.log and loss.log beside the decks, then run python extract_measurements.py before the four commands above. The extractor checks the branch count and agreement with the [electrical results](../ltspice/results.csv). Keep raw waveforms and logs outside the release.
