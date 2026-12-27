# Rev5 breadboard power supply · Market comparison

19 December 2026 · Commercial products, published designs and open hardware

**I found a DIY design with the exact seven output voltages. I could not verify an assembled product that supplies all seven simultaneously from one 12 V DC adapter in a comparable breadboard format.** The strongest practical competition is a cheaper combination of modules for buyers who need only one bipolar pair alongside digital power. For a buyer who needs both ±12 V and ±15 V at once, Rev5 avoids a real selection and wiring problem.

## What counts as a match

I used the [Rev5 design guide](../output/pdf/Theory-of-Operation.md) as the baseline. An exact commercial match would be an available assembled unit powered from one 12 V DC supply, with all seven voltages independently accessible at the same time, a common return and connections suitable for jumper leads. A switch selecting one of several voltages counts as one output. A product family with different voltage options counts only the rails supplied by one version.

| Rev5 characteristic | Benchmark |
|---|---|
| Source and format | One isolated 12 V, 3 A center-positive adapter. Board 105 × 77 mm. Female jumper sockets, six ground contacts. |
| Seven outputs | +3.3 V, +5 V, −5 V, +12 V, −12 V, +15 V and −15 V. Ground is the eighth named connection. |
| Initial individual test ceilings | 250 mA at +3.3 V, 500 mA each at ±5 V, 100 mA each at ±12 V and 500 mA each at ±15 V. |
| Simultaneous loading | Provisional 20 W total ceiling. The individual ceilings add up to **23.225 W**. Each of +5/+3.3, +15/+12 and −15/−12 also shares a 1 A budget. |
| Other points to compare | Voltage at the load, ripple, startup, heat, polarity protection, reverse-current blocking on +5 V, fault response and ease of connecting circuits. |

**Performance remains unverified on physical Rev5 boards.** The numbers above are commissioning targets. Counting rails establishes capability only. No comparable set of measured simultaneous-load regulation, ripple, transients, thermal limits and fault data was available across the candidates. I did not infer a missing protection feature from a brief product page.

## Closest published and open designs

