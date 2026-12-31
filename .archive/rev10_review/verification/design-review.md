# Rev 10 design review

Rev 10 is over-engineered. The fault logic takes 132 of the 413 fitted parts, and it does not deliver what its 25 mA label promises. Hold the order until you have decided how many rails you use and what the overload protection must do.

The project's files are consistent. I reran the ERC, DRC, exports, simulations and thermal model, and the saved results reproduce. The problems lie in what the design asks for and in what the models leave out.

No Rev 10 board exists. Everything below is a drawing check, a calculation or a simulation.

## Findings in order of importance

| # | Finding | Evidence | Suggested action |
|---|---|---|---|
| 1 | A 10 µF capacitor on +12 V can trip the 25 mA range at turn-on and shut down all ten rails | Simulation, TI soft-start time | Delay the trip at startup or remove the fault logic |
| 2 | The 25 mA trip does not limit the energy of a short circuit | Simulation | Stop describing the ranges as protection for student parts |
| 3 | A second supply on an output could pump the 19 V bus above the 36 V converter limit | Netlist and TI data sheet, not simulated | Clamp the bus or use converters that do not sink current |
| 4 | Losses in U4 and U6 are understated, so the hottest spot is in the wrong place | TI efficiency curves, thermal model | Correct the loss model and connect BIAS to GND |
| 5 | About 163 parts duplicate other protection or support the selectable trip | Netlist, BOM | Delete them |
| 6 | Ten 500 mA rails have no stated purpose | Project documents | Write down the real loads first |
| 7 | Six layers cool the board only about 2 K better than four | Thermal model | Return to four layers |
| 8 | Five designs in three days have produced no measurement | Git history | Build one small board and measure it |

## What I reran

| Check | Tool | Result |
|---|---|---|
| ERC | KiCad 10.0.9 | Zero errors and warnings |
| DRC with zone refill and schematic parity | KiCad 10.0.9 | Zero violations, unconnected items and parity errors |
| Copper, mask, paste and outline Gerbers | Fresh KiCad export | All ten files match the release, ignoring header comments |
| Fabrication ZIP and checksums | Byte comparison, SHA-256 | All 15 Gerber and drill files and all 29 checksums match |
| 15 supply decks, 14 asymmetric-load decks and 5 thermal-loss decks | ngspice 42 | Jack power agrees with the saved LTspice values to within 0.01 mW wherever a saved value exists |
| 40 overload cases and two monitor decks | ngspice 42 | All 40 trip, hold, reset and retrip. Trip currents agree within 0.01 mA |
| Inductor current table | Hand equations in Python | Agrees within 1.3 mA |
| Full-load, sensitivity and light-load thermal cases | Project solver | Same temperatures as the saved tables. I did not redraw the maps |

Five limits apply to this list:

- LTspice was not available. I translated the decks to ngspice, which makes this a check by a second solver.
- The two solvers differ by up to 12 mA in the plug-in current during the first millisecond. I compared total jack power for the thermal-loss decks and did not compare each part's loss.
- The silkscreen export differed from the release. Text rendering depends on installed fonts, and I did not trace the difference further. I also did not reconcile a fresh IPC-D-356 netlist with the saved one, or compare the drill files with a fresh export.
- ERC says little here. Of 1,191 pins, 1,180 are typed as passive, so ERC cannot catch most wiring mistakes.
- The decks are byte-for-byte copies of the Rev 8 decks. Rev 10 has no electrical simulation of its own layout.

## 1. Ordinary capacitors can trip the supply at turn-on

Each converter ramps its output in about 4 ms. A capacitor on the breadboard draws current during that ramp equal to its capacitance times the ramp rate. For +12 V the rate is 12 V / 4 ms = 3 V/ms, so 10 µF draws 30 mA. The 25 mA range trips at 27.1 mA.

I added one capacitor with 50 mΩ of series resistance to every output of [idle.cir](../../../rev10/simulation/ltspice/idle.cir) and recorded the largest shunt current during startup. No other load was connected.

