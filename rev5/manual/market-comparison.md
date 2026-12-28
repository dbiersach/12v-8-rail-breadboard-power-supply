# Market comparison for the Rev 5 breadboard power supply

19 December 2026 · Commercial products, published designs and open hardware

The Shed Lab design provides the same seven voltages as Rev 5. It uses multiple transformers and two enclosures. Among the assembled products I could verify, none offered all seven voltages at once from one 12 V DC adapter in a similar breadboard format. If your circuit needs only one pair of positive and negative supplies alongside the digital outputs, two inexpensive modules may cover those voltages.

## Criteria for comparing supplies

I compared each unit with the [Rev 5 design](Theory-of-Operation.md). To match it, an assembled product would need to run from one 12 V DC adapter and provide all seven voltages simultaneously, with a common return and sockets for jumper leads. I counted a selectable output once and considered each version of a product separately.

| Rev 5 feature | Design specification |
|---|---|
| Input and connections | One isolated 12 V, 3 A adapter with a positive center contact feeds a 105 × 77 mm board with female sockets and six ground contacts. |
| Outputs | The seven voltages are +3.3 V, +5 V, −5 V, +12 V, −12 V, +15 V and −15 V. Ground counts as the eighth rail. |
| Initial individual test ceilings | 250 mA at +3.3 V, 500 mA each at ±5 V, 100 mA each at ±12 V and 500 mA each at ±15 V. |
| Simultaneous loads | The individual limits add up to 23.225 W, above the provisional total limit of 20 W. Each pair (+5/+3.3, +15/+12 and −15/−12) must also draw less than 1 A in total magnitude. |
| Other considerations | Voltage at the load, ripple, startup, heating, polarity protection, reverse current protection on +5 V, fault response and ease of connection |

The Rev 5 values are targets for initial testing. I found no comparable set of measurements for regulation under simultaneous loads, ripple, transients, thermal limits and fault response across these designs. A short product description may also omit protection features that the circuit includes.

## Published designs

