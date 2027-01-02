# Rev 10 final design review

Keep the 185 × 115 mm layout, the 16 XSD188-541 heatsinks on 27 mm centers and all four SW2 settings. The recommendation adds no parts or assembly cost. Hold release for student use pending supplier qualification.

## J6 remains vulnerable to external power

In [the J6 monitor study](ltspice/j6_flyback/monitor/README.md), the peak current through U23 input protection reaches 19.76 mA with Rev 10 off and a reversed 5 V source connected through 1 Ω. The [TI INA214 data sheet](https://www.ti.com/lit/ds/symlink/ina210.pdf) allows 5 mA for a voltage excursion outside the stated range. The fitted winding case reaches 4.87 mA at 27 °C. Available models cannot establish whether the parts survive.

Adding two 130 Ω resistors and changing R203 to 56 mΩ reduces the modeled reversal peak to 1.67 mA. The cost penalty in parts is about 1.2 cents per board, excluding installation. The change leaves only 2.22 mV above the provisional +3.135 V minimum during a high-resistance load step. Another 5 mΩ puts the minimum slightly below that limit. The same approach leaves U24 exposed when its local ground rises above its supply and reference. The flyback diodes do not isolate J6 from external power.

## The 100 mA position helps with light capacitive loads

In [the startup study](ltspice/startup/range100/README.md), ten 10 µF loads drawing 20 mA per rail produce five modeled threshold crossings at 50 mA and none at 100 mA. The separate U4 switching model crosses at 12 µF and 20 mA with reduced internal capacitance and precharge. At 22 µF even a capacitor alone can trigger a request. Keep the lower settings for circuits that require them. Consider 100 mA only for loads that can tolerate the higher fault current. The model does not predict a guaranteed trip-free startup or a maximum fault current.

## Sensor relocation offers little benefit

In [the thermal placement study](thermal/sensor_sites/README.md), changing the sampling positions raises the hottest sensor estimate from 36.32 to 37.34 °C with ten 500 mA loads in 25 °C open air. The hottest front surface reaches 49.13 °C. A localized 0.5 W increase at U4 with the modeled guard and 30 °C ambient puts the front peak at 72.76 °C while the relocated sensors reach only 48.97 °C. Keep the current sites. A 60 °C switch setting cannot establish an accessible surface temperature limit.

## Qualification before student use

The records cover 119 J6 and 52 startup LTspice cases, plus 38 steady thermal solutions using simulated losses. Several J6 cases use input clamps alone after full-model convergence problems. No physical measurements establish fault survival, contact temperature or a continuous rating.

A supplier test engineer needs to qualify J6 fault behavior, verify startup and actual latch response with representative loads, and measure accessible temperatures with the finished guard and heatsinks installed. The [Rev 10 bench guide](../output/pdf/Rev10-Bench-Test-Guide.pdf) defines prerequisites and stop conditions. External-source fault work requires a separate controlled procedure. No supplier acceptance, testing commitment or release approval is implied.