| Capacitor on each rail | +15 V | +12 V | +9 V | +5 V | +3.3 V | Largest negative rail |
|---|---:|---:|---:|---:|---:|---:|
| 4.7 µF | 5 mA | 15 mA | 11 mA | 2 mA | 4 mA | 38 mA |
| 10 µF | 10 mA | 30 mA | 23 mA | 4 mA | 8 mA | 77 mA |
| 22 µF | 22 mA | 66 mA | 50 mA | 9 mA | 19 mA | 157 mA |
| 47 µF | 48 mA | 141 mA | 106 mA | 20 mA | 40 mA | 291 mA |
| 100 µF | 102 mA | 300 mA | 225 mA | 43 mA | 85 mA | 484 mA |

A 100 µF capacitor is common on a breadboard. On +12 V it exceeds the 25, 50 and 100 mA ranges before the circuit draws any operating current.

The positive values follow from the soft-start time. The negative values are less certain. In the model, the rising bus first pushes each negative output slightly positive, and the converter then pulls it back quickly. Measure this on hardware.

Nothing in the netlist blocks the comparators during startup. Each one drives the preset pin of its memory directly, and the memories are active before the converters start. The project already lists startup with a connected load as an open question. This calculation suggests the answer is a nuisance trip.

## 2. The trip does not protect small parts from a short

The trip senses current, waits for the monitor and comparator, then turns the converters off. The output capacitors sit before the shunt and discharge into the fault anyway. The SW2 setting changes none of that stored charge.

I placed a 0.1 Ω short on one output at a time in the idle deck.

| Shorted output | Peak current | Energy in the fault after 50 µs | After 1 ms |
|---|---:|---:|---:|
| +15 V | 86 A | 1.5 mJ | 1.6 mJ |
| -15 V | 86 A | 5.8 mJ | 6.9 mJ |
| +5 V | 28 A | 0.2 mJ | 0.4 mJ |

The model omits wiring inductance and capacitor bias loss, so real peaks will be lower. The deck also omits the trip, so the 1 ms column includes some converter current that the shutdown might prevent. Most of the energy arrives in the first 50 µs in the ±15 V cases.

The threshold is also loose. With the project's own adverse assumptions, including 4.85 V bias, 60 µV of offset and a 5 mV comparator shift, the 25 mA range can trip at 23.5 mA. A load at the label value could fail.

A shutdown on overload still has some value for a sustained fault. The converters, the 1 A fuses and U12 already cover sustained faults at higher currents.

## 3. A second supply on an output could overvoltage the bus

