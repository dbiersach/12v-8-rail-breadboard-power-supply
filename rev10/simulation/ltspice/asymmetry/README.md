# Rev 10 J6.1 with only one polarity loaded

The REV10 circuit uses the same parts and protection settings as REV8. The electrical results here come from REV8. The saved decks do not include six-layer board parasitics.

R122 and R123 set U13 to -3.369 V and draw 15.4 mA from GND to the negative reservoir even when J6.1 is open. In [positive.cir](../positive.cir), the idle pin reaches -3.3689 V during a source dip. That leaves 96 mV to the provisional -3.465 V boundary at the board. The [waveforms](../../../../rev8/simulation/ltspice/asymmetry/response.pdf) and [comparison table](comparison.csv) separate the change during the dip from the steady voltage error. These are LTspice results. The board has no measured transient rating.

## What pulls the output negative

C148 and C149 connect the bus to U13 pin 1 at TP11. As the bus falls, the voltage across those capacitors cannot change instantly. The negative reservoir follows part of the fall. C150 returns to board GND and does not couple directly to TP11. With no active reverse current, the output load determines how quickly the excess charge leaves.

For a quick check, divide the 10.22 µF coupling capacitance by the total 10.22 + 88 + 22 + 22 µF and multiply by a 0.95 V fall. An ideal capacitive divider gives about 68 mV before load current, finite bus slew and path resistance. The fitted resistors can transfer about 15.4 µC in 1 ms. A 0.95 V change across 10.22 µF corresponds to 9.7 µC. The bus waveform matters because the same charge in a shorter time requires more current.

| Rev 8 comparison | R122 / R123 | Before dip | Minimum J6.1 | Change toward negative |
|---|---:|---:|---:|---:|
| [Shared values](original.cir) | 5.1 kΩ / 23.7 kΩ | -3.38796 V | -3.44398 V | 56.02 mV |
| [Same target with little preload](trim.cir) | 3.9 kΩ / 18 kΩ | -3.36896 V | -3.42487 V | 55.91 mV |
| [Intermediate load](middle.cir) | 102 Ω / 470 Ω | -3.36429 V | -3.38686 V | 22.57 mV |
| [Fitted](fitted.cir) | 39 Ω / 180 Ω | -3.36858 V | -3.36890 V | 0.32 mV |

The trim and fitted cases have identical resistor ratios. The 100-fold increase in divider current accounts for most of the change in the simulated swing. Under negative-only loading, [loaded.cir](loaded.cir) settles at -3.2321 V with 500 mA per negative output. The [negative-only control](loaded_original.cir) at -3.2515 V has about 19 mV less DC error under load. The fitted target balances the two extremes. At positive-only load the jack supplies 24.145 W versus 24.091 W with the shared values.

## What the controller model leaves out

The [TI LMR51420 data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf) describes lower feedback resistance for preloading on page 11. The 180 Ω upper leg lies below TI’s usual 10 to 100 kΩ range. TI discusses preloading for pulse-frequency operation. The fitted LMR51420XFDDCR uses forced pulse-width modulation and allows negative inductor current. Verify the low resistance, loop response, startup and local ground shifts in this inverting circuit.

The [main model](../supply.inc) limits the averaged U13 output command to 0 through 1.18 A. The [sink_original](sink_original.cir) and [sink_fitted](sink_fitted.cir) comparisons allow a small reverse command down to -50 mA as a sensitivity test. Both give about 0.32 mV of swing. This assumed floor does not represent the IC’s cycle-by-cycle current limit. The physical improvement may be much smaller than 56 mV. Neither model predicts switching ripple, discontinuities at startup, loop stability or the actual adapter waveform.

## Check the current path and heat

