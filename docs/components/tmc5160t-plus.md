# BIGTREETECH TMC5160T Plus (stepper driver)

Source: [BTT user manual v1.00](https://cdn.shopify.com/s/files/1/1619/4791/files/BIGTREETECH_TMC5160T_Plus_User_Manual_96001abd-70ea-471d-a44b-b6df1913fa44.pdf) (pp. 4–6), [BTT wiki](https://global.bttwiki.com/TMC5160TPlus.html) and [BTT V1.0 schematic](https://github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver/blob/master/TMC5160T%20Plus/Hardware/BIGTREETECH%20TMC5160T%20Plus%20V1.0-SCH.pdf).

## Specifications (manual p.4–5)

| Item | Value |
|---|---|
| Chip | TMC5160-TA |
| HVIN | 8–60 V per the manual's spec table and product profile. The wiki's table says 8–56 V; the two disagree, so staying at or below 36 V avoids the question |
| Max current | 10.6 A effective (IRMS), 15 A sine peak; active cooling needed above 3 A |
| Sense resistor | 22 mΩ (`R_SENSE 0.022f`, `AutoLee/config.h:19`) |
| Capacitors | 2 × 560 µF |
| Modes | Standalone, UART, SPI (SPI used here) |
| Size | 58 × 50 × 28 mm without case; 64 × 56 × 32.55 mm with case |
| Mounting holes | 4 mm in from each edge (manual dimension drawing), so about a 50 × 42 mm pattern |

## Connectors (manual p.6)

- **MOTOR terminal:** 1B, 2B, 1A, 2A. Silkscreen reads B1, B2, A1, A2.
- **HVIN terminal:** GND, 8–60V (silkscreen −HVIN+). Same screw-clamp block as MOTOR.
- **Ordinary drive connector (12-pin):** `DIAG1, CFG3 (CS), CFG2 (SCK), CFG1 (SDI), CFG0 (SDO), EN, STEP, DIR, G, VIO, 24V, G`. **1.5 mm pitch**, measured from the manual's dimension drawing (p.5): the housing spans 8.47 mm to 27.98 mm from the board's left edge, so it is 19.51 mm wide. That matches a 12-way JST ZH header; BTT does not name the connector. Confirm with calipers: the outer pin centres are 16.5 mm apart. See [../wiring/logic-harness.md](../wiring/logic-harness.md).
- **CFG pins** have on-board pull-down resistors (manual p.6 pin diagram, "On board pull-down resistor"). In SPI mode that includes CS (CFG3) and SDO (CFG0).
- **EZ driver connector:** a 15-pin FFC for EZ-series boards, unused here.
- **FAN header:** 2-pin, 24 V / GND, "always-on". Fed from the 24V pin (pin 11), **not** HVIN: the schematic wires header J1 straight to the board's `24V` net. Silkscreen `FAN +` is the end nearer the LEDs. The fan plugs in here; see [fan.md](fan.md).
- **Status LEDs:** HV, VIO, 24V.

## Supplied cables and adaptors (not used)

BTT ships the driver "with adapters and wires for both standard drives and EZ drive" (manual p.4):

- **TMC Driver Adaptor** with a **12-pin ↔ 12-pin cable**. The manual (p.7) shows the same 1.5 mm housing on both ends, wired pin to pin: one end in the driver's ordinary drive connector, the other in the adaptor, which plugs into a mainboard's StepStick socket. BTT wiki: "TMC Driver Adaptor only support 24v!"
- **EZ Driver Adaptor** with a cable for the 15-pin FFC connector, for EZ-series boards.
- Cable length about **15 cm** each (third-party packing list; BTT does not state it).

None of these suit the ESP32-C6. The 12-pin cable cannot plug onto 2.54 mm header pins and is too short, so AutoLee uses its own harness: a 12-way 1.5 mm housing with pre-crimped 26 AWG leads ([../wiring/logic-harness.md](../wiring/logic-harness.md#why-not-the-supplied-cable)). Keep the supplied cable as a spare.

## SPI mode selection

Leave the 2×2 **MODE** header with **no caps** for SPI (two caps = UART, one cap = Standalone). Leave the **CFG microstep** header empty as well; in SPI mode those pins carry CS/SCK/SDI/SDO.

## 24 V pin rule

BTT: the voltage on the control-connector 24V pin must not exceed 24 V whatever the motor supply. Feed it from the 24 V rail (J3) only. The README repeats this (`README.md:306`).

## The 24V net on the board (schematic)

Pin 11 goes straight to the board's `24V` net, with no fuse or regulator in series. That net feeds:

| Part | What it does |
|---|---|
| U2 78L12 | Makes 12 V for the TMC5160's `VSA` and `12VOUT` pins. **The chip cannot run without pin 11**, so losing S11 stops the driver and the fan together |
| J1 FAN header | Passes the 24 V on to the fan. D2 (SS2FH10, 2 A Schottky) across it absorbs the fan's switching spikes |
| V2 SMF24A | Surge diode to GND. An SMF24A typically starts conducting at about 26.7 V, so a 24 V rail set well above 24.0 V heats it |
| D4 "24V" LED | Lit means the net, and so the FAN header, has power |

The EZ connector's pins 11–13 are the same net (unused here). HVIN is a separate net (`VM`).

## Operating rules from the manual

- Turn on driver power before logic power (the AutoLee power chain does this naturally).
- Do not plug or unplug the module with power on.
- Reversed polarity on HVIN can burn the driver.
- Klipper users must set `sense_resistor: 0.022`; not relevant here, the firmware sets it.

## Firmware settings that touch this part

Driver is initialised in `AutoLee/AutoLee.ino` (setup): 4 MHz SPI, TOFF 5, TBL 2, 16 microsteps with interpolation, run current 3,500 mA (adjustable 1,000–4,500 mA), StallGuard threshold −1, DIAG1 push-pull stall output.
