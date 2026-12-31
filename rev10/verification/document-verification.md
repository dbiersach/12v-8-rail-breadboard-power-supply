# Rev 10 document verification and proposed updates

I checked the [theory guide](../manual/Theory-of-Operation.pdf), the [bench test guide](../output/pdf/Rev10-Bench-Test-Guide.pdf), the [simulations](../simulation/ltspice/README.md) and the [thermal maps](thermal) against the netlist, the PCB file and the manufacturers' data sheets. The circuit stays as designed.

**I found no wiring errors. The documents do have one major problem: they probably understate the temperature at U4 and U6, even at light load.** The documents also leave out three conditions a classroom is likely to meet: capacitors on the outputs, a second supply on an output and startup into a heavy load.

Everything here is calculation or simulation. No Rev 10 board has been built or measured. This file proposes changes to the two guides. The guides themselves are unedited.

## Findings in order of importance

| # | Finding | What to do |
|---|---|---|
| 1 | U4 (-15 V) and U6 (-12 V) probably run hotter than the maps show | Correct the loss model, redraw the maps and measure both parts first |
| 2 | Capacitors on the outputs can trip the supply at turn-on | Explain the limit and add a test |
| 3 | A second supply on an output could overvoltage the 19 V bus | Strengthen the warning and simulate the case |
| 4 | The board may stall if it starts with all ten rails at full load | Add a test and limit the load at startup |
| 5 | Three small errors in the documents | Correct the text |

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
- The page 11 temperatures match [surface-temperatures.csv](thermal/surface-temperatures.csv) and [surface-50mA.csv](thermal/surface-50mA.csv).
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

I reran the project's thermal model on its 0.5 mm grid with those losses and left its cooling assumptions unchanged. The first row of each group reproduces the saved result.

| Case at 25 °C, open air | Board heat | Peak | Hottest part |
|---|---:|---:|---|
| **50 mA on ±15 V and ±3.3 V** | | | |
| Saved model | 1.33 W | 36.3 °C | R123 |
| TI curve | 2.19 W | 45.0 °C | U4 |
| TI curve plus BIAS | 2.46 W | 49.5 °C | U4 |
| **All ten rails at 500 mA** | | | |
| Saved model | 3.74 W | 46.2 °C | U5 |
| TI curve | 4.57 W | 52.0 °C | U6 |
| TI curve plus BIAS | 4.84 W | 56.3 °C | U4 |

With no external load, the TI curve gives 44.9 °C at U4. The board could be too warm to hold when it is only switched on.

**Effect on the test limits**

- Page 24 stops at 43 °C for surfaces a student can hold. The TI curve exceeds that at 25 °C with no load.
- Page 21 tests at 30 °C and stops at 60 °C. The full-load estimates become 57.0 and 61.3 °C, so the board may fail its own test.
- The 60 °C switches would not catch this. With the TI curve plus BIAS at full load and 30 °C, the warmest switch pad reaches about 49 °C while U4 reaches 61.3 °C.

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

Neither guide mentions this. Every load test starts unloaded.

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

Constant-current behavior is typical of an electronic load and of circuits with their own regulators. The margin is thin even at the nominal limit, and the extra heat in finding 1 adds about 65 mA of demand that these runs leave out. The existing stress case misses this because its loads arrive after the bus is already up.

These runs use an averaged model and typical enable thresholds. They show a risk to test, not a measured failure.

# Proposed changes to the theory guide

Page numbers refer to the current PDF. Temperatures below use the estimates in finding 1. Replace them with measurements when a board exists.

### Page 1. Orientation

- Add to the burn warning: "U4 and U6 may be too warm to hold even with nothing connected to the sockets."

### Page 4. Input

- After "U12 can latch off," explain how to recover: "Turn SW1 off, remove the cause, then turn SW1 on. Cycling the shutdown pin clears the latch."
- Raise the full-load input current from 2.51 A to about 2.55 A once the loss model is corrected.
- Add a short section, "Starting with loads connected," with the results of finding 4. Tell the reader to keep each rail at or below 400 mA when all ten start together, until a bench test supports more.
- Explain that a stalled start or an automatic thermal restart under heavy load can end with U12 latched off.
- Add that nothing clamps the 19 V bus against energy pushed back from an output, and point to page 7.

### Page 5. Power paths