The eight LMR51420XFDDCR converters are the forced-PWM version. [TI's data sheet](https://www.ti.com/lit/ds/symlink/lmr51420.pdf) says inductor current can go negative in this version, with a limit of about -1 A. If someone connects a higher voltage to +12 V, U5 will pull current in from the output and return it to the bus as a boost converter.

Three details make this worse:

- The netlist shows only capacitors, resistors, L5 and converters on +19V_BUS. No part clamps the bus.
- U12 blocks reverse current, so the adapter cannot absorb the energy. Its overvoltage input watches the adapter side.
- The current monitors trip only on forward current, and a 1 A fuse may not open below 1 A.

The LMR51420 is limited to 36 V, and C1 and C64 are rated at 35 V. As an estimate, 6 W returned to about 325 µF would raise the bus from 18.7 V to 36 V in about 25 ms. U11 blocks this path on +5 V. I could not retrieve the data sheet for U8 on +15 V.

The guide tells students not to connect a second supply. Connecting a USB board or a bench supply is still one of the likeliest classroom mistakes. I have not simulated this case, and the averaged decks cannot show it because they do not let the positive converters sink current. Check it before anyone uses the board.

## 4. The hottest spot is probably U4 or U6

The loss model gives every converter 97.5 mW of fixed loss. For the eight LMR51420 parts, that agrees well with TI's curves. At 24 V in and 3.3 V out, TI shows about 90% efficiency at 500 mA and the model assumes 90.5%.

It does not hold for the two LM76003 parts. Each works across the bus plus its own output, about 34 V at U4 and 31 V at U6. [TI's forced-PWM curve](https://www.ti.com/lit/ds/symlink/lm76003.pdf) for 12 V out at 500 mA reads about 94% at 24 V in and 88% at 48 V in, or roughly 0.38 W and 0.82 W. The model assigns U4 and U6 about 0.2 W each.

The BIAS connection adds more. Pin 9 of both parts ties to the local negative ground, so the internal regulator draws its current from the full input span. TI lists 7 mA at 500 kHz. At U4 that is 7 mA × 34 V = 0.24 W.

I reran the project's thermal model with losses read from those curves. The coefficients and copper are unchanged.

| Loss assumption at ten 500 mA loads | Board heat | Hottest spot | Peak at 25 °C, open air | Peak at 25 °C, reduced airflow |
|---|---:|---|---:|---:|
| Saved model | 3.74 W | U5 | 46.2 °C | 51.7 °C |
| TI curves | 4.57 W | U6 | 52.0 °C | 58.6 °C |
| TI curves plus BIAS at local ground | 4.84 W | U4 | 56.3 °C | 63.0 °C |

These are estimates. I read the curves by eye, interpolated between 24 V and 48 V, and assumed TI measured with BIAS tied to the output. TI's figures also include some inductor loss. The direction is clear, and the case for running without heatsinks rests on the lower numbers.

The four 60 °C switches would not catch this. In the worst row at 25 °C, the warmest switch pad reaches about 51 °C while the board at U6 reaches 63 °C.

**Suggestion.** Connect BIAS to board GND at U4 and U6. From the chip's side, GND is its positive output, and TI recommends that connection for outputs from 3.3 V to 24 V. Check the absolute limits during startup first, because the rising bus can push the negative output slightly positive. TI suggests 1 to 10 Ω in series with BIAS when the output has spikes.

U6 may not need an LM76003 at all. At the highest plug voltage it sees 19.76 + 12.07 = 31.8 V, which is inside the 36 V limit of the LMR51420. Switching overshoot must fit in the remaining 4 V. The change would save about $2 per board.

## 5. Which parts to delete

I grouped all 413 parts by function from the netlist. Costs use the small-lot prices in [two-board-cost.csv](../../../rev10/verification/two-board-cost.csv), without assembly losses.

| Function | Parts | Cost per board | Keep? |
|---|---:|---:|---|
| Ten converters | 168 | $22.68 | Only the rails you use |
| Selectable trip and latch | 132 | $19.98 | Delete |
| Input protection and filter | 26 | $15.26 | Simplify |
| Green lights | 20 | $0.17 | Keep |
| Extra electronic fuses on +15 V and +5 V (U8, U11) | 18 | $3.52 | Delete, but see below |
| Board temperature switches | 13 | $0.50 | Delete or keep one |
| Output clamp diodes | 12 | $0.44 | Keep |
| Output beads | 10 | $0.35 | Review |
| 1 A fuses | 8 | $1.74 | Replace with resettable parts |
| Connectors | 6 | $0.78 | Keep |

Deleting the trip logic, U8, U11 and the temperature switches removes 163 parts, or 39%. It also removes 19 or more of the 72 part numbers.

**Overlapping protection.** A short on +5 V meets the converter current limit, U11, the shunt trip, U12, F1 and the adapter limit. Only two of the ten rails have the extra electronic fuse, and I found no reason for the difference. U11 does block reverse current, so keep that function if +5 V may meet USB power.

**Ten optocouplers.** They turn off the converters after a trip, but the same signal already turns off U12. With U12 off, I estimate that the bus falls below 11 V in about 0.8 ms at full load and 4 ms at 10 W. The optocouplers save a few milliseconds.

**The choke L5.** L5 splits the ground into GND_IN and GND, and all the logic then sits on the opposite side from the outputs. I found no emissions requirement that calls for it. L6 and L7 already filter the input.

**Voltage lost to protection.** The fuse, bead, shunt and wiring put about 0.25 Ω after the feedback point. At 500 mA that costs 124 mV and causes most of the 2.9% error on -5 V. Fewer series parts would improve the regulation.

**The -3.3 V preload.** R122 and R123 burn 52 mW to stop a 56 mV shift during an input dip. The shift appears only when the model forbids reverse current. The project's [own comparison](../../../rev10/simulation/ltspice/asymmetry/comparison.csv) shows 0.32 mV with the original resistors once a small reverse current is allowed, and U13 is a part that allows it. The precision resistors correct a limit of the model. Return to ordinary feedback values unless a measurement shows a need.

## 6. Ten rails at 500 mA each

All ten rails at full load deliver 44 W. I found no document that says which experiment needs that. The project's own classroom case uses four outputs at 50 mA, which is 1.8 W, and the saved model spends 1.3 W of heat to deliver it.

Full load sets the adapter, the input current limit, the copper and the layer count. A smaller target would relax all four.

The rails also overlap. A circuit that runs on ±9 V will usually run on ±12 V. Few student circuits need -3.3 V or -5 V. The -15 V rail is the only one that needs a 60 V converter.

Output noise gets less attention than protection. Ten converters run near 500 kHz with no common clock, so their differences can produce tones in the audio range. No saved study predicts ripple, because the averaged models have no switching. As a first estimate, -15 V has about 4 mV of ripple at the reservoir with full capacitance and 16 mV if DC bias leaves a quarter of it. For analog experiments, a linear regulator after a ±12 V rail may help students more than a trip selector.

## 7. The board stack

I reran the thermal model on its 1 mm grid with the two central copper layers removed. This compares cooling only.

| Stack | Peak rise at the saved losses | Peak rise with converter loss doubled |
|---|---:|---:|
| Six layers, 2 oz outer | 22.4 K | 35.2 K |
| Four layers, 2 oz outer | 24.2 K | 36.9 K |
| Four layers, 1 oz outer | 25.7 K | 39.8 K |

The two central layers repeat the ground zones of layer 2 and buy about 2 K. Four layers are enough for this circuit. A smaller load could also avoid the filled and capped vias.

One layout item deserves a fix in any version. At the eight LMR51420 sites the 220 nF input capacitor sits about 8 mm from the IC pins, behind the 10 µF part at 2.2 mm. The small capacitor handles the fastest current and belongs closest. U4 and U6 already have it at about 1.6 mm.

## 8. Cost and process

The planning figure is $685 for two boards, about $343 each, and it is a carried-over Rev 9 estimate. Parts account for about $65 per board. Five bare boards cost $167, and shipping with duties costs $227. Deleting 163 parts saves about $24 per board in components, so the larger gains are a simpler PCB, easier testing and fewer ways to fail.

Git shows Rev 6 through Rev 10 between December 28 and December 30. Rev 8, 9 and 10 were committed within about six hours. I found no bench measurement from any revision in the repository. The Rev 10 test guide has 25 pages, and most of the open questions in it need hardware to answer.

## Recommended direction

Which option fits depends on the rails you use.

| Option | Outputs | Approximate parts | What changes |
|---|---|---:|---|
| A. Trim Rev 10 | All ten | 250 | Remove the trip logic, U8, U11 and temperature switches. Use four layers |
| B. Six rails | ±15, ±12, +5, +3.3 V | 160 | Option A without ±9, -5 and -3.3 V |
| C. Four rails | ±12, +5, +3.3 V | 120 | Option B without ±15 V. One converter type if U6 changes to an LMR51420 |

I recommend option C at 250 mA per rail, with an optional linear stage on ±12 V. The part counts are estimates from the current design. No option has been drawn or simulated.

If you keep Rev 10 as it is, make these changes before ordering:

1. Ignore overload signals until the outputs have settled at startup, and simulate that change with 100 µF on each rail.
2. Add a clamp to +19V_BUS, or qualify the diode-emulation LMR51420 for the positive rails. That version uses less power at light load but its frequency varies.
3. Connect BIAS to GND at U4 and U6, then correct the LM76003 losses in the thermal model.
4. Move the 220 nF input capacitors next to the converter pins.
5. Give the IC symbols real pin types so ERC can find errors.
6. Order one converter pair, such as U5 and U6, as a small test board. Measure ripple, startup into capacitance, temperature and reverse feed.

## Questions for you

1. Which rails have your experiments used, and at what current?
2. Must the supply protect a student's chip, or only itself? A trip cannot do the first job with this much output capacitance.
3. Will students connect USB-powered boards to the same breadboard?
4. Does anything require all ten rails at the same time?
