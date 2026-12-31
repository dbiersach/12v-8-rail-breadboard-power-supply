# Rev 6 load steps with TI transient models

[Base](ti-base.cir), [Analog](ti-analog.cir) and [Digital](ti-digital.cir) use [precharged.inc](precharged.inc) with the [Rev B network and test cable](../tester.inc). The input switch is already on, the power capacitors have initial voltages and the inductors start with zero current. U12 uses a 28.3 mΩ resistor. This omits the U12 ILM and DVDT programming circuit, reverse blocking and all U12 fault behavior. Use the [long runs](../README.md) for the input ramp.

## Required models

Use the shared [model preparation script](../../../../../rev5/simulation/ltspice/manufacturer/Prepare-TIModels.ps1) in its own directory under PowerShell 7. Its [model notes](../../../../../rev5/simulation/ltspice/manufacturer/README.md) specify the archive checks, local adaptations and licensing. The relative includes reference that directory’s private folder. Keep the original and adapted libraries local under the [TI terms](https://www.ti.com/legal/terms-conditions/terms-of-use.html). No private model is included. The extra ATL431A library produced by the common script is unused.

| Designator | TI archive | Model in this study |
| --- | --- | --- |
| U1 | [SLVMBL9](https://www.ti.com/lit/zip/SLVMBL9) | TPS54302 with STEADY_STATE set to 1 |
| U3 | [SLVMD92](https://www.ti.com/lit/zip/SLVMD92) | TPS55340 with SS set to 1 |
| U4 and U7 | [SLVMCU1](https://www.ti.com/lit/zip/SLVMCU1) | TPS54560 with FAST set to 1, floating references and the shared oscillator limiter |
| U8 | [SLVMAE6](https://www.ti.com/lit/zip/SLVMAE6) | TPS25921A with internal ramp state initialized |

The deck adds 5 pF at the enable pins and 100 pF with 2 Ω in series at each switching node as numerical parasitics. These are modeling assumptions. The three linear regulators and U11 retain approximate models. The TPS259470A model is encrypted for another simulator. No encrypted library is required or converted.

## Reproducing the windows

From this folder run `LTspice.exe -b ti-digital.cir` with LTspice 26.2.1 on the path, or open a deck directly. Each uses Gear, 27 °C, UIC, 25 ns maximum step, RELTOL 0.003, ABSTOL 1 nA, VNTOL 10 µV, GSHUNT 1 pS, CSHUNT 1 fF, TRTOL 7 and no waveform compression. The [parent study](../README.md) defines ground, cable, contact and power conventions. Use `I(Rlim)` for U12 current. Loads close in profile order every 25 µs starting at 200 µs. All three decks stop at 1.2 ms.

Plot `V(tst4,tst3)` and `V(tst7,tst3)` from 0.15 to 1.2 ms for the [Digital steps](ti-digital-steps.csv). For [power](profiles.csv) and [rail readings](rails.csv) the final window spans 1.0 to 1.2 ms. Compare the two 100 µs halves for drift before treating an average as steady. On Digital the −15 V reservoir continues to charge. The [manual](../../../manual/Theory-of-Operation.md#p37) estimates the scale of that energy change.

An exploratory combination of the behavioral input ramp and precharged TI controllers failed to converge in the U3 model within the first few nanoseconds. Changing tolerances alone did not resolve it. All three runs reach 1.2 ms. LTspice relaxes its numerical tolerance once during Base at 0.454 ms and once during Analog at 1.166 ms. The Analog warning falls inside the averaging window. Digital has no such warning. The logs warn of small internal diode emission coefficients and assume zero DC volts for the U8 sensing source. These short runs cannot verify cold startup, thermal performance, protection or a continuous output rating.
