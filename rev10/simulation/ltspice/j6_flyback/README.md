# Rev 10 J6 flyback and startup limits

D55 and D56 limit short reversals at J6 while the circuit stays connected. Neither diode blocks another supply. Never drive a socket from an external source. The fault decks describe possible misuse only. The [supplier test guide](../../../output/pdf/Rev10-Bench-Test-Guide.pdf) governs isolation, discharge and stop conditions.

## The 25 mA range

A discharged external capacitor draws current as the rail rises. The current through the shunt is real, even when the experiment draws very little once it starts. The [charging study](../startup/charging.csv) estimates which channels can request shutdown. With 10 µF on one rail at a time and no other demand, +12 V and all five negative rails exceed the nominal comparator threshold. A request from any rail can stop all ten.

The [filter decks](filters/) test two proposals on these six channels. Neither is fitted. The first uses the five existing 22 kΩ resistors R260 through R264, one more 22 kΩ resistor for U21 and six 100 nF capacitors on the comparator side to GND_IN. The second adds a 1 kΩ resistor and a [BAS70H,115](https://assets.nexperia.com/documents/data-sheet/BAS70H.pdf) in series across each 22 kΩ resistor to charge the capacitor faster during large faults.

| [Delay deck](filters.csv) | Extra placements | Estimated parts per board | 50 mA step at 25 mA | 1 A step at 500 mA |
|---|---:|---:|---:|---:|
| [Fitted circuit approximation](filters/delay_1f.cir) | 0 | $0 | 4.14 µs | 6.10 µs |
| [22 kΩ and 100 nF](filters/delay_100n_buffer.cir) | 7 | $0.0253 | 1.72 ms | 2.54 ms |
| [With diode bypass](filters/delay_100n_fast.cir) | 19 | about $0.27 | 1.53 ms | 143 µs |

The [parts table](../../../verification/two-board-cost.csv) gives $0.0039 per C14663, $0.0019 per C31850 and $0.0015 per C21190. The bypass estimate assumes $0.0392 per [C426766](https://jlcpcb.com/partdetail/C426766). Recheck availability and prices before selection. The estimates exclude attrition, feeder setup, assembly, routing and supplier qualification. Neither proposal adds an IC. The unity sources represent ideal monitor outputs. The diode model approximates the forward curve and omits leakage variation and board coupling.

The delay decks start at zero load. They measure from the midpoint of a 100 ns current rise to the first crossing of 1.1315 V or 3.699 V. The 1 fF case approximates an unfiltered comparator input. The model uses a 30 kHz monitor pole, 27 °C, Gear and a 100 ns maximum step. These times exclude comparator, latch and converter shutdown delays.

The guard decks use the [ten-rail startup conditions](../startup/README.md) with 10 µF per rail. At zero demand both proposals stay below 1.1315 V. At 80 nF effective capacitance the +12 V margin falls below 1.1 mV. With 100 nF and 5 mA per rail, [the filter](filters/guard_buffer_draw5ma.cir) reaches 1.14225 V on +12 V and 1.13210 V on -15 V. [The bypass circuit](filters/guard_fast_draw5ma.cir) reaches 1.14292 V and 1.13380 V respectively. Both can miss the startup target while delaying a real overload on every SW2 setting. Neither result supports changing the protection timing.

## J6 clamp paths

The [schematic](../../../19v-10rail-rev10-schematic.pdf), [board](../../../kicad/19v-10rail-rev10.kicad_pcb), [parts list](../../../jlcpcb/19v-10rail-rev10-jlcpcb-bom.csv) and [placements](../../../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv) specify two [MDD SS34 diodes](https://jlcpcb.com/partdetail/C8678). D55 pin 1 connects to R203 pin 2 and pin 2 to ground. D56 pin 1 connects to ground and pin 2 to R204 pin 2. J6.2 is the common return. F13 and F14 sit between the clamp nodes and J6.3 and J6.1 respectively. Each 0451001.MRL fuse carries external clamp current. Neither fuse protects a short on its converter side, including at C146 or C158. D23 and D24 remain at the converter reservoirs.

The [output decks](outputs/) use a fitted diode equation based on the [MDD SS34 family curves](https://xonstorage.blob.core.windows.net/pdf/microdiodeelectronics_ss33_apr22_xonlink.pdf). No vendor transient or destruction model is included. The nominal model uses 50 mΩ for each shunt, 78 mΩ for the fuse, 12 and 47 mΩ for lumped connections, 25 mΩ bead resistance and 50 nH plus 10 mΩ in each lead. GND is node 0 for the positive branch and g for the negative branch. Node 0 on the negative branch is the local converter reference.

### Coil discharge

The [positive](outputs/p_coil_flyback_nom.cir) and [negative](outputs/n_coil_flyback_nom.cir) cases start with charged rail capacitors, 2 nF socket capacitance, the drive off and 480 mA flowing in 100 mH with 6.6 Ω winding resistance. Stored energy is 0.5 × 0.100 H × (0.480 A)^2 = 11.52 mJ. Gear uses a 100 ns maximum step through 8 ms at 27 °C. The [results](outputs.csv) use the expected rail polarity for fly and monitor. Negate those columns for signed negative-rail excursions.

| J6.3 result | [Reservoir diode and fuse before shunt](outputs/p_coil_reference.cir) | [D55 and fuse at socket](outputs/p_coil_flyback_nom.cir) |
|---|---:|---:|
| Lowest socket voltage | -0.470 V | -0.410 V |
| Lowest shunt tap voltage | -0.447 V | -0.349 V |
| R203 current at 5 ms | 333 mA | 140 mA |

The negative socket reaches about +0.410 V. The comparison includes fuse position and routing. Peak shunt current remains about 480 mA. The lower tail current does not prove that U23 survives. The [INA214 data sheet, section 5.1](https://www.ti.com/lit/ds/symlink/ina210.pdf) sets a lower common-mode limit of 0.1 V below the device ground for version C. Its exception requires limiting pin current to 5 mA. The tap reaches -0.349 V relative to board ground. The model does not establish the internal pin current or offset between board ground and GND_IN. An unplugged coil loses its path through the board. A spinning motor can also feed current back with normal polarity.

### External supplies

The wrong-polarity source reverses over 10 µs. The [unpowered 1 Ω case](outputs/p_offwrong1_flyback_nom.cir) gives 3.90 A through F13 and 1.46 W in D55 over 3.9 to 4 ms. With [6.8 Ω](outputs/p_offwrong_flyback_nom.cir) the current falls to 0.667 A, below the 1 A fuse rating. The model treats the fuse as a resistor. It cannot predict clearing, diode survival or sustained heating.

In the [powered reversal](outputs/p_wrong1_flyback_nom.cir) the shunt peaks at 6.41 A. The modeled latch responds about 7.2 µs after the ramp starts, but the external source keeps forcing current. With [matching polarity](outputs/p_feed1_flyback_nom.cir), 5 V through 1 Ω drives current backward without a forward trip. The isolated 200 µF bus reaches 22.45 V in the observation window. Other rails and the real adapter can change that voltage. The powered decks use a behavioral latch with finite charging current. Two preliminary runs with abrupt latch switching timed out. All cases in the table complete with the supplied models.

### Drop, ripple and noise

The [positive](outputs/p_quiet_flyback_nom.cir) and [negative](outputs/n_quiet_flyback_nom.cir) switching approximations apply 19 V, 10 µF with 20 mΩ series resistance at the load, and a 25 to 500 to 25 mA pulse with 10 µs transitions at 3.5 and 5.5 ms. The nominal runs use 27 °C, Gear and a 10 ns maximum step. Average V(dut,ret) over 3.3 to 3.5 ms and 5.3 to 5.5 ms.

| Rail | 25 mA | 500 mA | 500 mA span |
|---|---:|---:|---:|
| J6.3 | +3.324 V | +3.213 V | 11.2 µV peak to peak |
| J6.1 | -3.333 V | -3.222 V | 14.5 µV peak to peak |

The 475 mA increase costs about 110 mV per branch. Higher path resistance gives a transient minimum magnitude of 3.140 V on J6.3 and 3.145 V on J6.1, close to 3.135 V at the lower 5% limit. The fine and hot cases vary step size and temperature independently. The [noise deck](outputs/p_noise500_flyback_nom.cir) estimates about 0.084 µV RMS from 10 Hz to 20 MHz for the modeled network. The models omit converter noise sources, coupling and measurement pickup. The supplier must measure ripple, noise, regulation and stability on the finished assembly.

## Simultaneous startup

The [ramp decks](ramp/) use the weak source and ten simultaneous loads from the [startup study](../startup/README.md). Only 100 nF represents C69 on the board. With 500 mA demanded per rail the [22 nF case](ramp/ramp_22n_500ma.cir) gives +14.95 V on the +15 V rail over 271 to 275 ms. U12 spends 5.29 ms above 99% of its modeled current limit. At 27 nF and 100 nF the same rail averages only +0.015 and +0.014 V. The [results](ramp.csv) do not establish reliable loaded startup. The supplier must start unloaded.

## Reproduction

Use LTspice 26.2.1 in batch mode with each .cir file and its adjacent includes. The decks contain the stimulus, initial conditions, time steps, saved nodes and measurement windows. The [output](outputs.csv), [filter](filters.csv) and [ramp](ramp.csv) tables use SI units, including seconds for delays, amperes for current and volts for monitor peaks. Empty cells do not apply. Plot I(Rshunt) and I(Dcatch) for coil discharge, V(dut,ret) for load steps. For startup compare V(cmpp12) and V(cmpn15) with 1.1315 V. The [thermal calculation](../../lm76003/installed_sinks.csv) uses steady loads and excludes external fault dissipation.
