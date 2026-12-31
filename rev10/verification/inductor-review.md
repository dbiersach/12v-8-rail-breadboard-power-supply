# Rev 10 Sunlord 10 µH and 15 µH converter inductors

The REV10 circuit uses the same parts and protection settings as REV8. The electrical results here come from REV8. The saved decks do not include six-layer board parasitics.

Use **MWSA1004S-100MT**, [JLCPCB C408487](https://jlcpcb.com/partdetail/Sunlord-MWSA1004S100MT/C408487), at L1, L4, L9 and L10. Use **MWSA1004S-150MT**, [JLCPCB C151872](https://jlcpcb.com/partdetail/Sunlord-MWSA1004S150MT/C151872), at L2, L3, L8, L11, L12 and L13. Both values use the same land pattern. The damped input choke L7 uses [MWSA1205S-100MT, C408516](https://jlcpcb.com/partdetail/C408516) with a 22 mΩ limit. Keep the three reels separate. The calculated full-load currents leave room for tolerance and heating. Confirm switching losses and temperatures on both assembled prototypes before assigning a continuous rating.

## Package and placement

The [Sunlord MWSA-S data sheet](https://www.sunlordinc.com/uploads/files/20230303/MWSA-S%C2%A0series%C2%A0of%C2%A0SMD%C2%A0Power%C2%A0Inductor.pdf), printed pages 130, 136, 137 and 155, gives the dimensions, DC tests and typical curves. The 1004S and 1005S land drawings both call for 4.1 × 4.1 mm pads, a 5.4 mm inside gap and 9.5 mm center spacing. Both use 2.0 ±0.5 mm by 3.0 ±0.5 mm terminations.

The [KiCad board](../kicad/19v-10rail-rev10.kicad_pcb) uses Inductor_SMD:L_Sunlord_MWSA1004S at all ten converter sites. Each pad has front copper, paste and mask openings. The body measures 11.0 ±0.5 mm along the pad axis, 10.0 ±0.3 mm across it and 3.8 ±0.2 mm high. Its maximum footprint on the board is 11.5 × 10.3 mm, the same envelope as the 1005S. Allow 4.0 mm maximum body height at the converters. Keep the area above L7 and the other parts clear.

The closest unrelated pad is 0.86 mm from the maximum centered body rectangle at L3 near U45 and at L11 near U44. The other four 15 µH sites have at least 1.52 mm. L1 has 1.30 mm to TP9. L4, L9 and L10 have 1.06 mm to U49, U41 and U48 respectively. These are projected body-to-pad gaps from the board coordinates. Check body-to-body clearances, placement tolerances, solder fillets and component fit with the supplier using the [STEP assembly](../19v-10rail-rev10-board.step) and [placement file](../jlcpcb/19v-10rail-rev10-jlcpcb-cpl.csv).

## Current and heat at ten simultaneous 500 mA loads

The [schematic](../19v-10rail-rev10-schematic.pdf) connects each pad 1 to its converter switch node. Pad 2 connects to the positive reservoir on the buck stages and to board GND on the inverting stages. The latter supply their load during the off interval, so the winding carries more than the socket current. See [TI’s inverting topology equations](https://www.ti.com/lit/an/slva469d/slva469d.pdf).

| Rail | Stage | Coil | Nominal RMS | Nominal peak | Nominal winding loss | Stress RMS | Stress peak |
|---|---|---|---:|---:|---:|---:|---:|
| +15 V | U3 | L2 | 0.514 A | 0.696 A | 11.9 mW | 0.580 A | 0.987 A |
| -15 V | U4 | L3 | 0.963 A | 1.465 A | 41.8 mW | 1.136 A | 1.962 A |
| +12 V | U5 | L8 | 0.528 A | 0.788 A | 12.6 mW | 0.607 A | 1.081 A |
| -12 V | U6 | L11 | 0.873 A | 1.315 A | 34.3 mW | 1.021 A | 1.752 A |
| +9 V | U17 | L12 | 0.533 A | 0.813 A | 12.8 mW | 0.610 A | 1.090 A |
| -9 V | U18 | L13 | 0.780 A | 1.150 A | 27.4 mW | 0.893 A | 1.498 A |
| +5 V | U1 | L1 | 0.544 A | 0.867 A | 8.9 mW | 0.641 A | 1.183 A |
| -5 V | U7 | L4 | 0.675 A | 1.029 A | 13.7 mW | 0.779 A | 1.365 A |
| +3.3 V | U2 | L9 | 0.526 A | 0.778 A | 8.3 mW | 0.588 A | 1.018 A |
| -3.3 V | U13 | L10 | 0.632 A | 0.894 A | 12.0 mW | 0.705 A | 1.149 A |

For the six 15 µH converters, the [calculation table](inductor-current.csv) uses 18.67 V at TP3 relative to TP4 from [plugtyp.cir](../simulation/ltspice/plugtyp.cir), the [reservoir targets](channels.csv), 502 mA including a 2 mA local allowance, 15 µH, 500 kHz and 45 mΩ. RMS means root mean square. Winding loss equals RMS current squared times resistance. L3 sets the largest steady demand.

For the four 10 µH parts, the nominal estimate uses the steady 274 to 275 ms averages of the stage currents and raw reservoir voltages from the REV10 plugtyp.cir comparison at 18.66955 V on the bus. The calculation uses 500 kHz and 30 mΩ. L10 includes U13’s divider current. Its stage supplies about 516.94 mA with 500 mA at the socket. L4 has the largest RMS current of these four. At 0.675 A its winding dissipates 0.675² × 0.030 Ω = 13.7 mW.

For L3, duty is 15.110 / (18.67 + 15.110) = 0.447. The average current is 0.502 A / (1 - 0.447) = 0.908 A. The peak-to-peak ripple is 18.67 V × 0.447 / (15 µH × 500 kHz) = 1.11 A. Add half the ripple for peak current. For triangular ripple, RMS current equals the square root of average current squared plus ripple squared divided by 12. For positive stages use duty = output voltage / bus voltage, average current = load current and ripple = (bus voltage - output voltage) × duty / (inductance × frequency).

For the 15 µH converters, the minimum case uses 12 µH at -20% tolerance. The stress columns use a further assumed 20% reduction for bias, or 9.6 µH. Both use 510 mA, 63 mΩ as a hot winding assumption and the lower frequency limits of [440 kHz at U4 and U6](https://www.ti.com/lit/ds/symlink/lm76003.pdf) and [450 kHz at the other four sites](https://www.ti.com/lit/ds/symlink/lmr51420.pdf). For the 10 µH converters the corresponding inductances are 8 and 6.4 µH. Both cases use 42 mΩ at 450 kHz and 510 mA except at L10, where 530 mA includes extra allowance for the divider. Each sweep varies the bus from 16.90 to 20.10 V in 10 mV steps at both ±5% reservoir endpoints. Each column reports its own maximum. This ideal continuous switching calculation excludes startup, current limiting, faults and changes in switching mode.

Sunlord specifies operation up to 125 °C including self-heating. For the 15 µH parts the DC tests at 20 °C list 5.6 A at a 20 °C rise and 6.5 A typical at a 40 °C rise. The inductance-drop points are 5.6 A at about 20% and 7.0 A typical at about 30%. The stress RMS and peak currents reach 20% and 35% of the respective 5.6 A points. The six 15 µH windings together dissipate about 141 mW nominally and 265 mW when summing the individual stress maxima. L3 accounts for at most 82 mW in that calculation.

For the 10 µH converter parts, Sunlord lists 6.9 A at a 20 °C rise and 7.8 A typical at a 40 °C rise. The inductance-drop points are 6.8 A at about 20% and 8.5 A typical at about 30%. L4 reaches 0.779 A RMS and 1.365 A peak in the stress calculation. The four windings together dissipate about 42.8 mW nominally, or 78.2 mW when summing the four stress maxima. DC tests do not bound magnetic core losses, AC winding losses, heating from nearby switches or the board temperature.

## Power balance and qualification

The [Rev 10 LTspice runs](../simulation/ltspice/README.md) include 30 mΩ in the input-power terms for U1, U7, U2 and U13 and 45 mΩ for the six other converters. With 19 V at J1, [plugtyp.cir](../simulation/ltspice/plugtyp.cir) predicts 47.60359 W at the jack and 43.864 W at the sockets. A comparison with 28 mΩ at the four 10 µH converter sites gives 47.60094 W. The modeled difference is 2.65 mW. The separate winding estimate includes triangular ripple and gives 2.85 mW. Both estimates describe the same change. The [extra-loss case](input-margin.md) leaves about 117 mA of steady current margin at U12.

Use the [bench guide](../output/pdf/Rev10-Bench-Test-Guide.pdf) stop and discharge rules on page 1. The supplier checks all ten converter positions and L7 against the three reel IDs on page 2. During advanced qualification, use the approved limits and isolated instrumentation on pages 4 and 7. Install sensors with all sources disconnected and discharge verified. Keep the component fitted. Check startup and the gradual load sequence before the simultaneous load test on page 13. Record winding current peaks and ripple with an approved nonintrusive fixture if available. Record individual temperatures on page 21 in still air at 30 °C. Include uncertainty and the difference between surface and internal temperature. Stop before any approved limit, on runaway heating, false trips or loss of regulation. The 60 °C board switches cannot establish the temperature inside a winding.