| Design | Coverage and evidence | Practical difference |
|---|---|---|
| [Shed Lab, Multi Rail Power Supply, 2021](https://shedlabcouk.wordpress.com/2021/11/23/multi-rail-lab-power-supply-project-part-1/) | **7 of 7** in the stated design. Transformer-fed linear stages, shared ground, relay switching and a published schematic. The fuse table assigns 315 mA per 15 V rail, 500 mA per 12 V rail, 630 mA on −5 V and 630 mA shared by +5 V and +3.3 V. | Two enclosures and multiple transformers. Fuse values are not tested continuous ratings. The article repeatedly identifies +5 V, despite a +5.5 V entry in its fuse table. No assembled retail listing or explicit open-hardware license verified. |
| [OSHWHub TPS5430 multi-output board](https://oshwhub.com/eda_grnajpsfg/powerboard) | **7 of 7 plus −3.3 V and ±6.5 V.** Four switchers and cascaded linear regulators, with 20 output connections. The designer recommends up to 0.5 A on an individual linear stage and up to 1 A on a negative switching stage. | Particularly close hardware precedent. The author specifies an input ceiling of 20 V. I could not verify +15 V regulation from 12 V. The [TPS5430](https://www.ti.com/product/TPS5430) is a buck converter, so a conventional positive buck stage needs more than 15 V in. No assembled offer, license terms or simultaneous-load rating verified. |
| [FiDeNet, Hackster, 2023](https://www.hackster.io/FiDeNet/multiple-output-power-supply-2a8769) | **6 of 7 fixed** with ±5, ±12 and ±15 V plus two adjustable RK6006 channels. The article displays an Apache-2.0 license. | An adjustable channel could cover +3.3 V if configured appropriately. Transformer-based bench build. Author describes the auxiliary outputs as low power. |
| [Analog Devices MAXREFDES1316](https://www.analog.com/media/en/reference-design-documentation/reference-designs/maxrefdes1316.pdf) | USB-powered breadboard reference design with a +5 V feed and three adjustable outputs, −1.8 to −11 V, +0.6 to +5 V and +5 to +20 V. | A genuinely mixed-signal breadboard design. Its negative output cannot reach −12 or −15 V. |
| [Adafruit TPS65131 board files](https://github.com/adafruit/Adafruit-TPS65131-Split-Power-Supply-PCB) and [GitHub Flyback SMPS](https://github.com/petyrrollsgh/Flyback_SMPS) | Adafruit publishes a Creative Commons Attribution/Share-Alike design for a split supply. The second repository provides KiCad files for +3.3, +5 and ±12 V from 24 V DC. | Useful design references. Neither delivers all seven rails. Publicly readable files and permission to commercially reuse them are distinct questions. |

For the Shed Lab and OSHWHub projects the search index exposed the detailed project text, but direct page retrieval failed during this review. Treat them as documented design precedents. I did not download and audit their schematics or independently test their published claims.

## Closest commercial alternatives

Displayed prices are snapshots in the seller’s currency. They exclude possible shipping, tax and accessories. They apply to different kinds of products, including complete lab instruments and kits.

| Seller and product | What one unit supplies | Why it matters |
|---|---|---|
| [Digilent Analog Discovery Studio Max](https://digilent.com/shop/adsmax/) · $2,100 | Fixed ±15 V at 500 mA each, +5 V at 2 A, +3.3 V at 310 mA and two adjustable supplies reaching ±15 V at 500 mA each. | **6 of 7** if the adjustable channels are set to ±12 V. No remaining channel for −5 V. Includes many other instruments. Uses a 19 V adapter. |
| [Digilent Analog Discovery Studio](https://digilent.com/shop/analog-discovery-studio/) | Fixed ±12 V at 200 mA per rail, +5 and +3.3 V at 1 A each. Programmable positive and negative outputs to ±5 V. | Can cover five distinct Rev5 voltages. Both ±15 V outputs are missing. |
| [Sunhayato SRX-42PS](https://shop.sunhayato.co.jp/products/srx-42ps) · ¥26,290 | Powered breadboard with +5 V and a switch choosing ±12 V at 350 mA or ±15 V at 300 mA. The specification qualifies maximum current when other voltages are unused. | The switch specification resolves ambiguous introductory wording. Both high-voltage pairs are unavailable together. |
| [OpenSourceSDRLab linear multi-output module](https://opensourcesdrlab.com/products/opensourcesdrlab-linear-dc-stabilized-power-module-25v-33v-%C2%B1-5v-%C2%B1-12v-%C2%B1-15v-%C2%B1-18v-output) · $34 displayed | Advertises +2.5/+3.3 V and ±5 V with separate ±12, ±15 or ±18 V order options. Claims ripple below 2 mV peak-to-peak. | Closest low-cost listing by advertised rail mix. No evidence for both high-voltage pairs on one version. Verify the exact version, required source and load before buying. The listing gives insufficient ripple test conditions for a comparison. |
| [RSR PAD-234 trainer kit](https://www.elexp.com/products/01pad234kdigital-analog-trainer-kit) and [Elenco XK-550K manual](https://www.elenco.com/wp-content/uploads/2017/10/XK-550K_REV-G_web-2.pdf#page=5) | Fixed +5 V and ±12 V plus positive and negative adjustable supplies. | Can cover five requested voltages when set for ±15 V. Larger training systems with additional equipment. |
| [4ms Row Power 25](https://4mscompany.com/rowpow25.php) | 25 W Eurorack supply from 15–20 V DC. Recommended currents of 1 A on +12, 0.5 A on −12 and 0.8 A on +5 V. | Comparable overall power class. Stronger ±12 V capability, three outputs, specialized connectors. |
| [Frequency Central FC Power](https://frequencycentral.co.uk/product/fc-power/) · £60 assembled | Approximately 500 mA at ±12 V and optional +5 V at 100 mA. A different build gives ±15 V. | Requires 12 V **AC**. A 12 V DC wall adapter will not operate it correctly. |
| [PMD Way multi-rail breadboard supply](https://pmdway.com/products/multi-rail-solderless-breadboard-power-supply) · $14.73 | USB-C input, +5 V at 500 mA, −5 V at 10 mA, +3.3 and +1.8 V at 300 mA each. | Real breadboard competitor for digital and low-current negative bias. Its −5 V rating is 1/50 of Rev5’s individual −5 V test target. |

## Maker catalog check

| Vendor | Relevant offering |
|---|---|
| Adafruit | [Adjustable kit #184](https://www.adafruit.com/product/184) at $14.95 selects +3.3, +5 or an adjustable positive voltage. [TPS65131 #6280](https://www.adafruit.com/product/6280) at $6.95 gives one adjustable positive and one negative rail, approximately 6–15 V magnitude. Adafruit quotes 150 mA each at ±12 V with a 4.5 V input. |
| SparkFun | [Power Supply Stick](https://www.sparkfun.com/sparkfun-breadboard-power-supply-stick-5v-3-3v.html) at $9.95 lists 6–12 V DC input and 800 mA operating current. Its [kit](https://www.sparkfun.com/sparkfun-breadboard-power-supply-5v-3-3v.html) is $12.50. Both select 3.3 or 5 V. |
| DFRobot and Seeed Studio | [DFRobot](https://www.dfrobot.com/product-488.html/) lists a $4.55, 500 mA selectable positive supply. [Seeed’s v1.1](https://wiki.seeedstudio.com/5V-3.3V_Breadboard_Power_Supply_v1.1/) likewise targets +3.3 or +5 V. |
| Velleman / Whadda | [WPM424 at Jameco](https://www.jameco.com/z/WPM424-Velleman-Velleman-2-Channel-3-3V-and-5V-Power-Module-for-Breadboards-by-Whadda_2354743.html) lists $7.95 for fixed +5 V and a second output selectable between +3.3 and +5 V. |
| Pololu and CanaKit | [Pololu inverter](https://www.pololu.com/product/2839) produces a low-current negative copy of a 1.8–5.3 V input. [CanaKit](https://www.canakit.com/1-5-24v-300ma-regulated-power-supply-kit-ck277-uk277.html) lists a $24.95 assembled 300 mA selectable positive supply. |

## Commercial judgment

**The case for Rev5 is convenience across several kinds of experiments.** An analog designer working with ±15 V op-amps, a ±12 V subsystem and a microcontroller can use one adapter and one common ground without reconfiguring converters. A retrocomputing user can also access −5 V. The Shed Lab project shows that the voltage selection already has an independent precedent.

A user needing only +3.3, +5 and one light-duty analog pair could consider the $7.95 Whadda board and $6.95 Adafruit converter, **$14.90 in modules**. They would need to verify source capacity and thermal limits, wire the boards and set the voltages. Two Adafruit converters plus that logic supply total $21.85 before powering and wiring, still without a dedicated −5 V output. These sums illustrate what a hobbyist may compare at checkout. They do not establish a tested substitute.

The original $363 quote worked out to $72.60 per assembled Rev4 board. Rev5 needs its own quote. A five-board prototype cost cannot establish a retail price or demand. Before ordering volume, establish which customers actually use both high-voltage pairs at once and how often they need −5 V.

**The most valuable evidence for a product page would be one repeatable seven-rail test.** The [first-power checklist](first-power-up.md) proposes 15.06 W with every rail loaded. Publish per-rail voltage at the jumper ends, 20 MHz bandwidth ripple, startup and recovery captures, measured input power, enclosure temperature after thermal equilibrium and the +5 V reverse-feed result. Distinguish tested simultaneous ratings from individual limits. Until then, avoid claims of first-to-market status, guaranteed 20 W output, lower noise or superior protection.

Search scope included manufacturer catalogs, electronics trainers, synth supplies, public GitHub and hardware projects, English and Chinese queries, and indexed marketplace results. Some marketplaces and project pages restricted retrieval. Unindexed and custom products could also exist.