- Add a sentence under the converter table: "U4 and U6 switch at 500 kHz at every load, so they stay warm at idle."

### Page 6. Inverting stages

- Explain why U4 and U6 lose more power than the other converters: each works across the bus plus its own output.
- State the BIAS connection and its estimated cost, about 0.15 W at U4 and 0.13 W at U6.

### Page 7. Current sensing

- Add a section, "Why a capacitor can trip the supply at turn-on," with the table and per-range limits from finding 2. Tell the reader to use a higher range or less capacitance.
- State that all ten rails shut down together when this happens.
- Expand "Do not connect a second supply to a rail" into a warning box. Name the common sources: a bench supply, a battery, a USB cable or a powered microcontroller board. Give the reason, that U5 and similar converters can pump the bus past 36 V.
- Say that only +5 V has reverse blocking.

### Page 8. Faults

- Change "Check the U17 and U18 areas as well as the input and U5" to "Check U4 and U6 first, then U5, U12, U17 and U18."
- Update the board loss from about 3.74 W to the corrected value, estimated at 4.6 to 4.8 W.
- Add that the switches sit about 10 mm from U4 and U6 and are estimated to read 9 to 14 °C below them at full load.

### Page 9. Model limits

- Update the input current, input power and minimum bus columns after rerunning the decks with the corrected losses. The socket voltages should barely change.
- Update the U12 margins. An extra 1.1 W at about 17 V takes roughly 65 mA, which would lower the 222 mA stress margin to about 157 mA.
- Add the startup cases from finding 4, including the two that stall.
- State plainly that the averaged models cannot show back-feeding, switching ripple or trip behavior during startup.

### Page 11. Thermal model

- Redraw the 25 °C map with the corrected losses and mark U4 and U6.
- Replace the temperature table. These are the estimated front peaks at full load:

| Air | Now | TI curve | TI curve plus BIAS |
|---:|---:|---:|---:|
| 20 °C | 41.2 °C | 47.0 °C | 51.3 °C |
| 25 °C | 46.2 °C | 52.0 °C | 56.3 °C |
| 30 °C | 51.2 °C | 57.0 °C | 61.3 °C |

- Change the column title "Front peak near U5" to "Front peak near U4 or U6."
- Change the reduced-cooling peak at 25 °C from 51.7 °C to 58.6 °C, or 63.0 °C with BIAS.
- Change the 50 mA result from 36.3 °C near R123 to about 45 to 50 °C near U4.
- Rerun the extra-loss case of 65.2 °C, which rests on the same loss model.
- Use one contact target. This page says 45 °C and page 24 of the test guide says 43 °C. I suggest 43 °C, the stricter of the two.

### Page 12. Open board

- Add that U4 and U6 need the same clear air above and below as the input area.

# Proposed changes to the bench test guide

Add the new tests as pages 26 and 27. The existing page references then stay correct.

### Page 1. Stop conditions

- Add: "Never connect a second powered device to an output. It can overvoltage the 19 V bus and damage every converter."

### Page 3. Power-up

- Add temperature readings at U4 and U6 after 15 minutes at idle. Move this check ahead of all load tests, because it costs little and tests the largest doubt in the design.
- Tell the supplier to stop at 60 °C and report any reading above 43 °C.

### Page 4. Equipment

- Require loads that cannot source current into an output. Some electronic loads and instruments can.

### Page 6. Bias and startup

- Point to page 27 for startup with loads connected.

### Pages 15 to 18. Trip ranges

- Record the capacitance of the fixture and leads. It counts toward the turn-on limit.
- Point to page 26 for the capacitor test on the same range.

### Page 20. Temperature switches

- Name a place to measure THERM_BIAS, which has no test pad. C90 pad 1 is on that net, with TP2 as the reference. Fit the probe with power removed.
- Record U4 and U6 temperatures beside the readings for U15 and U16, the nearest switches.

### Page 21. Thermal soak

- Add separate rows for U4 and U6 above "U5, U3, U7."
- Change "Check U5, U12, U17, U18" to "Check U4, U6, U5, U12, U17, U18."
- Add an idle run and a run with 50 mA on ±15 V and ±3.3 V before the full-load run.
- Warn that full load at 30 °C is estimated at 57 to 61 °C, close to the 60 °C stop. Start at 25 °C and raise the room temperature only if the margin allows.

