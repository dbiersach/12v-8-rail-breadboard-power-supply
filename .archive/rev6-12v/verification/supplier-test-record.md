# Rev 6 supplier inspection and test record

**Status at issue is NOT RUN.** The supplier’s test engineer completes a separate record for each board. Attach the actual readings and trace files. Record PASS, FAIL or NOT RUN for each item. An open item requires engineering review.

Board ID ________   Assembly lot ________   Date ________   Engineer ________

Design commit ________   Tester ID ________   Adapter and cable ________

Instruments, calibration dates and uncertainty ___________________________________

## Before the supplier applies power

Use the [assembly requirements](../README.md) and [bench procedure](../manual/Theory-of-Operation.md#p45). Keep the adapter deenergized and unplugged for wiring. Disconnect all other sources including USB. Verify less than 0.5 V in magnitude across TP1 and TP2, C64, TP3 and TP4, and each output relative to TP4 before moving wiring, clips or masks. Wait for the load bank to cool. Never short a capacitor or defeat protective earth.

| Inspection | Result and evidence |
| --- | --- |
| R56 SR1206JR-7T1R5L, [pulse curve](../simulation/ltspice/README.md#r56-pulse-rating), energy, bounce, repetition and temperature margin | |
| J1 contact limits, D2 clamp and U12 transient limits | |
| Fitted part numbers, any approved substitutions and assembly preview rotations | |
| Stack, filled and capped thermal vias, plated slots, open mounting holes and bare board test | |
| Solder inspection, X-ray of hidden joints, no paste on unpopulated sites | |
| U11 and U12 pin 1, D2 bidirectional type, D15 cathode, electrolytic and LED polarity | |
| Mechanical support, insulated standoffs, case clearance, plug depth and SW1 travel | |
| J1 polarity, L5 winding continuity and no bypass across the two returns | |
| [Test cable](../README.md#rev-b-test-cable) disconnected, all nine J2 pins mapped to thirteen tester contacts, no unintended shorts, guide and strain relief fitted | |
| J2.4 to all four P3 contacts, P2.4 sense tap, separate J2.7 reference and all eleven branch resistances | |
| J2 ground leads and contacts under asymmetric load, voltage drop and temperature rise | |
| Guard and mask fit, ON direction and blocked switches for every profile | |

## Startup and shutdown

Use the [first start sequence](../manual/Theory-of-Operation.md#p48). Use isolated differential probes for floating nodes. Stop on any incorrect polarity, missing return, unexpected limiting, oscillation, retries, abnormal heat, odor or smoke. No live plug insertion, live mains work, powered rewiring or forced shorts.

| Reading | Cold | Warm | Trace or observation |
| --- | --- | --- | --- |
| SW1 off, TP1 relative to TP2 and residual C64 voltage | | | |
| J1 current peak, duration and TP1 maximum | | | |
| C64 rise time, TP3 minimum as U4 starts, U12 limit duration | | | |
| U4 and U7 pin 3 relative to each local return | | | |
| All seven signed rail startup times, excursions and shutdown order | | | |
| Reverse feed, protection and recovery under separately approved fixture procedure | | | |
| Discharge time to below 0.5 V in magnitude at every specified point | | | |

## Loads, ripple and temperatures

Attach the [individual branch readings](../manual/Theory-of-Operation.md#p50), [profile data](../manual/Theory-of-Operation.md#p51), [scope traces](../manual/Theory-of-Operation.md#p53) and [temperature log](../manual/Theory-of-Operation.md#p56). Use a verified mask and never apply all eleven loads. Keep DC input below 30 W and output below 20 W with measurement margin. Observe every [individual and shared current limit](../manual/Theory-of-Operation.md#p5).

| Setup | J1 W | J2 W | TP6 minimum V | C38.2 maximum V | TST10 minus TST3 mV | Hottest part and °C | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Open, idle | | | | | | | |
| Open, Base | | | | | | | |
| Open, Analog | | | | | | | |
| Open, Digital | | | | | | | |
| Enclosed, idle | | | | | | | |
| Enclosed, Base | | | | | | | |
| Enclosed, Analog | | | | | | | |
| Enclosed, Digital | | | | | | | |

Stop if heating accelerates, a supply component reaches 80 °C or a connector or accessible surface reaches 50 °C. Apply lower limits first. Include the underside, lid, feet, guard, contacts, adapter and ambient temperature. Record the case orientation and location of each sensor.

Open issues, failed tests and exclusions ___________________________________

Supplier disposition and authorized signature _______________________________