Follow [U13 in the schematic](../../../19v-10rail-rev10-schematic.pdf) and the [PCB](../../../kicad/19v-10rail-rev10.kicad_pcb) from GND through R123 to U13 pin 4, then through R122 to U13 pin 1. L10 is a 10 µH MWSA1004S-100MT. The U13 input-power calculation includes 30 mΩ for its winding. At 0.600 V across R122 the target relative to board GND is -0.600 V × (1 + 180 / 39) = -3.36923 V. R122 carries 0.600 V / 39 Ω = 15.38 mA. R122 dissipates 9.23 mW and R123 dissipates 42.60 mW. [Vishay TNPW060339R0BEEA](https://www.vishay.com/docs/28758/tnpw_e3.pdf) at R122 has 0.1% tolerance and a ±25 ppm/°C temperature coefficient. Use 100 mW as the conservative design allowance at 70 °C. R122 uses under 10% of that allowance. [Yageo RT0603BRD07180RL](https://datasheet.lcsc.com/datasheet/pdf/46d7760c582640714d605308a25a220a.pdf) ([C705730](https://jlcpcb.com/partdetail/C705730)) at R123 has 0.1% tolerance, ±25 ppm/°C and a 100 mW rating at 70 °C. Check local temperature and derating on the open board.

The Vishay 0603 body measures 1.55 × 0.85 mm nominally. The Yageo RT0603 body measures 1.60 × 0.80 mm nominally. R123 pad 1 connects to GND. Pad 2 connects to U13_FB and R122 pad 1. The board has 0.80 × 0.95 mm pads with a 0.85 mm gap. These dimensions fall between Vishay’s [IEC and IPC reflow examples](https://www.vishay.com/docs/28950/recsoldpaddims-drabeyresfus.pdf). Confirm paste and solder fillets on the JLCPCB overlay. The nominal resistance, preload and thermal noise at a given temperature stay the same. The averaged model omits resistor excess noise and switching pickup.

The load sits upstream of FB14, F14 and R204. The external current thresholds do not include it. Allow for the extra current at U13 and L10 even on the 25 mA range. Check R123 heating and ground gradients near the feedback trace. R55, SW2, shutdown, current sensing, the positive U2 divider and both local bypass capacitors keep their specified values. See the [assembly requirements](../../../jlcpcb/README.md) and [cost comparison](../../../verification/cost-review.md).

## Bounds at the socket and the experiment

The [fitted high](vishay_high.cir) and [fitted low](vishay_low.cir) cases use TI reference limits of 0.609 and 0.591 V. Over a 50 °C change each resistor allows 0.1% initial error plus 0.125% drift. The limits are independent. The high case uses 38.91225 Ω at R122 and 180.405 Ω at R123. The low case uses 39.08775 Ω and 179.595 Ω. The errors oppose each other to stress the ratio. The [high](high.cir) and [low](low.cir) comparison decks assume ±50 ppm/°C for both resistors. All four runs increase coupling by 10% and halve U13 output capacitance. They set resistor values explicitly at a solver temperature of 27 °C.

| Drift limit per resistor | Positive loads, J6.1 minimum | Against remote return | Negative loads, J6.1 maximum | Against remote return |
|---|---:|---:|---:|---:|
| ±25 ppm/°C fitted | -3.4321 V | -3.4496 V | -3.1684 V | -3.1509 V |
| ±50 ppm/°C comparison | -3.4392 V | -3.4567 V | -3.1617 V | -3.1442 V |

A 500 mA return through 35 mΩ shifts the reference by 17.5 mV. With the fitted parts the remote margins to ±5% are 15.4 mV to -3.465 V and 15.9 mV to -3.135 V. The [LTspice results](comparison.csv) use J6.1 relative to TP4 for the pin columns and the remote return for the remote columns. Real ripple, shunt and fuse heating, contact loss and wiring could exceed them. The [light_control](light_control.cir) and [light](light.cir) decks instead assume 40% effective coupling and 70% effective output capacitance. The swing falls from 23.16 to 0.13 mV with the preload. Actual capacitance under DC bias needs measurement.

Use the [test guide](../../../output/pdf/Rev10-Bench-Test-Guide.pdf) prerequisites and stop rules on pages 1 and 4. With power disconnected and discharge verified, prepare isolated differential channels for TP11 to TP4, J6.1 to J6.2 and the remote return. Use only the approved DC dip on page 7. Follow pages 11 and 12 for opposite loads. Save both the signed extremes and the pre-dip average. Report resolution and noise. Check temperatures on page 21. Never rewire under power or bypass protection.

## Reproduce the comparison

Run a copy of each .cir with its matching .plt and [divider.inc](divider.inc) using LTspice 26.2.1 in batch mode. These project decks use copies of [positive.cir](../positive.cir) and [negative.cir](../negative.cir) with separate U13 parameters and measurements. The [main study](../README.md) gives model terms and omissions. No external library is required.

The Gear solver uses initial conditions without a DC operating point, no compression and a 1 µs maximum step over 275 ms. Node 0 represents TP4. The 19 V source feeds the precharged 680 µF reservoir through 35 mΩ with a 4.74 A recharge ceiling. The cable adds 100 mΩ and 1.5 µH. Five same-sign loads rise from zero to 500 mA each over 251 to 252 ms. The source before the cable falls to 18.05 V over 260 to 260.1 ms and returns over 265 to 265.1 ms. Measure the 259 to 259.99 ms mean minus the 260 to 265 ms minimum for swing. Pin and remote extremes cover 250 to 275 ms. Jack power averages 274 to 275 ms. The same-sign loads share board GND through separate return leads.