### Page 23. Disposition

- Add evidence rows for page 26, page 27 and the idle temperatures at U4 and U6.
- Add lines for the largest approved capacitance on each range and the largest load approved at startup.

### Page 24. Contact temperatures

- Add separate rows for U4 and U6.
- State that the 43 °C stop may be exceeded at idle. If the measurement confirms that, the board needs a guard, a change to U4 and U6 or restricted access before students use it.

### New page 26. Starting with capacitors on the outputs

**Purpose.** Find how much capacitance each range accepts at turn-on.

1. With power removed and discharge verified, select 25 mA and leave all outputs unloaded.
2. Fit one capacitor rated for at least twice the rail voltage at the socket. Check its polarity. On a negative rail, the positive lead goes to pin 2.
3. Turn on SW1 and record whether a red light latches. Capture the peak shunt current and the rail's rise time.
4. Turn off, disconnect every source and verify discharge, including the added capacitor.
5. Repeat for each value, rail and range below.

| Range | Values to test | Estimated limit on +12 V |
|---|---|---:|
| 25 mA | 1, 4.7 and 10 µF | 9 µF |
| 50 mA | 4.7, 10 and 22 µF | 18 µF |
| 100 mA | 10, 22 and 47 µF | 36 µF |
| 500 mA | 47, 100 and 220 µF | 180 µF |

These limits assume no other load.

| Rail | Range | Capacitor µF | Peak mA | Rise ms | Red light | Result |
|---|---|---:|---:|---:|---|---|
| | | | | | | |

A trip in this test is a result to record. It is not a failed board. Publish the largest value that never tripped as the student limit.

### New page 27. Starting with loads connected

**Purpose.** Find the largest load into which the board starts and restarts reliably. The model predicts trouble with ten constant 500 mA loads if U12's limit is at the low end.

1. Complete pages 9 to 13 first. Use only loads that passed there.
2. With power removed and discharge verified, connect resistive loads at 25% of the approved current on all ten rails and select 500 mA.
3. Turn on SW1. Record the J1 current, TP3, the ten rails and any red light. Repeat at 50%, 75% and 100%.
4. Repeat at 18.24 V with the bench source.
5. Repeat with constant-current loads, which draw full current as soon as each rail rises. Use 60%, 80%, 90% and 100%.
6. Use the isolated sink from page 20 to pull ENABLE low, then release it. This imitates an automatic thermal restart under load.

| Load % | Type | J1 V | Peak J1 A | Time near limit ms | Min TP3 V | All rails up? |
|---:|---|---:|---:|---:|---:|---|
| | | | | | | |

Stop if the current stays near the U12 limit for more than 50 ms, a rail stalls or the board cycles. Publish the largest load that starts every time as the startup limit.

# Proposed changes to other files

| File | Change |
|---|---|
| [input-margin.md](input-margin.md) | It gives 77.6 °C for the extra-loss case. The current open-board result is 65.2 °C |
| [supply.inc](../simulation/ltspice/supply.inc) | Give U4 and U6 their own fixed loss in place of the shared 97.5 mW, then rerun every deck |
| [Thermal model](../simulation/thermal/README.md) and [50 mA study](../simulation/thermal/light_load/README.md) | Rerun with the new losses and update the tables and text |
| [Temperature maps](thermal/REV10-temperature-maps.pdf) and [50 mA maps](thermal/REV10-50mA-maps.pdf) | Redraw. The note under each full-load map should name U4 and U6 |
| [README](../README.md) | Replace the 46.2 °C and 51.7 °C figures |
| [design-review.md](design-review.md) | Section 3 says the U8 data sheet was unavailable. Finding 3 above answers that question |

# Order of work

1. Correct the two guides' text and add pages 26 and 27. This needs no new simulation.
2. Correct the U4 and U6 losses, rerun the decks and redraw the maps.
3. Simulate back-feeding with a model that lets the converters carry reverse current. Repeat the startup cases with the corrected losses.
4. Build one board and measure U4 and U6 at idle and at 50 mA before anything else.
5. If they run hot, consider connecting BIAS to GND at both parts. TI recommends supplying BIAS from the output for outputs of 3.3 V to 18 V, and GND is the positive output from the chip's side. Check the BIAS voltage limits during startup first. This changes the PCB.
