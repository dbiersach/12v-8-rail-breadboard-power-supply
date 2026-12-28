# Rev 5 with TI transient models and the Rev B tester

[Appendix C of the theory guide](../../../../output/pdf/Theory-of-Operation.md#p65) compares two simulations of the same brief changes in load on [pages 65 to 70 of the PDF](../../../../output/pdf/Theory-of-Operation.pdf#page=65). Five Texas Instruments (TI) libraries model seven ICs, including all four switching converters. The other four ICs use the approximations from the [parent study](../README.md). These runs start with charged capacitors and use different timing from the 50 ms study that starts with a discharged board.

## Preparing the libraries and running LTspice

The study uses PowerShell 7 and LTspice 26.2.1 for Windows. To prepare local copies of the TI libraries, run this command from the directory containing this README.

```powershell
./Prepare-TIModels.ps1
```

The script downloads five ZIP archives from TI and compares each original library with its expected SHA-256 digest. It writes the adapted libraries to `private/`. For an offline installation, use `./Prepare-TIModels.ps1 -Archives C:\path\to\archives` with the short filenames from the table, such as `SLVMBL9.zip`.

If a library differs from the expected version, the script stops. Review the pin order, functions, licensing and test results before changing any digest. Keep the manufacturer files and their derivatives local. The notices in each model and the [TI terms](https://www.ti.com/legal/terms-conditions/terms-of-use.html) cover use and distribution.

Keep [tester.inc](../tester.inc) and [warm.inc](../warm.inc) in the parent directory. Open a circuit in LTspice and run it, or use `LTspice.exe -b ti-base.cir` if LTspice is on your path. Allow several hundred megabytes for each uncompressed waveform. Check the final time and the ten measurements in the error log before using the results. LTspice can write a raw file even when it stops early.

| Profile | TI circuit | Same timing, earlier models | Rev B switches in order |
|---|---|---|---|
| Base | [ti-base.cir](ti-base.cir) | [ref-base.cir](ref-base.cir) | S6, S4, S7, S3, S9, S1, S10 |
| Analog | [ti-analog.cir](ti-analog.cir) | [ref-analog.cir](ref-analog.cir) | S3, S9, S1, S10, S2, S11 |
| Digital | [ti-digital.cir](ti-digital.cir) | [ref-digital.cir](ref-digital.cir) | Base then S5, S8 |

## Results for the last 200 µs

| Profile | TI input at J1 | TI output at J2 | Earlier model output with matching timing | TI output at the resistors |
|---|---:|---:|---:|---:|
| Base | 17.82 W | 13.64 W | 13.65 W | 13.62 W |
| Analog | 18.99 W | 14.91 W | 14.94 W | 14.89 W |
| Digital | 20.08 W | 15.55 W | 15.56 W | 15.53 W |

All seven posts stay within the provisional ±5% limits during loading. The largest relative drop occurs at TST7 under the Digital load. It reaches −4.819 V at 0.509 ms. With a smaller time step, that peak changes by less than 0.4 mV and mean input power changes by 0.006 W.

The recorded effective oscillator currents range from 4.58 to 5.40 µA during loading in the three main runs. All lie within the bounds in the preparation script. LTspice relaxed its tolerance once in Analog and never in Base or Digital.

## Sources for the IC models

| Rev 5 | Fitted IC | Official source and coverage |
|---|---|---|
| U1 | TPS54302DDCR | [SLVMBL9](https://www.ti.com/lit/zip/SLVMBL9) v1.00, synchronous buck |
| U3 | TPS55340RTER | [SLVMD92](https://www.ti.com/lit/zip/SLVMD92) v2.00, boost. [SLVM589](https://www.ti.com/lit/zip/SLVM589) contains the same transient library. |
| U4, U7 | TPS54560DDAR | [SLVMCU1](https://www.ti.com/lit/zip/SLVMCU1) v1.10, two floating interfaces |
| U8 | TPS25921ADR | [SLVMAE6](https://www.ti.com/lit/zip/SLVMAE6) v1.1, positive 15 V eFuse. TI excludes quiescent and shutdown current. |
| U9, U10 | ATL431AIDBZR | [SLVMBJ2](https://www.ti.com/lit/zip/SLVMBJ2) v1.40, shunt references. Temperature effects are omitted. |
| U11 | TPS259470ARPWR | [SLVMDJ6](https://www.ti.com/lit/zip/SLVMDJ6) includes the 470A selection inside a PSpice library that uses Cadence encryption. LTspice uses the earlier behavioral current and slew limits. |
| U2, U5 | LDL1117S33R, L78M12CDT-TR | The study found no suitable public transient libraries on the [LDL1117](https://www.st.com/en/power-management/ldl1117.html) or [L78M](https://www.st.com/en/power-management/l78m.html) pages. |
| U6 | MC79M12CDTRKG | The study found no portable transient library on [onsemi's product page](https://www.onsemi.com/products/power-management/linear-regulators-ldo/mc79m12). |

The three linear regulator models use fixed values for regulation, dropout, output resistance and current limits. They cannot predict actual ripple rejection or noise. The passive tester and supply connections follow the board designs, and all IC pins in the [KiCad netlist](../../../12v-3a-to-8rail-rev5-kicad-netlist.net) match the PCB. The discrete semiconductors, inductors and adapter still use approximate characteristics.

## Adapting the TI models to LTspice

Each TI library has a separate wrapper so helper names stay local. On U1, C4 connects BOOT to SW. U3 joins its three SW ports, connects VIN and EN to the bus and grounds SYNC, the reserved pins, ground pins and exposed pad. Its 75 kΩ timing resistor, 100 nF timing capacitor, divider and compensation use the original connections.
### Local ground for the inverters

The TPS54560 library connects GND to simulator zero through 1 mΩ. A direct connection would nearly short the negative supply. In [precharged.inc](precharged.inc) each E element presents a pin voltage relative to the chip’s own return. A 0 V source in series measures current. The F element draws that signed current from the original board pin and returns it to the negative rail.

For example, a pin at +11 V with a return at −15 V sees 26 V. At 0.1 A the power is 2.6 W on either side of the interface. The same method handles GND_IN for each ATL431A. The interfaces only translate voltage and current. The chip models control regulation.
C30 and C44 connect BOOT to SW. The model gives U4 EN a 1 TΩ leakage path for numerical stability and connects U7 EN to its actual divider. External compensation, feedback and timing circuits use each chip’s local return. L5 separates the input and output ground connections.
### Timing calculations

The preparation script represents Boolean XOR as the absolute difference between two truth values. For the internal resistor in U3 it keeps the nominal 59 mΩ and omits the PSpice DEV statistical keyword. The original archives stay intact.

During initialization the local TPS54560 model limits effective timing current to the range from 1 nA to 100 µA and keeps the logic divisor at or above one. These limits prevent invalid fractional powers and division by zero while the logic settles. TI has not validated these adaptations.
To check [timing.csv](timing.csv), recover the effective current in amperes from `0.001 × (FSW / 0.101756)^(1 / 1.008)`. FSW represents a scaled internal signal. Compare it with U3_N16532327, the oscillator drive after foldback in each TPS54560. Matching drives agree with the normal divisor of one. Currents strictly inside the bounds exclude clipping at the saved samples. They cannot establish what happened between samples or during solver iterations.

## Conditions and limits

The simulated 12 V adapter charges a 680 µF capacitor through a 3 A limit and feeds a cable with 100 mΩ and 1.5 µH. Node 0 represents board ground. The [Rev B circuit](../tester.inc) includes 13 contacts, 11 switches and 19 resistors. TST3 provides the voltage reference. Load current returns from TST10 through the four P3 contacts. Each contact adds 20 mΩ and each closed switch adds 30 mΩ.

The simulations use nominal values at 27 °C. Estimates include 5 pF at the enable pins, 100 pF in series with 2 Ω at each switching node and 30 mV of smoothing for the Schottky diodes.

The paired runs start with charged capacitors, zero winding currents and estimates for the timing voltages at U8. The controller options are `STEADY_STATE=1`, `SS=1` and `FAST=1`. To reduce the influence of these approximate starting conditions, the comparison excludes the first 200 µs. Switch commands follow every 25 µs. The control voltage rises over 2 µs and the contact closes about 1.02 µs after its command. The [physical test procedure](../../../../output/pdf/Theory-of-Operation.md#p45) requires much longer waits.

LTspice uses Gear integration with adaptive steps up to 25 ns, RELTOL 0.003, ABSTOL 1 nA, VNTOL 10 µV, TRTOL 7, GSHUNT 1 pS, CSHUNT 1 fF and no compression. [Fine Digital](fine-ti-digital.cir) halves the maximum step. LTspice warns about small internal diode emission coefficients and assumes 0 V for the unspecified value on the VSENSE meter in U8. Count tolerance warnings separately.

The two circuits differ in controller state, transistor behavior, gate timing and estimated stray resistance and capacitance. These runs cannot establish phase margin, full startup behavior, hardware efficiency, thermal performance or continuous ratings.

## Reading the data

[Profiles](profiles.csv) and [rails](rails.csv) cover 1.000 to 1.200 ms. Interpolate the values at both boundaries, integrate between the original solver points using trapezoids and divide by elapsed time. The drift columns subtract the mean for the first 100 µs from the mean for the second. While stored energy changes, the ratio of output to input power cannot establish steady efficiency.
Average V(jack,gin) × I(Lcable) for input power. To calculate signed branch current, subtract TST10 from the switched voltage and divide by branch resistance. Sum V²/R across the resistors for bank power. At J2 sum each signed branch current times its socket voltage. The difference agrees with I²R losses in the live contacts, switches and 5 mΩ parallel return.
[Events](events.csv) records all seven posts for each 25 µs interval. The signed change is the largest departure from the voltage at the command. Responses can overlap. [Windings](windings.csv) lists the mean, root mean square (RMS), range and number of upward crossings of the mean in 200 µs. Ringing can cause extra crossings.
The load files average 1 µs at a time from 0.2 to 1.2 ms. The detail files average 20 ns at a time from 1.16 to 1.20 ms. Each CSV gives the center of the interval in milliseconds and averages weighted by elapsed time in volts, amperes and watts. Short peaks can exceed the plotted values.
## Separate timing and startup tests

In [U8 alone](efuse.cir) a source rises to 15.117 V in 1 ms and the eFuse drives 39 Ω and 22 µF with the Rev 5 divider, R19 and C55. The [Ramp data](efuse-ramp.csv) use 25 µs intervals. The paired simulations specify their own initial conditions and do not use the saved bias file from this test.

[Early startup](startup.cir) uses [cold.inc](cold.inc) with the TI startup options at zero, SW1 on, the board discharged and all tester switches open for 5 ms. The [Early traces](startup-early.csv) average 5 µs per point. TST1 still reads zero at 5 ms. At the original sample resolution, current from the charged adapter capacitor reaches 22.95 A in the cable. That brief simulated peak cannot establish a pin rating.
The initial PSpice translation stopped near 3.43 ms. Other settings stopped near 4.04 ms. With the numerical limits on the oscillator, the startup run reaches its specified endpoint of 5 ms. It cannot reproduce the full 50 ms experiment. The last node LTspice reports before stopping does not identify which physical component, if any, caused the failure.
