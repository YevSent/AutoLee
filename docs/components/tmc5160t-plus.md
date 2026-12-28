# BIGTREETECH TMC5160T Plus (stepper driver)

## Specifications

| Item | Value |
|---|---|
| Motor supply (HVIN) | 8–60 V in the manual, 8–56 V in the wiki. 36 V is inside both |
| Max current | 10.6 A RMS; active cooling above 3 A |
| Sense resistor | 22 mΩ (`R_SENSE` in `AutoLee/config.h`) |
| Size | 58 × 50 × 28 mm without case |
| Mounting holes | 4 mm in from each edge, about 50 × 42 mm |

## Connectors

- **HVIN terminal:** GND, 8–60V. Reversed polarity can destroy the driver.
- **MOTOR terminal:** 1B, 2B, 1A, 2A (silkscreen B1, B2, A1, A2).
- **12-pin connector:** `DIAG1, CFG3 (CS), CFG2 (SCK), CFG1 (SDI), CFG0 (SDO), EN, STEP, DIR, G, VIO, 24V, G`. Pins on the board, JST ZH type, 1.5 mm pitch: it takes the **female** plug ([parts](../wiring/logic-harness.md#parts)). DIAG1 is at the board's corner, the last G next to the flat ribbon-cable socket.
- **FAN header:** 24 V and GND, always on; see [fan.md](fan.md).
- **LEDs:** HV, VIO, 24V.
- The CFG pins have on-board pull-down resistors.

## SPI mode selection

Leave the 2×2 **MODE** header empty (one cap = Standalone, two = UART). Leave the **CFG microstep** header empty too: in SPI mode its pins carry CS, SCK, SDI and SDO.

## 24 V pin rule

The 24V pin (pin 11) must **never exceed 24 V**, whatever the motor supply. Feed it from Buck A only. In the harness its wire, S11, is **green**; the red one is DIAG1 ([colors](../wiring/logic-harness.md#pin-table)).

It powers the driver chip as well as the FAN header, with no fuse or regulator in between. Losing S11 therefore stops the driver and the fan together. A surge diode on the board starts conducting at about 26.7 V, so a rail set too high heats it.

## Operating rules

- Never plug or unplug the driver or motor with power on.
- Driver power comes up before logic power. AutoLee's power chain does this by itself.

The driver's settings are in `setup()` in `AutoLee/AutoLee.ino`.

## Sources

- [BTT user manual v1.00](https://cdn.shopify.com/s/files/1/1619/4791/files/BIGTREETECH_TMC5160T_Plus_User_Manual_96001abd-70ea-471d-a44b-b6df1913fa44.pdf), pp. 4–7
- [BTT wiki](https://global.bttwiki.com/TMC5160TPlus.html)
- [BTT V1.0 schematic](https://github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver/blob/master/TMC5160T%20Plus/Hardware/BIGTREETECH%20TMC5160T%20Plus%20V1.0-SCH.pdf)
