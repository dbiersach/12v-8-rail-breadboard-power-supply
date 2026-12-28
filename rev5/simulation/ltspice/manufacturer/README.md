# Rev 5 with TI transient models and the Rev B tester

[Appendix C of the theory guide](../../../../output/pdf/Theory-of-Operation.md#p65) explains the waveforms and limitations on [pages 65 to 70 of the PDF](../../../../output/pdf/Theory-of-Operation.pdf#page=65). This study uses five TI PSpice libraries at seven IC positions. All four switching converters use TI's transient models. Four other ICs retain the [parent study](../README.md) approximations. The stimulus, starting conditions and timing differ from the original 50 ms experiment with a discharged board. These results describe a short load transient.

## Run in LTspice

Use PowerShell 7 and LTspice 26.2.1 for Windows. PowerShell prepares the private vendor libraries. LTspice performs all circuit simulations. From this directory run the following command.

```powershell
./Prepare-TIModels.ps1
```

It downloads the five public ZIPs directly from TI, checks the original library bytes against the expected SHA-256 digests and creates local copies for LTspice under `private/`. An offline copy of the original ZIPs works with `./Prepare-TIModels.ps1 -Archives C:\path\to\archives` using the table's short filenames, e.g. `SLVMBL9.zip`. A changed release or unexpected local edit stops preparation. Review new pin orders, functions, licensing and test results before changing digests. The manufacturer files and their derivatives stay local. See the TI model notices and [TI terms](https://www.ti.com/legal/terms-conditions/terms-of-use.html) for use and distribution.

Open the desired circuit in LTspice and run it. The equivalent batch command with LTspice on PATH is `LTspice.exe -b ti-base.cir`. Keep [tester.inc](../tester.inc) and [warm.inc](../warm.inc) in the parent directory. Allow ample runtime and hundreds of megabytes per uncompressed waveform. Read the error log for the ten measurements and check the final time before interpreting any results. A raw file alone can contain a stopped run.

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

All seven posts stay within the provisional ±5% windows during loading. TST7 in Digital approaches zero most closely relative to its label, reaching −4.819 V at 0.509 ms. The finer run shifts the peak by less than 0.4 mV and changes mean input power by 0.006 W. The recorded effective oscillator currents for the three main cases range from 4.58 to 5.40 µA during loading, inside the preparation script’s bounds. LTspice relaxes tolerance once in Analog and zero times in Base and Digital.

## Model provenance

| Rev 5 | Fitted IC | Official source and coverage |
|---|---|---|
| U1 | TPS54302DDCR | [SLVMBL9](https://www.ti.com/lit/zip/SLVMBL9) v1.00, synchronous buck |
| U3 | TPS55340RTER | [SLVMD92](https://www.ti.com/lit/zip/SLVMD92) v2.00, boost. [SLVM589](https://www.ti.com/lit/zip/SLVM589) contains the same transient library. |
| U4, U7 | TPS54560DDAR | [SLVMCU1](https://www.ti.com/lit/zip/SLVMCU1) v1.10, two floating interfaces |
| U8 | TPS25921ADR | [SLVMAE6](https://www.ti.com/lit/zip/SLVMAE6) v1.1, positive 15 V eFuse. TI excludes quiescent and shutdown current. |
| U9, U10 | ATL431AIDBZR | [SLVMBJ2](https://www.ti.com/lit/zip/SLVMBJ2) v1.40, shunt references. Temperature effects are omitted. |
| U11 | TPS259470ARPWR | [SLVMDJ6](https://www.ti.com/lit/zip/SLVMDJ6) includes the 470A selection inside a PSpice library that uses Cadence encryption. LTspice uses the earlier behavioral current and slew limits. |
| U2, U5 | LDL1117S33R, L78M12CDT-TR | No suitable public transient downloads located on the [LDL1117](https://www.st.com/en/power-management/ldl1117.html) or [L78M](https://www.st.com/en/power-management/l78m.html) pages. |
| U6 | MC79M12CDTRKG | No portable transient library located on [onsemi's product page](https://www.onsemi.com/products/power-management/linear-regulators-ldo/mc79m12). |

The three pass stages use fixed regulation, dropout, output resistance and current limits. Their very small computed ripple cannot establish noise or line rejection. The Rev B board is passive. Discrete semiconductors, inductors and the adapter retain approximate characteristics. The component connections follow the [KiCad netlist](../../../12v-3a-to-8rail-rev5-kicad-netlist.net). All IC pin nets agree with the PCB. No component, routing or fabrication changes are involved.

## Interface and conversion details

- Each TI library is scoped inside its own wrapper to keep helper names local. U1 has C4 from BOOT to SW. U3 joins all three SW ports, connects VIN and EN to the bus, and grounds SYNC, reserved pins, grounds and pad. Its 75 kΩ timing resistor, 100 nF timing capacitor, divider and compensation use the original nets.
- The TPS54560 library refers to global zero and connects its GND to it through 1 mΩ. Direct use would shunt the negative rail. In [precharged.inc](precharged.inc), each E element presents a pin voltage relative to the chip's own return. The series 0 V source measures current. The F element draws that same signed current at the original pin and returns it to the negative rail. Thus a pin drawing 0.1 A at +11 V with local return −15 V sees 26 V and transfers 2.6 W on either side. The same mapping handles GND_IN for each ATL431A. The interfaces contain no regulation equations.
- C30 and C44 sit between BOOT and SW. U4 EN has only a numerical 1 TΩ leakage path. U7 EN uses its actual divider. External compensation, FB and timing nodes all reference the moving returns. The input and output grounds stay separate through L5.
- The preparation script translates PSpice Boolean XOR to the absolute difference of two truth values and uses nominal 59 mΩ for U3's internal resistor, omitting PSpice's DEV statistical keyword. It preserves the original ZIPs. The local TPS54560 variant bounds the oscillator's effective timing current to 1 nA to 100 µA and floors its logic divisor at one during initialization. This avoids invalid fractional powers or division by zero while the logic states are being established. These edits are simulator adaptations, without manufacturer validation.
- In [timing.csv](timing.csv), invert the TI expression using effective current in A = 0.001 × (FSW / 0.101756)^(1 / 1.008). The FSW node is a scaled internal signal. Compare it with U3_N16532327 inside each TPS54560, the oscillator drive after foldback. Interior current values exclude clipping at the saved samples. Equal drives are consistent with the normal divisor of one. This check cannot establish behavior between time points or inside solver iterations.

## Conditions and limits

The adapter model uses a 12 V source, a 3 A charging limit, a precharged 680 µF reservoir and a 100 mΩ, 1.5 µH cable. Board ground is node 0. All 13 contacts, 11 switches and 19 resistors use the [Rev B circuit](../tester.inc). The voltage reference is TST3. The load returns through four P3 contacts at TST10. Contacts add 20 mΩ each and closed switches add 30 mΩ. Nominal components operate at 27 °C. The added 5 pF enable capacitances, 100 pF with 2 Ω series at each switching node and 30 mV Schottky smoothing are estimates.

The paired runs begin with charged capacitors, zero winding currents, controller startup options STEADY_STATE=1, SS=1 and FAST=1, and initial estimates for U8 timing nodes. This is an approximate starting condition. The first 200 µs are excluded from the loading comparison. A new command starts every 25 µs with 2 µs control rise and contact closure about 1.02 µs later. Times are compressed and the [physical test procedure](../../../../output/pdf/Theory-of-Operation.md#p45) uses separate precautions and much longer waits.

Gear integration uses a 25 ns maximum step, RELTOL 0.003, ABSTOL 1 nA, VNTOL 10 µV, TRTOL 7, GSHUNT 1 pS, CSHUNT 1 fF and no compression. [Fine Digital](fine-ti-digital.cir) halves the step ceiling. Actual time points are adaptive. LTspice warns about very small internal diode emission coefficients and assumes 0 V for the unnamed value on U8's VSENSE meter. Count tolerance relaxations separately. Controller state, pass transistor behavior, gate timing and parasitics differ between the TI and reference circuits. Neither arm establishes phase margin, full startup, physical efficiency, thermal performance or continuous ratings.

## Reading the data

- [Profiles](profiles.csv) and [rails](rails.csv) use 1.000 to 1.200 ms. Integrate at native solver points with a trapezoidal rule, interpolating both boundaries, then divide by interval length. The drift columns subtract the first 100 µs mean from the second. A changing stored energy makes the ratio of output to input power an unreliable efficiency measurement.
- Input watts average V(jack,gin) × I(Lcable). For each branch use its switched post minus TST10, divided by its effective resistance, for signed current. The bank sums squared resistor voltages divided by resistance. J2 sums the signed branch current times socket voltage. Their difference agrees with I²R in live contacts, switches and the 5 mΩ parallel return.
- [Events](events.csv) records all seven posts for each 25 µs command interval. The signed change is the largest departure from the value at the command. Several responses overlap. [Windings](windings.csv) gives mean, RMS, range and upward crossings of the mean in the 200 µs observation interval. Count crossings cautiously because ringing can add extra crossings.
- The load and detail CSVs provide averages weighted by elapsed time with centers in milliseconds. The load files cover 0.2 to 1.2 ms in 1 µs bins. The detail files cover 1.16 to 1.20 ms in 20 ns bins. Native maxima can exceed what the binned traces show. Voltages use volts, currents amperes and powers watts.
- [U8 alone](efuse.cir) drives 39 Ω and 22 µF from a source rising to 15.117 V in 1 ms with the Rev 5 divider, R19 and C55. [Ramp data](efuse-ramp.csv) uses 25 µs bins. This independent fixture checks the TI eFuse timing. The paired runs use explicit starting conditions and do not load its saved bias file.

- [Early startup](startup.cir) uses [cold.inc](cold.inc) with the TI controller startup options at zero, SW1 on, an initially discharged board, and all Rev B loads open for 5 ms. [Early traces](startup-early.csv) use 5 µs bins. The voltage on TST1 is still zero at the endpoint. The initial cable peak is 22.95 A at native resolution. The precharged adapter reservoir supplies the brief pulse through the cable. This is a simulated peak, not a pin rating.
- A direct startup attempt with the initial PSpice translation stopped near 3.43 ms. Other settings stopped near 4.04 ms. The guarded diagnostic reaches 5 ms, which is its specified endpoint. The short comparisons do not reproduce the full 50 ms experiment. The source of the earlier failures cannot be assigned to one physical component from LTspice's last reported node.
