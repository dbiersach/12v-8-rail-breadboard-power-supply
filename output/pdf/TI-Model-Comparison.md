# Rev 5 power supply with TI models

LTspice simulations with the Rev B load tester

**Dave Biersach**

[Theory of operation](Theory-of-Operation.md) · [Simulation files and data](../../rev5/simulation/ltspice/manufacturer/)

## Contents

- [Manufacturer models and their limits](#p2)
- [Startup of the board and the U8 eFuse](#p3)
- [Power at the input, socket and load bank](#p4)
- [The −5 V dip under the Digital load](#p5)
- [Rail voltages and inductor currents](#p6)
- [How to distinguish drift from ripple](#p7)


<a id="p2"></a>

## Manufacturer models and their limits

A data sheet tells us what a chip should do. A manufacturer’s SPICE model also describes how some of its internal circuits react over time. Does it predict the same response as the simpler circuits in Chapter 3 of the theory guide?

### What changed in the simulation

The comparison uses the same Rev 5 connections and all 19 Rev B resistors. All 74 IC pin connections in the schematic agree with the PCB, including the exposed pads. The tester has no ICs. Texas Instruments supplies five readable PSpice models covering seven positions, including every switching converter.

| Position | Part family | Model used |
| --- | --- | --- |
| U1 | TPS54302 | [SLVMBL9](https://www.ti.com/lit/zip/SLVMBL9) • synchronous buck, including both switches |
| U3 | TPS55340 | [SLVMD92](https://www.ti.com/lit/zip/SLVMD92) • boost converter with external D3 |
| U4, U7 | TPS54560 | [SLVMCU1](https://www.ti.com/lit/zip/SLVMCU1) • two copies with local references |
| U8 | TPS25921A | [SLVMAE6](https://www.ti.com/lit/zip/SLVMAE6) • eFuse, timing and current limit |
| U9, U10 | ATL431A | [SLVMBJ2](https://www.ti.com/lit/zip/SLVMBJ2) • two precision shunt references |
| U11 | TPS259470A | The [TI family model](https://www.ti.com/lit/zip/SLVMDJ6) is encrypted for Cadence PSpice. The earlier approximation remains. |
| U2, U5, U6 | LDL1117, L78M12, MC79M12 | No suitable public transient libraries located at ST or onsemi. The three linear stages keep the earlier estimates. |

### Why a direct connection can give a false answer

The TPS54560 model ties its ground to the simulator’s zero through 0.001 Ω. That would nearly short a negative rail. The interface instead presents each pin voltage relative to that chip’s return. It measures the current into the model and draws exactly that current between the corresponding board pin and the local return.

For example, U4 sees a bus near +11 V and a return near −15 V. The difference is 26 V. At an instant when its input draws 0.1 A, the modeled port transfers 2.6 W in either coordinate system.

> TI writes these files for PSpice. The [model directory](https://github.com/dbiersach/12v-8-rail-breadboard-power-supply/tree/main/rev5/simulation/ltspice/manufacturer) gives the adaptations, original file checks, pin connections and a repeatable download procedure. The adaptations have no independent validation from TI.

<a id="p3"></a>

## Startup of the board and the U8 eFuse

One experiment follows the board from a discharged state. A second gives U8 a known input so that its timing can be understood on its own.

![The time scales differ. The upper panel shows the supply with the tester attached and all switches open in 5 µs averages. The lower panel uses a separate eFuse circuit with 25 µs averages.](figures/ti-start.png)

*The time scales differ. The upper panel shows the supply with the tester attached and all switches open in 5 µs averages. The lower panel uses a separate eFuse circuit with 25 µs averages.*

### Why the negative output moves first

At 5 ms the bus has reached 10.4 V and TST9 is at −6.91 V. The +15 V post is still at zero. U8 needs a higher input before it opens the path. Earlier solver attempts stopped near 3.43 ms and 4.04 ms. The adapted model reached the 5 ms endpoint. This short check cannot predict the rest of the startup.

### How slowly does U8 pass the rising voltage?

In the lower experiment TP5 rises to 15.117 V in 1 ms. U8 drives 39 Ω and 22 µF with the actual divider, current setting and C55. Its timing pin charges before the output rises. TP6 passes 10% of the input’s final value at 5.03 ms and 90% at 16.99 ms. That roughly 12 ms interval describes the middle 80% of the rise.

> The 39 Ω load belongs only to this timing check. The three profile runs use the complete Rev B tester. They start with stored charge and cannot determine when the real board will be ready.

<a id="p4"></a>

## Power at the input, socket and load bank

Each circuit starts with charged capacitors. The first switch command comes at 0.200 ms, then another follows every 25 µs. The next load can arrive while the circuit is still responding to the last one.

![TI model runs with Rev B. Each point averages 1 µs. The jack power trails the socket demand because the output capacitors can supply current immediately. The table averages the last 0.2 ms.](figures/ti-watts.png)

*TI model runs with Rev B. Each point averages 1 µs. The jack power trails the socket demand because the output capacitors can supply current immediately. The table averages the last 0.2 ms.*

| Profile | J1 volts | J1 amps | J1 watts | J2 watts | Bank watts |
| --- | --- | --- | --- | --- | --- |
| Base | 11.796 | 1.511 | 17.82 | 13.64 | 13.62 |
| Analog | 11.783 | 1.611 | 18.99 | 14.91 | 14.89 |
| Digital | 11.770 | 1.706 | 20.08 | 15.55 | 15.53 |

In Analog, the two 15 V outputs carry the largest loads. The socket delivers 14.91 W, about 0.03 W below the earlier model with matching timing. About 15 mW heats the simulated plug contacts and switches. The rest reaches the resistors.

> In Analog the mean input power fell 73 mW between the two halves of the final window. Changes in stored energy affect the power ratio, so it cannot establish steady efficiency. The longer run in Chapter 3 of the theory guide uses different models and timing.

<a id="p5"></a>

## The −5 V dip under the Digital load

Look at Digital with the same switch commands in both runs. The two extra loads switch onto +5 V at 0.375 ms and −5 V at 0.400 ms. Both traces include the effects of the earlier switches.

![Rev B live posts relative to TST3 in 1 µs averages. Both panels show volts. Read the bottom scale carefully. Closer to the top means less negative.](figures/ti-step.png)

*Rev B live posts relative to TST3 in 1 µs averages. Both panels show volts. Read the bottom scale carefully. Closer to the top means less negative.*

### Follow the −5 V rail

The TI model predicts a peak of −4.819 V near 0.509 ms. Under the same timing, the earlier model reaches −4.868 V near 0.471 ms. The two extremes differ by about 50 mV. The TI case uses 0.181 V of the allowed 0.250 V excursion toward zero, leaving about 69 mV before the provisional −4.75 V boundary.

Halving the maximum time step from 25 to 12.5 ns reproduces the TI peak within 0.4 mV. This makes the transient worth checking on the board. It says little about component tolerances or the effect of a warm fuse.

> The 25 µs spacing deliberately overlaps responses. The 2% shift criterion applies separately once the voltage settles. A supplier should record the level before the step, the peak and the settled value independently.

<a id="p6"></a>

## Rail voltages and inductor currents

The table gives mean voltages at the live posts, using TST3 as zero, from 1.000 to 1.200 ms. Read the three columns across a row to see what changed when a different set of loads drew current.

| Live post | Base (V) | Analog (V) | Digital (V) |
| --- | --- | --- | --- |
| TST1  •  +15 V | +15.037 | +15.015 | +15.035 |
| TST2  •  +12 V | +11.990 | +11.990 | +11.990 |
| TST4  •  +5 V | +5.073 | +5.101 | +5.056 |
| TST5  •  +3.3 V | +3.289 | +3.300 | +3.289 |
| TST7  •  −5 V | −4.945 | −5.039 | −4.918 |
| TST8  •  −12 V | −11.990 | −11.990 | −11.990 |
| TST9  •  −15 V | −14.884 | −14.870 | −14.883 |

![Analog, 20 ns averages. The two models drive the same 10 µH inductors. L2 supplies the boost stage. L3 supplies the −15 V inverter. Their instantaneous currents can exceed the external load currents.](figures/ti-coils.png)

*Analog, 20 ns averages. The two models drive the same 10 µH inductors. L2 supplies the boost stage. L3 supplies the −15 V inverter. Their instantaneous currents can exceed the external load currents.*

The TI models keep all seven posts inside the provisional ±5% windows throughout loading. In Analog, L3 reaches 2.11 A even though the −15 V tester branch draws about 0.43 A. The inverter also supplies U6 and delivers energy only during part of each cycle.

> LTspice relaxed its numerical tolerance once in Analog. Base and Digital finished without a relaxation. All three logs warn about very steep diode curves. Use the traces to choose measurements, and keep the bench limits provisional.

<a id="p7"></a>

## How to distinguish drift from ripple

If a voltage changes slowly while the converter switches, a meter can hide both effects. Try separating them by looking at the same signal on two time scales.

![TST9 in Digital relative to TST3. The top panel averages 1 µs per point. The lower panel expands the final 40 µs using 20 ns averages. Both subtract the same reference of −14.90 V.](figures/ti-drift.png)

*TST9 in Digital relative to TST3. The top panel averages 1 µs per point. The lower panel expands the final 40 µs using 20 ns averages. Both subtract the same reference of −14.90 V.*

### What a peak to peak reading includes

Between 1.000 and 1.200 ms, the most positive and most negative readings differ by 32.48 mV. The mean of the second 100 µs is already 16.41 mV more negative than the mean of the first 100 µs. Much of that range therefore comes from the rail returning toward its target. Calling all 32.48 mV switching ripple would overstate the ripple.

### The same timing makes a fairer comparison

The reference runs repeat the same switch times with the earlier models. Across the three profiles the two sets of socket powers differ by at most 0.028 W. Input power differs by 0.54 to 0.65 W. The circuits have different internal losses and store different amounts of energy as they settle. A longer observation would help separate those effects.

> To repeat the comparison, use the [model directory](https://github.com/dbiersach/12v-8-rail-breadboard-power-supply/tree/main/rev5/simulation/ltspice/manufacturer) to prepare the TI libraries. Run ti-digital.cir and ref-digital.cir in LTspice and plot V(tst9,tst3). Compare the same interval on both traces. The three simplified linear regulators cannot predict real ripple rejection on +3.3 V or ±12 V.
