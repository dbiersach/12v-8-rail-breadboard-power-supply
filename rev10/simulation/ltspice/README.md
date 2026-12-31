# Rev 10 LTspice studies

For cooling decisions, use the [Rev 10 U4 and U6 loss study](../lm76003/README.md). The reference results here use 97.5 mW of fixed loss for each converter. The separate study uses TI efficiency curves for the two LM76003RNPR stages.

The REV10 circuit uses the same parts and protection settings as REV8. The electrical results here come from REV8. The saved decks do not include six-layer board parasitics.

The [supply runs](results.csv) and [overload runs](trip.csv) use LTspice 26.2.1 for Windows. These are project behavioral models adapted from copies of the Rev 7 studies. They require no external semiconductor model, symbol or licensed library. Keep the project terms with the decks. No third-party device model is included for redistribution.

Run a copy of a .cir file with its matching .plt and [supply.inc](supply.inc) in the same directory. LTspice batch mode uses the -b option with the deck filename. Use the measurement log for numbers. The plot definitions are viewing aids and have no interactive validation. The reported decks completed in batch mode.

## The four thermal switches

The supply and asymmetry models use 400 nF for C90 through C93 and a combined 32 µA load for U14, U15, U16 and U19. R70 and R71 form the 20 kΩ upper branch. R72 and R73 form the 3 kΩ lower branch. The [thermal decks](../thermal/README.md) give 2.333 V at THERM_BIAS relative to GND_IN in plugtyp and 2.120 V in loss. The model omits temperature trips, sensor power-up behavior, output leakage and die temperature. Verify the four open-drain outputs and the shared ENABLE path on the completed unit.

## The Mean Well GST90A19-P1M at J1

Rev 8 uses the [Mean Well GST90A19-P1M](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF), 19 V DC, 4.74 A, 90 W. The ±4% tolerance at the output plug gives 18.24 to 19.76 V. The three plug cases set the internal source to compensate for the model’s 35 mΩ source and 100 mΩ cable at the final load. The targets apply only to the settled plug voltage. The model can exceed the rated plug range before loading. Use the bench source for controlled endpoint tests. Never adjust the sealed adapter.

Bsource uses 4.74 A as a modeling assumption for reservoir recharge. The real adapter specifies overload protection at 110% to 150% of rated output power with automatic retry. The study omits the overload cycle, AC input, temperature derating, actual source impedance and closed-loop dynamics of the adapter. Its assumed capacitor and lead are independent of the manufacturer specifications. The source peak can differ from the cable current because the reservoir stores charge.

## Supply, converter and cable model

Node 0 represents TP4. Node gin represents TP2 across the return winding. The source charges a 680 µF reservoir initially at the specified voltage, with 40 mΩ series resistance. The model limits source recharge to 4.74 A through 35 mΩ. The lead includes 1.5 µH. The input path includes lumped fuse and winding resistance, a bidirectional clamp approximation, L7, the R56 and R57 damping paths and a forward-only reverse protection model. SW1 requests startup at 1 ms. The model holds shutdown through 181 ms. U12 has an assumed 2 µA ramp current, 100 nF ramp capacitor, 31 mΩ pass resistance and a hard current clamp.

For L2, L3, L8, L11, L12 and L13, the Bdraw terms in supply.inc and asymmetry/divider.inc include 45 mΩ for each MWSA1004S-150MT winding. At L1, L4, L9 and L10 the corresponding terms include 30 mΩ per MWSA1004S-100MT. The model uses 22 mΩ at L7. The loss terms combine switch and winding resistance. The [current calculations](../../verification/inductor-review.md) account for triangular ripple separately. Do not add all the winding watts to modeled jack power a second time.

Each averaged converter supplies its reservoir through a controlled source. Estimated control lag, current limits, resistance, fixed loss and load-dependent loss replace switching waveforms. For negative converters the conduction estimate increases with the ratio of output magnitude to bus voltage. Capacitor scaling affects only entries containing capfactor. Model tolerances otherwise stay nominal. The [theory guide](../../manual/Theory-of-Operation.pdf) gives the channel assignments and divider calculations.

Gear integration, 27 °C, initial conditions without a DC solution, no waveform compression, 1 µs maximum step, 0 to 275 ms. Loads rise from zero over 251 to 252 ms. The plug cases use a 0.10 Ω cable and a nominal 3.358 A U12 limit with no dip. Other nominal cases use a 0.10 Ω cable, 3.358 A U12 limit and a dip from 19 V to 18.05 V at 260 ms with recovery at 265 ms. Each transition takes 100 µs.

| Deck | External load | Conditions |
|---|---|---|
| [plugmin](plugmin.cir) | Ten at 500 mA each | 18.592 V internal source, 18.24 V at loaded J1 |
| [plugtyp](plugtyp.cir) | Ten at 500 mA each | 19.338 V internal source, 19.00 V at loaded J1 |
| [plugmax](plugmax.cir) | Ten at 500 mA each | 20.085 V internal source, 19.76 V at loaded J1 |
| [idle](idle.cir) | None | Nominal |
| [pair](pair.cir) | J4 only, 500 mA each polarity | Nominal |
| [positive](positive.cir) | Five positive rails at 500 mA each | Nominal |
| [negative](negative.cir) | Five negative rails at 500 mA each | Nominal |
| [full](full.cir) | Ten at 500 mA each | Nominal |
| [lowline](lowline.cir) | Ten at 500 mA each | 18.05 V, 0.20 Ω cable, half scaled capacitance, 3.358 A limit |
| [stress](stress.cir) | Ten at 500 mA each | Same low line, 2.963 A limit |
| [reduced](reduced.cir) | Ten at 400 mA each | Same low line and 2.963 A limit |
| [loss](loss.cir) | Ten at 500 mA each | Stress settings plus 1.5 W and 53 mΩ U12 resistance |
| [dip](dip.cir) | Ten at 500 mA each | Loss settings with a 19 V to 18.05 V dip and recovery |
| [upper](upper.cir) | Ten at 500 mA each | 19.95 V, 0.10 Ω cable, full capacitance, 3.769 A limit |
| [control](control.cir) | Ten at 500 mA each | Comparison only. Same low line as stress with 6.04 kΩ and the original 2.68 A limit |

