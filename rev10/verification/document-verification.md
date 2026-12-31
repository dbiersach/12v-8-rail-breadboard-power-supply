# Rev 10 document verification

I checked the [theory guide](../manual/Theory-of-Operation.pdf), the [bench test guide](../output/pdf/Rev10-Bench-Test-Guide.pdf), the [simulations](../simulation/ltspice/README.md) and the [thermal maps](thermal) against the netlist, the PCB file and the manufacturers' data sheets. The circuit stays as designed.

**I found no wiring errors. The main concern is heat at U4 and U6, even at light load. The saved thermal maps probably understate it.** The guides also needed three conditions a classroom is likely to meet: capacitors on the outputs, a second supply on an output and startup into a heavy load. Both guides include them. A section near the end lists the files that still need work.

Everything here is calculation or simulation. No Rev 10 board has been built or measured.

## Findings in order of importance

| # | Finding | Action |
|---|---|---|
| 1 | U4 (-15 V) and U6 (-12 V) probably run hotter than the maps show | Measure both parts first. Both guides carry the higher estimate |
| 2 | Capacitors on the outputs can trip the supply at turn-on | Theory page 13 explains the limit. Test page 26 measures it |
| 3 | A second supply on an output could overvoltage the 19 V bus | Both guides warn against it. Simulate the case |
| 4 | The board may stall if it starts with all ten rails at full load | Theory page 13 gives a provisional 400 mA limit. Test page 27 measures it |
| 5 | An outdated temperature in the input margin report | Correct the text |

## What checks out

### Wiring

- The socket pins, lights, test pads, fuses, beads, shunts and monitors in both guides match the netlist for all ten rails.
- The trip path matches the text, from the shunt through the monitor, comparator, memory and red light to U12 and the ten converter inhibits.
- The layout statements I checked are correct. They include nine vias under U12 pad 25, 3.3 mm between U19 and U5, the ground split on layers 2 to 4 and the +19 V bus on layer 5.
- The pin numbers of the TI parts match their data sheets. The U11 footprint matches TI's drawing.

These parts needed a closer look because a wrong pin would cause a serious fault:

| Part | Data sheet | Result |
|---|---|---|
| L5 input choke | [TDK ACM7060](https://www.lcsc.com/datasheet/C78246.pdf) | Windings run from pin 1 to 4 and pin 2 to 3, as wired |
| SW1 power switch | [C&K OS series](https://www.lcsc.com/datasheet/C226259.pdf) | ON leaves the control line open and OFF grounds it, matching the board labels |
| SW2 range switch | [HanElectricity SS14D07VG4](https://www.lcsc.com/datasheet/C22435638.pdf) | The positions connect pins 1-3, 2-4, 3-5 and 4-6. With pins 3 and 4 joined, they select 25, 50, 100 and 500 mA in label order |
| Mean Well adapter | [GST90A](https://www.meanwell.com/Upload/PDF/GST90A/GST90A-SPEC.PDF) | The 19 V tolerance is ±4%, and the negative output has no internal bond to earth |

I confirmed only pins 1 and 2 of U34, the MAX811L reset chip. Its data sheet would not download. Confirm pins 3 (manual reset) and 4 (supply) before ordering.

### Results

- The numbers in both guides match the saved simulation tables, including the page 9 table, the trip thresholds and the 40 overload cases.
- The saved maps match [surface-temperatures.csv](thermal/surface-temperatures.csv) and [surface-50mA.csv](thermal/surface-50mA.csv). Theory page 11 uses the [U4 and U6 loss estimate](../simulation/thermal/converter_loss/README.md).
- The numbers in each guide's PDF match its Markdown source.
- The [design review](design-review.md) lists the earlier reruns in ngspice. LTspice was not available.

These matches show that the documents report the model faithfully. They do not show that the model is right.

## Finding 1. Heat at U4 and U6

The loss model gives every converter 97.5 mW of fixed loss. That suits the eight LMR51420 parts at full load. It does not suit the two LM76003 parts, which work across the bus plus their own output, about 34 V at U4 and 31 V at U6. Both are wired to keep switching at 500 kHz at any load.

[TI's forced-PWM curve](https://www.ti.com/lit/ds/symlink/lm76003.pdf) (Figure 32, 12 V output) gives these approximate losses:

| Load | 24 V input | 48 V input |
|---|---:|---:|
| 0.1 A | 0.38 W | 0.80 W |
| 0.5 A | 0.38 W | 0.82 W |

Interpolating between the two inputs gives about 0.56 W at U4 and 0.50 W at U6 with 50 mA loads. The saved model uses about 0.10 W for each.

The BIAS pin may add more. Pin 9 of each part connects to its own negative ground, so the internal 7 mA bias current comes from the full input span. That adds about 0.15 W at U4 and 0.13 W at U6.

I ran the project's thermal model on its 0.5 mm grid with those losses and left every other heat source and cooling assumption unchanged. The [study](../simulation/thermal/converter_loss/README.md) holds the script and results. The first row of each group reproduces the saved result.

| Case at 25 °C, open air | Board heat | Peak | Hottest part |
|---|---:|---:|---|
| **50 mA on ±15 V and ±3.3 V** | | | |
| Saved model | 1.33 W | 36.3 °C | R123 |
| TI curve | 2.19 W | 45.0 °C | U4 |
| TI curve plus BIAS | 2.46 W | 49.5 °C | U4 |
| **All ten rails at 500 mA** | | | |
| Saved model | 3.74 W | 46.2 °C | U5 |
| TI curve | 4.42 W | 51.5 °C | U6 |
| TI curve plus BIAS | 4.69 W | 55.8 °C | U4 |

With no external load, the TI curve gives 44.9 °C at U4. The board could be too warm to hold when it is only switched on.

**Effect on the test limits**

- Page 24 stops at 43 °C for surfaces a student can hold. The TI curve exceeds that at 25 °C with no load.
- Page 21 tests at 30 °C and stops at 60 °C. The full-load estimates become 56.5 and 60.8 °C, so the board may fail its own test.
- The 60 °C switches would not catch this. With the TI curve plus BIAS at full load and 30 °C, the warmest switch pad reaches about 49 °C while U4 reaches 60.8 °C.

**How sure this is.** I read the curves by eye and interpolated between two input voltages. TI's figures include some inductor loss. If the real light-load loss is half my reading, the 50 mA peak is 37.8 °C and the hottest part is R123 again. A measurement at U4 and U6 will settle it.

## Finding 2. Capacitors on the outputs

Breadboards carry decoupling capacitors. A capacitor draws current while its rail rises, and the trip circuit reads that current as load.

| Capacitor on +12 V | Peak current at turn-on (simulated) | Result on the 25 mA range, which trips at 27.1 mA |
|---:|---:|---|
| 4.7 µF | 15 mA | No trip |
| 10 µF | 30 mA | Trips and shuts down all ten rails |
| 100 µF | 300 mA | Trips |

+12 V is the worst positive rail at about 3 mA per microfarad. That puts the turn-on limit near 9 µF on the 25 mA range, 18 µF on 50 mA, 36 µF on 100 mA and 180 µF on 500 mA. Any resistive load lowers those limits. A converter with the fastest rated soft start, 3.2 ms instead of 4.0 ms, would lower them by about 20%.

The negative rails draw more in the model, about 7 to 8 mA per microfarad. That result depends on simplified startup equations, so treat it as a reason to test and not as a limit.

The load tests on pages 9 to 18 start unloaded, so they do not check this.

## Finding 3. A second supply on an output

The eight LMR51420 converters can carry about 1 A backward. If someone connects a higher voltage to +12 V, for example, U5 can pump that energy into the 19 V bus. Three facts make this a risk:

- Nothing clamps the bus. U12 blocks reverse current, so the adapter cannot absorb the energy.
- The converters are rated to 36 V, and C1 and C64 to 35 V.
- The trip circuit responds only to forward current.

U11 blocks reverse current on +5 V. U8 on +15 V does not help, because its [data sheet](https://www.ti.com/lit/ds/symlink/tps25921a.pdf) lists no reverse blocking. This answers the U8 question left open in section 3 of the design review.

I reasoned this from the netlist and data sheets. I have not simulated it, and the saved decks cannot show it.

## Finding 4. Starting with loads connected

Every saved deck adds the loads at 251 ms, after startup has finished. A real board will often start with its loads connected. It also restarts by itself after a thermal shutdown.

I ran the missing case with loads on all ten rails. The weak limit of 2.96 A is the project's own assumption of a U12 that reads 10% low and an R55 that is 2% high. The low-line runs also use half the ceramic capacitance, so there is less to charge.

| Load on each rail | Source | U12 limit | Time at the limit | Result |
|---|---|---:|---:|---|
| Resistor drawing 500 mA | 19 V at J1 | 3.36 A | None | Starts |
| Resistor drawing 500 mA | Low line | 2.96 A | None | Starts |
| Constant 500 mA | 19 V at J1 | 3.36 A | 5 ms | Starts |
| Constant 500 mA | Low line | 3.36 A | None | Starts |
| Constant 450 mA | Low line | 2.96 A | 0.5 ms | Starts |
| Constant 400 mA | Low line | 2.96 A | None | Starts |
| **Constant 500 mA** | **19 V at J1** | **2.96 A** | **17 ms and continuing** | **Stalls** |
| **Constant 500 mA** | **Low line** | **2.96 A** | **11 ms and continuing** | **Stalls** |

In the two stalled runs the bus hovered between about 13 and 15.5 V and did not recover. The solver stopped with a time step error 238 to 240 ms into the run, about 12 ms after the bus first reached 15 V, so I did not see the final state. If the stall lasts, U12 latches off after 129 ms or more.

The cause is that the converters draw constant power. At 17 V the full load needs about 2.7 A. At 13.6 V it needs about 3.4 A, which is more than the weak limit, so the bus cannot climb. Resistive loads start easily because they draw less while each rail is rising.

Constant-current behavior is typical of an electronic load and of circuits with their own regulators. The margin is thin even at the nominal limit, and the extra heat in finding 1 adds up to 56 mA of demand that these runs leave out. The existing stress case misses this because its loads arrive after the bus is already up.

To repeat a constant-current run, copy plugtyp.cir or stress.cir, replace each load step with a behavioral source of 0.5 × tanh(V / 0.5 V) amperes and extend the run to 300 ms. I used ngspice.

These runs use an averaged model and typical enable thresholds. They show a risk to test, not a measured failure.

## What each guide covers

| Topic | Theory guide | Test guide |
|---|---|---|
| Heat at U4 and U6 | Pages 1, 5, 6, 8, 11 and 12 | Pages 3, 20, 21 and 24 |
| Input current and margin with those losses | Pages 4 and 9 | Page 22 |
| Capacitors at turn-on | Pages 7 and 13 | Pages 15 to 18 and 26 |
| Starting with loads connected | Pages 4 and 13 | Pages 6, 23 and 27 |
| Second supply on an output | Pages 4 and 7 | Pages 1 and 4 |
| Where to measure THERM_BIAS | | Page 20 |

Page 24 of the test guide sets a 43 °C contact stop, and page 21 applies it to the soak test. The estimate puts U4 above 43 °C with no load. If a measurement confirms that, the responsible engineer must decide whether to guard the area, change U4 and U6 or restrict access before the soak can finish.

## Files that still need work

| File | Change |
|---|---|
| [README](../README.md) | It gives 46.2 °C and 51.7 °C at full load. The higher estimates are 55.8 °C and 62.3 °C |
| [input-margin.md](input-margin.md) | It gives 77.6 °C for the extra-loss case. The saved open-board map shows 65.2 °C, and the U4 and U6 estimate gives 68.7 °C |
| [supply.inc](../simulation/ltspice/supply.inc) | Give U4 and U6 their own fixed loss in place of the shared 97.5 mW, then rerun every deck |
| [Temperature maps](thermal/REV10-temperature-maps.pdf) and [50 mA maps](thermal/REV10-50mA-maps.pdf) | Redraw after the decks run |
| [Turnkey RFQ package](../quotation/Rev10-turnkey-RFQ.zip) | It holds a 25-page test guide without the idle temperature check on page 3. Rebuild it before sending |
| [design-review.md](design-review.md) | Section 3 says the U8 data sheet was unavailable. Finding 3 above answers that question |

## Order of work

1. Build one board and measure U4 and U6 at idle and at 50 mA before anything else.
2. If they run hot, consider connecting BIAS to GND at both parts. TI recommends supplying BIAS from the output for outputs of 3.3 V to 18 V, and GND is the positive output from the chip's side. Check the BIAS voltage limits during startup first. This changes the PCB.
3. Update the loss model from those measurements, rerun the decks and redraw the maps.
4. Simulate back-feeding with a model that lets the converters carry reverse current. Repeat the startup cases with the corrected losses.
