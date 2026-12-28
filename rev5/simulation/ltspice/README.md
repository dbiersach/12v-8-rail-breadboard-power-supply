# Rev 5 supply with the Rev B load tester in LTspice

These text decks simulate the active pair together. They use a switched behavioral model built from the board netlists, the fitted values and the project's control estimates. They require LTspice only. No third-party encrypted models, absolute library paths or custom symbols are required.

[Appendix C of the theory guide](../../../output/pdf/Theory-of-Operation.md#p65) compares the TI and simplified models under identical switch commands. Use the [TI study directory](manufacturer/) for the precharged decks, model preparation instructions and measurement windows.

## Run a case

Open [base.cir](base.cir), [analog.cir](analog.cir) or [digital.cir](digital.cir) in LTspice with both include files beside it. Run the transient analysis and open the SPICE error log for the .meas results. The command-line equivalent from this directory is `LTspice.exe -b base.cir` with the installed executable on the path. The project uses LTspice 26.2.1 for Windows. Allow several minutes per case and space for large uncompressed raw files. The scripts in the parent directory are separate studies.

| Case | Switches in order | First to last command | Ideal resistor power |
|---|---|---|---|
| Base | S6, S4, S7, S3, S9, S1, S10 | 35 to 41 ms | 13.688 W |
| Analog | S3, S9, S1, S10, S2, S11 | 35 to 40 ms | 15.011 W |
| Digital | S6, S4, S7, S3, S9, S1, S10, S5, S8 | 35 to 43 ms | 15.629 W |

The 1 ms spacing compresses the order of operations into a useful simulation window. All loads start open. Each PWL control goes from 0 to 1 V in 2 µs. The ideal switch closes at about 1.02 µs after its command and stays closed. Unselected contacts remain open. A simulation time is not a recommended bench dwell. Use the [bench procedure](../../../output/pdf/Theory-of-Operation.md#p45) for physical equipment.

## Predicted operation

The [illustrated study](../../../output/pdf/Theory-of-Operation.md#p30) covers startup, loading, step response, switching and sensitivity. All seven posts stay inside ±5% of label during the 34.5–49 ms loading interval and the final millisecond in the three standard cases. The worst loading deviation is about 1.97% at TST7. The runs report 5,505, 4,885 and 5,419 tolerance relaxations respectively. The loaded means are more credible than individual switching peaks.

## Signal guide

The schematic source files are [Rev 5 netlist](../../12v-3a-to-8rail-rev5-kicad-netlist.net) and [Rev B XML](../../../rev5_tester_revB/verification/netlist.xml). [supply.inc](supply.inc) contains the input, four actual switching power paths, three pass stages and two eFuse models. [tester.inc](tester.inc) contains all 19 loads, 11 switches, 21 test points and 13 plug contacts. RT1 through RT19 are tester resistors. Supply R numbers retain their original names.

| Trace | Meaning |
|---|---|
| V(jack,gin), I(Lcable) | Plug voltage and current into J1. Average their instantaneous product for input watts. |
| V(tp1,gin), V(bus) | After D1 and after the input filter. TP2 is gin. TP3 is bus. TP4 is node 0. |
| V(p5), V(tp5), V(n15), V(n5) | Four internal switching-stage outputs, before the socket networks. |
| V(tp6), V(n15) | Input to U5 and U6. Inspect the minimum positive and maximum negative voltage. |
| V(tst1,tst3), V(tst2,tst3), V(tst4,tst3), V(tst5,tst3) | +15, +12, +5 and +3.3 V on the fixture. |
| V(tst7,tst3), V(tst8,tst3), V(tst9,tst3) | −5, −12 and −15 V. Both TST3 and TST6 are independent sense returns at the fixture. |
| V(tst10,tst3) | Return offset across four parallel P3 contacts. |
| V(tst14,tst10)/22 | Signed S4 current in amperes. For any other branch use TST(10 + switch number) and its equivalent resistance. |
| I(L1), I(L2), I(L3), I(L4) | Buck, boost, −15 and −5 inductor currents. |

## What the circuit represents

- Standard runs use 27 °C, Gear integration, 25 ns maximum step, no waveform compression and 50 ms duration. The 12 V adapter starts with 680 µF charged. The board starts discharged with SW1 already on. The adapter feeds its reservoir through a behavioral 35 mΩ source characteristic capped at 3 A. The reservoir can supply a much larger brief pulse. The lead is 1.5 µH and 100 mΩ. The nominal input is at the source, not a remote-sensed 12.000 V at J1.
- L5 uses two 0.25 µH leakage paths at 15 mΩ each. Beads use 0.30 µH, 40 mΩ series and 200 Ω parallel. F1, F3 and F4 use fixed cold resistances of 25, 80 and 80 mΩ. The P2 and P3 contacts are 20 mΩ each, and selected switches add 30 mΩ. These parasitics are assumptions. No contact bounce, thermal rise, coupling between traces or distributed PCB extraction is included.
- Q1, Q2, the two shunt detectors, diodes and LED loads are simplified models. The AO4421 fit is a generic P-channel device. The capacitor and resistor connections use the Rev 5 netlist. Nominal capacitance is used with explicit series resistances in the deck. Ceramic voltage dependence and choke saturation are outside the baseline model.
- Each PWM block contains its own clock, ramp, current comparator, latch, error transconductance and switch. The reference and main loop parameters follow the existing project estimates in [startup-and-dips.py](../startup-and-dips.py) and the [original control study](../../../.archive/rev3/simulation/05-all-1khz.cir). The external feedback and compensation connections are explicit. U1 uses an estimated internal compensation network and a diode approximation for its synchronous low side. U4 and U7 compare feedback against their own moving negative returns. Switching rates of 400, 630, 484 and 484 kHz and the relative phases are fixed. Gate drivers and bootstrap capacitors C4, C30 and C44 are implicit. Timing and limit resistors appear at their schematic nodes, with the resulting settings coded as parameters. Changing those resistors alone does not retune a behavioral IC.
- U1, U3 and the inverters use approximate 5, 20 and 2.11 ms reference ramps. U8 and U11 use actual divider nodes, ramp capacitors and simplified pass currents with 1.19 and 1.515 A limits. These models do not implement all hysteresis, reverse leakage, foldback, fault response or retry timing. The linear regulators draw pass current from their parent rails with assumed dropout of 0.35, 2 and 2 V and output resistances of 0.05, 0.10 and 0.10 Ω. They lack a validated AC transfer function. Very low modeled ripple on those outputs cannot establish real rejection or noise.
- This is a nominal circuit experiment. LTspice reports local tolerance relaxations. Check the log and compare the independent cases before interpreting extrema. Junction temperatures, efficiency in hardware, current-limit survival, startup safety, stability margins, high-frequency noise, emissions and continuous ratings require independent verification.

## Cross-checks and data

The three `*-check.cir` cases substitute ideal label voltages and 1 µΩ connections to verify the standalone resistor arithmetic. [fine-digital.cir](fine-digital.cir) halves the step ceiling to 12.5 ns. [half-digital.cir](half-digital.cir) scales only the larger input and output ceramics and C11 to 50% for a sensitivity check. This is a hypothetical change, not a measured capacitance curve.

The three `warm-*.cir` decks use [warm.inc](warm.inc) with precharged capacitors, 150 pF and 2 Ω series at each switch node, a softer diode knee, different gate timing, trapezoidal integration and commands starting at 2 ms. These multiple changes together check whether the loaded result depends strongly on the initial state and switching approximation. Use the final 15 to 16 ms interval for these decks. The standard decks use 49 to 50 ms.

- [Profiles](profiles.csv) reports final time-weighted means, minimum headroom, highest winding current during the final window and solver-warning counts. J2 power sums signed socket voltage times signed branch current. The bank column excludes the switch and connector losses. Efficiency divides J2 watts by plug watts. Missing losses can make this optimistic.
- [Rails](rails.csv) reports the socket and live post means, peak-to-peak range over native solver points and worst excursion relative to label during the loading window (34.5 to 49 ms, or 1.5 to 15 ms warm). TST3 is the reference. Peak-to-peak figures use the mathematical model without a 20 MHz probe filter.
- [Branches](branches.csv) uses mean switched voltage relative to TST10 divided by the actual series-parallel nominal resistance. Branch watts there use squared mean voltage over resistance. Profile watts integrate instantaneous power.
- [Events](events.csv) measures the affected post before a command (last 200 µs), its largest deviation in the following 0.99 ms and the mean from 0.80 to 0.99 ms. The time of the extreme is relative to contact closure. Each row is one event in a sequence.
- Each profile includes three plot tables. The time column marks bin centers in ms. Startup uses 20 µs bins, staircase 10 µs and switching 20 ns. Entries are time-weighted means in volts, amperes and watts. The native extrema in the summary tables can exceed the ranges visible in these reduced plots. The 50 ms runs use the same startup until their first switch command.

## Reconstructing the figures

The tables use the original, uncompressed LTspice transient waveforms. Integrate the area under each trace with trapezoids and divide by elapsed time. Averaging the solver samples directly gives extra weight to crowded switching edges. For each display bin interpolate linearly to its edges. Times in the CSV files are in milliseconds. TST3 and TST6 have no current through their separate sense contacts, so the saved post voltages have the same values as the differences from TST3.

| Guide page | Source and display |
|---|---|
| 31 | Use base-startup.csv from 0 to 35 ms. Separate TST1/2/4/5 from TST9/8/7. [Startup extrema](startup-extrema.csv) give the last sample outside each band before 35 ms and the peaks of the input and winding currents. TP1 uses gin. |
| 32 | [Plug-in](plug-in.csv) uses 50 ns bins over the first 100 µs and [winding currents](charge-windings.csv) use 5 µs bins over 2.5–8 ms. Both use Base. Jack and TP1 are relative to gin. |
| 33 | Overlay pin and pout from each staircase file. Sum each branch current times its J2 voltage for pout. For example, S4 contributes V(p5v_out) × V(tst14,tst10) / 22. |
| 34 | Plot l2 and l3 from analog-switching.csv, 49.940–49.956 ms. |
| 35 | On the staircase files center Base TST9, Analog TST1 and Digital TST7 at commands 41, 39 and 43 ms. Subtract the preceding 0.2 ms mean and multiply by 1,000 for mV. |
| 36 | Use the same subtraction on Base TST8 and TST9 at 39 ms. [Coupling](coupling.csv) lists each post’s signed change of greatest magnitude from contact closure to 0.99 ms after the command. The extrema can occur at different times. |
| 37 | Subtract the 40 µs mean from TST9 in each switching file. Multiply by 1,000 for mV. |
| 38 | Repeat for TST4 in [Digital](digital-switching.csv) and [half capacitance](half-digital-switching.csv). |

Power balance for Digital gives 18.432 W into J1 minus 15.619 W leaving J2, about 2.813 W retained in the supply. Of those 15.619 W, 15.596 W reaches the resistors. The remaining 23 mW agrees with the sum of current squared times resistance in the seven live connections, the switch paths and the four parallel returns. The adapter and cable are upstream of J1.