The output columns give signed means relative to TP4 from 274 to 275 ms. Each center return has a separate 35 mΩ lead. Subtract the corresponding return voltage from the signed reading for the remote load. At J4 the positive-only case gives 0.500 A × 0.035 Ω = +17.5 mV on ret9. The negative-only case gives -17.5 mV.

In line-checks.csv, jack_final_V gives the final mean voltage directly for the plug cases. For the other cases it gives mean jack power divided by mean current over the same settled interval. Ijack and Pjack use cable current and jack voltage relative to gin over the final millisecond. The busmin column covers that millisecond. Busload and peak12 cover 250 to 275 ms. Plug and running are peak cable currents before and after 1 ms. Auxmin covers 245 to 275 ms. Span4 measures AUX5 relative to the negative 9 V monitor return over the entire run. Drop9 is the final mean return voltage.

With both signs loaded, subtract the negative voltage from the positive and multiply by the load current for each pair. In plugtyp.cir the jack supplies 47.604 W at 2.505 A. The ten sockets deliver 43.864 W. In full.cir the 19 V source lies upstream of the lead, so J1 settles at 18.655 V with 2.553 A and the socket sum is 43.864 W. The jack supplies 47.636 W. The difference is about 3.772 W, subject to loss assumptions. In control.cir only, the bus falls to 11.28 V and ideal load currents persist beyond compliance. Discard the implied loss at that point. The assumed input limits do not establish production tolerances.

## Current and voltage checks

The [input study](../../verification/input-margin.md) describes the limit equation and tolerances. The [line measurements](line-checks.csv) include U12 startup peak from 181 to 250 ms, input and bus minima and U12 load peak from 250 to 275 ms. Mean values use 274 to 275 ms. Bus, source and U18 span peaks cover the full run. Startup energy sums the time step times U12 voltage drop times current up to 250 ms. The near-limit columns sum sample intervals ending at or above 99.9% of the assumed clamp before and after 250 ms. The timing resolution depends on the adaptive time step.

The [rail measurements](rail-checks.csv) compare signed extremes from 250 to 275 ms against each nominal voltage relative to TP4. The ±5% criterion is a provisional simulation screen. The largest deviation among the main fitted cases is 2.9124% on -5 V in negative.cir. The [U13 comparison](asymmetry/README.md) isolates the effect of divider current on the idle -3.3 V output, including separate reverse-current and tolerance cases. With ten 500 mA loads the maximum is 2.91% on -5 V in full.cir. In loss and dip, an additional constant-power bus sink rises from zero to 1.5 W over the same millisecond as the loads. The electronic fuse model has no latch timer or thermal model. The upper case does not simulate a short.

## Overload model

[Trip study](trip.cir) uses a separate ideal 5 V bias and common reference, 100 V/V nominal gain, zero offset, a single 30 kHz pole and 50 mΩ shunts. The selected channel ramps from 80% to 130% of its label over 40 to 90 µs. The remaining nine demand 5 mA each when enabled. Gear integration uses 27 °C, explicit initial conditions, no DC solution and a 20 ns maximum step for 440 µs. Four selector values and ten channel indices produce 40 cases.

Read the first rising 2.5 V TRIP crossing. Check lamp currents and inhibit from 150 to 170 µs, reset hold from 220 to 260 µs, recovery from 325 to 335 µs and retrip from 425 to 435 µs. The model compresses reset timing. All 40 cases select the intended fault lamp and show inhibition, hold, recovery and retrip. The threshold in volts minus the nominal reference, divided by 5 V/A, predicts the static crossing. A rising ramp crosses later because of monitor lag.

[Ten simultaneous loads](ten.cir) and [adverse bias](tenbias.cir) use the same integration settings, nominal 500 mA tap and ten current ramps from zero at 40 µs to 500 mA each at 140 µs. A common logic reference replaces the physical return paths in this separate study. There is no reset command. The [monitor table](monitor-checks.csv) gives the minimum effective comparator margin and normalized enable from 40 to 440 µs, mean forward currents from 300 to 440 µs and TRIP peak over the run. The initial sample at zero time precedes the energized state.

The adverse study uses 4.85 V AUX5, gain 100.5 V/V, 60 µV positive input offset, 50.5 mΩ shunts and a 5 mV reduction in comparator threshold. R230 through R233, R235 and R252 are 1% low. R234 and R253 are 1% high. These sensitivities do not bound every source of error. See the [TPS7B69-Q1](https://www.ti.com/lit/ds/symlink/tps7b69-q1.pdf), [INA214C](https://www.ti.com/lit/ds/symlink/ina210.pdf) and [TLV1704](https://www.ti.com/lit/ds/symlink/tlv1704.pdf) data sheets for individual test conditions.

No study models the complete supply with active fault logic. The calculations omit actual switching ripple, high-frequency loop behavior, reverse fault energy, distribution of component tolerances and airflow beneath the board. The [thermal study](../thermal/README.md) maps the plugtyp and loss cases to both PCB surfaces using assumed cooling rates. No run qualifies a load rating.
