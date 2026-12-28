# Rev 5 supply with the Rev B load tester in LTspice

These LTspice circuit files model the Rev 5 supply and Rev B tester together. They use the board connections and fitted component values, with estimates for the internal behavior of the controllers. Both include files are local. You can run the circuits without custom symbols or encrypted libraries.

[Appendix C of the theory guide](../../../output/pdf/Theory-of-Operation.md#p65) compares the simplified controllers with models from Texas Instruments (TI) using the same sequence of switch commands. The [TI study directory](manufacturer/) explains how to prepare the libraries, set the initial conditions and choose the interval for each measurement.

## Running a simulation

Open [base.cir](base.cir), [analog.cir](analog.cir) or [digital.cir](digital.cir) in LTspice with both include files in the same folder. Run the transient analysis and open the SPICE error log to read the `.meas` results. If the executable is on your path, you can also run `LTspice.exe -b base.cir` from this folder. The project uses LTspice 26.2.1 for Windows. Each case can take several minutes and produces a large uncompressed waveform file. The Python scripts in the parent folder run separate studies.

| Case | Switches in order | First to last command | Ideal resistor power |
|---|---|---|---|
| Base | S6, S4, S7, S3, S9, S1, S10 | 35 to 41 ms | 13.688 W |
| Analog | S3, S9, S1, S10, S2, S11 | 35 to 40 ms | 15.011 W |
| Digital | S6, S4, S7, S3, S9, S1, S10, S5, S8 | 35 to 43 ms | 15.629 W |

All switches start open. The simulation sends a new command every 1 ms to fit the sequence into 50 ms. Each control voltage rises linearly from 0 to 1 V in 2 µs. The switch closes about 1.02 µs after the command and stays closed. Unselected switches remain open. The [bench procedure](../../../output/pdf/Theory-of-Operation.md#p45) requires longer waits and separate precautions.

## Predicted voltages under load

In all three runs, the seven live posts stay within ±5% of nominal during loading from 34.5 to 49 ms and throughout the last millisecond. TST7 shows the largest deviation during loading, about 1.97%. LTspice relaxed its numerical tolerance 5,505 times in Base, 4,885 times in Analog and 5,419 times in Digital. The [illustrated study](../../../output/pdf/Theory-of-Operation.md#p30) explains why those warnings affect confidence in individual peaks more than in averages under load.

## Voltages and currents to plot

The [Rev 5 netlist](../../12v-3a-to-8rail-rev5-kicad-netlist.net) and [Rev B XML](../../../rev5_tester_revB/verification/netlist.xml) define the connections. In [supply.inc](supply.inc) you can trace the input, four switching converters, three linear regulators and two electronic fuses. The [tester.inc](tester.inc) file connects 19 resistors, 11 switches, 21 test points and 13 plug contacts. RT1 through RT19 identify tester resistors so the supply can keep its schematic references.

| Trace | Meaning |
|---|---|
| V(jack,gin), I(Lcable) | Multiply the instantaneous voltage at J1 by the cable current and average the product for input power. |
| V(tp1,gin), V(bus) | TP1 measures the voltage after D1 relative to TP2 (gin). TP3 measures the filtered bus relative to TP4 (node 0). |
| V(p5), V(tp5), V(n15), V(n5) | These four converter outputs feed the circuits leading to the sockets. |
| V(tp6), V(n15) | The lowest positive voltage at U5 and the least negative voltage at U6 determine the available headroom. |
| V(tst1,tst3), V(tst2,tst3), V(tst4,tst3), V(tst5,tst3) | +15, +12, +5 and +3.3 V on the fixture. |
| V(tst7,tst3), V(tst8,tst3), V(tst9,tst3) | −5, −12 and −15 V. Both TST3 and TST6 are independent sense returns at the fixture. |
| V(tst10,tst3) | Return offset across four parallel P3 contacts. |
| V(tst14,tst10)/22 | Signed S4 current in amperes. For any other branch use TST(10 + switch number) and its equivalent resistance. |
| I(L1), I(L2), I(L3), I(L4) | Buck, boost, −15 and −5 inductor currents. |

## Circuit assumptions

Each standard run lasts 50 ms at 27 °C. LTspice uses Gear integration, a maximum step of 25 ns and no waveform compression. SW1 starts on with the board discharged. The adapter starts with 680 µF charged to 12 V. A 35 mΩ source model limits charging to 3 A, but the capacitor can briefly supply much more. The cable adds 1.5 µH and 100 mΩ, so the voltage at J1 can fall below 12 V.
Each winding of L5 has an estimated leakage inductance of 0.25 µH and 15 mΩ of resistance. Each ferrite bead uses 0.30 µH with 40 mΩ in series and 200 Ω in parallel. The model holds F1, F3 and F4 at their cold resistances of 25, 80 and 80 mΩ. Each P2 and P3 contact adds 20 mΩ and each closed switch adds 30 mΩ. The calculations omit contact bounce, heating, coupling between tracks and the distributed properties of the board.
The model simplifies Q1, Q2, both shunt detectors, the diodes and the LED loads. A generic MOSFET with a P channel represents the AO4421. Resistors and capacitors follow the Rev 5 netlist. Capacitors use nominal values and the series resistances in the file. The standard runs omit the effects of DC voltage on ceramic capacitance and of saturation on the choke.
### Switching controllers

Each pulse width controller includes a clock, ramp, current comparator, latch, error amplifier and switch. The reference voltages and loop settings come from [startup-and-dips.py](../startup-and-dips.py) and the [original control study](../../../.archive/rev3/simulation/05-all-1khz.cir). LTspice models the external feedback and compensation networks directly. U1 uses an estimate for its internal compensation and a diode for the lower synchronous switch. U4 and U7 each measure feedback relative to their own negative return.

U1, U3, U4 and U7 switch at 400, 630, 484 and 484 kHz respectively with fixed relative phases. The controller equations account for the gate drivers and bootstrap capacitors C4, C30 and C44. Timing and limit resistors connect to the schematic nodes, but the controller reads its settings from parameters. If you change a resistor, update the corresponding parameter as well.
The references rise in about 5 ms for U1, 20 ms for U3 and 2.11 ms for the inverters. U8 and U11 use the board dividers and timing capacitors, with approximate current limits of 1.19 and 1.515 A. The models simplify hysteresis, reverse leakage, current reduction during faults and restart timing.

U2, U5 and U6 draw current from the outputs that feed them. Their assumed dropout voltages are 0.35, 2 and 2 V, and their output resistances are 0.05, 0.10 and 0.10 Ω respectively. Their response to frequency lacks independent validation. The very small ripple they predict cannot establish actual noise or ripple rejection.
Check the log for tolerance warnings before interpreting peaks. The supplier still needs to verify junction temperatures, efficiency, behavior at the current limit, startup, stability margins, noise at high frequencies, emissions and continuous ratings.

## Comparing the simulation cases

The three `*-check.cir` files use ideal voltages and 1 µΩ connections to check the resistor calculations independently. [fine-digital.cir](fine-digital.cir) reduces the maximum step to 12.5 ns. [half-digital.cir](half-digital.cir) halves only C11 and the larger ceramic capacitors at the inputs and outputs. This case assumes a change in capacitance to test sensitivity. It uses no measured bias curve.

The three `warm-*.cir` files use [warm.inc](warm.inc). They begin with charged capacitors, add 150 pF in series with 2 Ω at each switching node and soften the diode response. They also change the gate timing, use trapezoidal integration and start the switch commands at 2 ms. Since several assumptions change together, the comparison cannot isolate any one effect. Compare the last millisecond of each run, from 15 to 16 ms for these cases and 49 to 50 ms for the standard cases.

### Reading the results

[Profiles](profiles.csv) lists averages weighted by elapsed time, minimum headroom, the highest winding current in the final interval and warning counts. J2 power sums the products of signed socket voltage and signed branch current. Bank power excludes switch and connector losses. Dividing J2 power by input power at the plug gives the modeled efficiency, which may run high if the model omits losses.
[Rails](rails.csv) gives mean socket and live post voltages relative to TST3, their full range at the original solver points and the largest deviation from nominal during loading. The loading intervals are 34.5 to 49 ms for standard runs and 1.5 to 15 ms for warm runs. These ranges include no 20 MHz probe filter.
[Branches](branches.csv) divides each mean switched voltage relative to TST10 by the equivalent nominal branch resistance. It calculates power from the square of that mean voltage divided by resistance. The profile totals use the average of instantaneous power instead.
[Events](events.csv) uses the last 200 µs before each command as the reference. It records the largest deviation over the next 0.99 ms and the average from 0.80 to 0.99 ms. The time of the extreme starts at contact closure. Earlier commands can still affect the same row.
Each profile has three plot files. The time column marks the center of each interval in milliseconds. Startup averages cover 20 µs, staircase averages 10 µs and switching averages 20 ns. Voltages, currents and powers use volts, amperes and watts. Averaging can hide the peaks in the original samples. All standard runs share the same startup until the first command.

## Reconstructing the figures

To reproduce an average from the original LTspice waveform, interpolate the values at the ends of the interval. Integrate the trace with the trapezoidal rule and divide by elapsed time. A simple average would give too much weight to the many samples near switching edges. The CSV files use milliseconds. Since no current flows in the separate sense contacts at TST3 and TST6, the saved post voltages equal the voltages relative to TST3.

| Guide page | Source and display |
|---|---|
| 31 | Use base-startup.csv from 0 to 35 ms. Separate TST1/2/4/5 from TST9/8/7. [Startup extrema](startup-extrema.csv) give the last sample outside each band before 35 ms and the peaks of the input and winding currents. TP1 uses gin. |
| 32 | [Input current](plug-in.csv) uses 50 ns intervals for the first 100 µs. The [winding currents](charge-windings.csv) use 5 µs intervals from 2.5 to 8 ms. Both files use Base. The jack and TP1 voltages use gin as their reference. |
| 33 | Overlay pin and pout from each staircase file. Sum each branch current times its J2 voltage for pout. For example, S4 contributes V(p5v_out) × V(tst14,tst10) / 22. |
| 34 | Plot l2 and l3 from analog-switching.csv between 49.940 and 49.956 ms. |
| 35 | On the staircase files center Base TST9, Analog TST1 and Digital TST7 at commands 41, 39 and 43 ms. Subtract the preceding 0.2 ms mean and multiply by 1,000 for mV. |
| 36 | Use the same subtraction on Base TST8 and TST9 at 39 ms. [Coupling](coupling.csv) lists each post’s signed change of greatest magnitude from contact closure to 0.99 ms after the command. The extrema can occur at different times. |
| 37 | Subtract the 40 µs mean from TST9 in each switching file. Multiply by 1,000 for mV. |
| 38 | Repeat for TST4 in [Digital](digital-switching.csv) and [half capacitance](half-digital-switching.csv). |

In Digital the supply takes 18.432 W at J1 and delivers 15.619 W at J2, a difference of 2.813 W. The resistors receive 15.596 W. The remaining 23 mW agrees with the sum of I²R losses in the seven live connections, the switches and the four parallel returns. Measuring at J1 excludes the adapter and cable.
