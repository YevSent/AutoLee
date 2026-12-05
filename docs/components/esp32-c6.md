# Waveshare ESP32-C6-Touch-LCD-1.47 (controller)

Source: [Waveshare docs](https://docs.waveshare.com/ESP32-C6-Touch-LCD-1.47).

## Header pinout

- **Top row:** `6 5 4 3 2 1 RST RXD TXD GND VBUS`
- **Bottom row:** `7 8 9 12 13 SDA SCL 3V3 GND GND VBAT`

Positions are counted from the left of these lists, so position 1 is the pin silkscreened **6** (top) or **7** (bottom).

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Top | GPIO6 | GPIO5 | GPIO4 | GPIO3 | GPIO2 | GPIO1 | RST | RXD | TXD | GND | VBUS |
| Bottom | GPIO7 | GPIO8 | GPIO9 | GPIO12 | GPIO13 | SDA | SCL | 3V3 | GND | GND | VBAT |

## Connections used

| Connection | ESP pin | Header position | Dupont housing | Wire |
|---|---|---|---|---|
| 5 V in from Buck B OUT+ | VBUS | top 11 | single | P9 |
| Ground | GND | top 10 | single | G7 |
| TMC DIR / STEP / EN | GPIO6 / GPIO5 / GPIO4 | top 1 / 2 / 3 | A (1×6) | S8 / S7 / S6 |
| TMC SDO / SDI / SCK | GPIO3 / GPIO2 / GPIO1 | top 4 / 5 / 6 | A (1×6) | S5 / S4 / S3 |
| TMC DIAG1 / CS | GPIO7 / GPIO8 | bottom 1 / 2 | B (1×2) | S1 / S2 |
| TMC VIO | 3V3 | bottom 8 | C (1×3) | S10 |
| TMC logic ground | GND | bottom 9 | C (1×3) | S9 |
| TMC ground | GND | bottom 10 | C (1×3) | S12 |

Left empty: bottom 3 (GPIO9, BOOT) and bottom 11 (VBAT). Full table: [../wiring/logic-harness.md](../wiring/logic-harness.md).

## Pins already used on the board (do not reuse)

From `AutoLee/config.h`: LCD DC 15, CS 14, RST 22, backlight 23; touch I²C SDA 18, SCL 19, touch RST 20, INT 21. SPI SCK (1) and MOSI (2) are shared between the display and the TMC.

## Rules

- **VBAT stays unconnected.** Waveshare warns against connecting VBAT to 3V3 or VBUS.
- **Housing C sits on bottom positions 8–10, next to VBAT.** One position off puts a driver ground on 3V3 (shifted left) or on VBAT (shifted right). Mark its position-1 end and check it before power-on.
- **GPIO8 and GPIO9 are boot-mode pins.** GPIO9 (BOOT button) is left free. GPIO8 carries the TMC chip select. The ESP32-C6 needs GPIO8 high to enter download mode when GPIO9 is held low, and the driver's CFG pins have on-board pull-downs ([tmc5160t-plus.md](tmc5160t-plus.md)). So **BOOT-button flashing may fail with housing B plugged in**. This is my inference, not tested; unplug housing B if it happens. Normal USB flashing, where the flashing tool resets the chip into download mode itself, does not need the BOOT button.
- VBUS is the USB 5 V line. Flashing over USB while the machine is powered can push 5 V back into the PC or into Buck B's output. Power the machine off when plugging USB in, or confirm a diode on the 5 V path first (not verified).
- **Current budget at 5 V:** chip Wi-Fi TX peaks at 354 mA at 3.3 V (ESP32-C6 datasheet v1.6, table 5-7), RX about 78 mA, CPU running with radio idle 27–38 mA. With the backlight, touch, IMU and SD slot (assumed 50–100 mA) the worst case is about 0.4–0.5 A, and about 0.1–0.15 A with WiFi off. Measure with a USB power meter to confirm.
- Board uses an ETA6098 charger and ME6217C33M5G 3.3 V regulator per Waveshare; the 3V3 pin feeds the driver's VIO input.
- Dimensions were not confirmed from text sources; use the Waveshare dimension drawing.