| Design | Available voltages and current limits | Practical differences |
|---|---|---|
| [Shed Lab, Multi Rail Power Supply, 2021](https://shedlabcouk.wordpress.com/2021/11/23/multi-rail-lab-power-supply-project-part-1/) | The design includes all seven voltages, a common ground, linear regulators, transformers, relays and a schematic. The fuse table lists 315 mA per 15 V output, 500 mA per 12 V output, 630 mA on −5 V and 630 mA shared by +5 V and +3.3 V. | The two enclosures house several transformers. Fuse values cannot establish continuous output ratings. The article refers to +5 V, but the fuse table says +5.5 V. I could not verify an assembled retail version or a hardware license. |
| [OSHWHub TPS5430 board](https://oshwhub.com/eda_grnajpsfg/powerboard) | Four switching converters and additional linear regulators supply the seven voltages plus −3.3 V and ±6.5 V through 20 connections. The designer recommends up to 0.5 A per linear stage and 1 A per negative switching stage. | The author sets a 20 V input limit. I could not confirm +15 V regulation from 12 V. A conventional positive buck stage using the [TPS5430](https://www.ti.com/product/TPS5430) needs more than 15 V at its input. I found no verified assembled version, license terms or rating for simultaneous loads. |
| [FiDeNet, Hackster, 2023](https://www.hackster.io/FiDeNet/multiple-output-power-supply-2a8769) | Six fixed voltages (±5 V, ±12 V and ±15 V) and two adjustable RK6006 channels. The article displays an Apache-2.0 license. | One adjustable channel could supply +3.3 V. This bench design uses transformers, and the author describes the auxiliary outputs as suitable for small loads. |
| [Analog Devices MAXREFDES1316](https://www.analog.com/media/en/reference-design-documentation/reference-designs/maxrefdes1316.pdf) | USB provides +5 V and powers three adjustable outputs covering −1.8 to −11 V, +0.6 to +5 V and +5 to +20 V. | The negative supply stops at −11 V, short of both −12 V and −15 V. |
| [Adafruit TPS65131 board files](https://github.com/adafruit/Adafruit-TPS65131-Split-Power-Supply-PCB) and [GitHub Flyback SMPS](https://github.com/petyrrollsgh/Flyback_SMPS) | Adafruit publishes a split supply under a Creative Commons Attribution/Share-Alike license. The second project provides KiCad files for +3.3 V, +5 V and ±12 V from 24 V DC. | Both designs cover only some of the seven voltages. Check the license for each design before considering commercial use. |

I could read the indexed project descriptions for Shed Lab and OSHWHub, but the original pages did not load. I could not inspect their schematics or independently verify their performance.

## Commercial alternatives

Prices reflect the listings on 19 December 2026 in each seller’s currency. Shipping, tax and accessories may cost extra. The listings include kits, modules and complete lab instruments, so the prices cover different amounts of equipment and assembly.

| Seller and product | Outputs | Comparison with Rev 5 |
|---|---|---|
| [Digilent Analog Discovery Studio Max](https://digilent.com/shop/adsmax/) · $2,100 | Fixed ±15 V at 500 mA each, +5 V at 2 A and +3.3 V at 310 mA. Two adjustable supplies reach ±15 V at 500 mA each. | Setting the adjustable channels to ±12 V covers six voltages but leaves no channel for −5 V. This instrument includes other lab functions and uses a 19 V adapter. |
| [Digilent Analog Discovery Studio](https://digilent.com/shop/analog-discovery-studio/) | Fixed ±12 V at 200 mA per output, +5 V and +3.3 V at 1 A each, plus programmable positive and negative supplies reaching ±5 V. | It covers five Rev 5 voltages and lacks both ±15 V outputs. |
| [Sunhayato SRX-42PS](https://shop.sunhayato.co.jp/products/srx-42ps) · ¥26,290 | The breadboard supplies +5 V and either ±12 V at 350 mA or ±15 V at 300 mA. The specified maximum current assumes the other voltages are unused. | The switch selects one pair at a time. |
| [OpenSourceSDRLab linear module](https://opensourcesdrlab.com/products/opensourcesdrlab-linear-dc-stabilized-power-module-25v-33v-%C2%B1-5v-%C2%B1-12v-%C2%B1-15v-%C2%B1-18v-output) · $34 | The seller lists +2.5/+3.3 V and ±5 V with a choice of ±12 V, ±15 V or ±18 V when ordering. The advertised ripple is below 2 mV peak to peak. | The listing does not show a version with both ±12 V and ±15 V or give enough test conditions to compare ripple. The supplier would need to confirm the version, source and load. |
| [RSR PAD-234 trainer kit](https://www.elexp.com/products/01pad234kdigital-analog-trainer-kit) and [Elenco XK-550K manual](https://www.elenco.com/wp-content/uploads/2017/10/XK-550K_REV-G_web-2.pdf#page=5) | Both trainers offer fixed +5 V and ±12 V and adjustable positive and negative outputs. | Setting the adjustable outputs to ±15 V covers five voltages. Both systems include additional training equipment. |
| [4ms Row Power 25](https://4mscompany.com/rowpow25.php) | The 25 W Eurorack supply runs from 15 to 20 V DC. Recommended currents are 1 A on +12 V, 0.5 A on −12 V and 0.8 A on +5 V. | It offers more current on ±12 V than the initial Rev 5 limits, with three outputs and specialized connectors. |
| [Frequency Central FC Power](https://frequencycentral.co.uk/product/fc-power/) · £60 assembled | One version supplies about 500 mA at ±12 V with optional +5 V at 100 mA. Another provides ±15 V. | It requires 12 V AC. The Rev 5 DC adapter is unsuitable. |
| [PMD Way breadboard supply](https://pmdway.com/products/multi-rail-solderless-breadboard-power-supply) · $14.73 | USB-C powers +5 V at 500 mA, −5 V at 10 mA and +3.3 V and +1.8 V at 300 mA each. | Its −5 V rating is one fiftieth of the Rev 5 test target, so it suits circuits that need only a small negative bias current. |

## Breadboard modules and kits

| Vendor | Relevant offering |
|---|---|
| Adafruit | The [Adjustable kit #184](https://www.adafruit.com/product/184) at $14.95 selects +3.3 V, +5 V or an adjustable positive voltage. The [TPS65131 #6280](https://www.adafruit.com/product/6280) at $6.95 provides positive and negative outputs adjustable from about 6 to 15 V in magnitude. Adafruit quotes 150 mA each at ±12 V with a 4.5 V input. |
| SparkFun | The [Power Supply Stick](https://www.sparkfun.com/sparkfun-breadboard-power-supply-stick-5v-3-3v.html) at $9.95 accepts 6 to 12 V DC and lists 800 mA operating current. Its [kit](https://www.sparkfun.com/sparkfun-breadboard-power-supply-5v-3-3v.html) costs $12.50. Both offer a choice of 3.3 V or 5 V. |
| DFRobot and Seeed Studio | [DFRobot](https://www.dfrobot.com/product-488.html/) lists a selectable positive supply at $4.55 rated for 500 mA. [Seeed’s v1.1](https://wiki.seeedstudio.com/5V-3.3V_Breadboard_Power_Supply_v1.1/) offers a choice of +3.3 V or +5 V. |
| Velleman / Whadda | [WPM424 at Jameco](https://www.jameco.com/z/WPM424-Velleman-Velleman-2-Channel-3-3V-and-5V-Power-Module-for-Breadboards-by-Whadda_2354743.html) costs $7.95 and supplies fixed +5 V alongside a second output that switches between +3.3 V and +5 V. |
| Pololu and CanaKit | The [Pololu inverter](https://www.pololu.com/product/2839) produces a negative copy of a 1.8 to 5.3 V input for small loads. [CanaKit](https://www.canakit.com/1-5-24v-300ma-regulated-power-supply-kit-ck277-uk277.html) lists an assembled 300 mA supply with a selectable positive output for $24.95. |

## Cost and suitability for a teaching lab

A circuit with ±15 V amplifiers, a ±12 V subsystem and a microcontroller can use Rev 5 without changing supply settings between stages. The −5 V output also suits some older computer circuits. Shed Lab uses the same combination of voltages.

For a circuit that needs +3.3 V, +5 V and one lightly loaded analog pair, the Whadda board and Adafruit converter cost $7.95 + $6.95 = $14.90. A second converter brings the total to $21.85 and still leaves out −5 V. Those sums cover modules alone. A supplier would need to provide a suitable source, wire and configure the boards and verify output and temperature limits before delivery.

The Rev 4 quote of $363 for five assembled boards came to $72.60 each. Rev 5 requires its own quote. The prototype price tells us little about retail demand. A useful question for potential buyers is how often their circuits need ±12 V and ±15 V together, or a separate −5 V output.

The [initial test record](../verification/supplier-test-record.md) describes a 15.06 W load across all seven outputs. To compare supplies under that load, the supplier would need to report the voltage at each jumper end, ripple at 20 MHz bandwidth, startup and recovery traces, input power, enclosure temperature at equilibrium and reverse current on +5 V. Until those measurements exist, the individual test limits cannot support claims of continuous 20 W output, lower noise or better protection.

I searched manufacturer catalogs, training systems, synthesizer supplies, GitHub, public hardware projects and indexed marketplace listings in English and Chinese. Some sites restricted access. The search cannot rule out custom designs or products that search engines missed.
