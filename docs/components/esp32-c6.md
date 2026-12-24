# Waveshare ESP32-C6-Touch-LCD-1.47 (controller)

## Header pinout

Positions count from the end silkscreened **6** (top row) and **7** (bottom row).

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Top | GPIO6 | GPIO5 | GPIO4 | GPIO3 | GPIO2 | GPIO1 | RST | RXD | TXD | GND | VBUS |
| Bottom | GPIO7 | GPIO8 | GPIO9 | GPIO12 | GPIO13 | SDA | SCL | 3V3 | GND | GND | VBAT |

## Connections used

| Header position | Connects to |
|---|---|
| Top 1–6, bottom 1–2, bottom 8–10 | Driver harness, housings A, B and C ([logic-harness.md](../wiring/logic-harness.md#esp-end-housings)) |
| Top 11 (VBUS) | 5 V from Buck B OUT+ (P9) |
| Top 10 (GND) | Buck B OUT− (G7) |
| Bottom 3 (GPIO9) and 11 (VBAT) | **Leave empty** |

The display and touch use GPIO 14, 15 and 18–23. GPIO 1 and 2 are shared between the display and the driver.

## Rules

- **Never connect VBAT** to 3V3 or VBUS (Waveshare).
- **Plug in USB only with the machine powered off.** VBUS is the USB 5 V line, so 5 V can flow back into the PC or into Buck B.
- **BOOT-button flashing may fail with housing B plugged in.** The driver pulls GPIO8 low, and the chip needs it high to enter download mode. Unplug housing B if it happens (inferred, not tested). Normal USB flashing doesn't use the button.
- To check the real current draw, use a USB power meter.

Source: [Waveshare docs](https://docs.waveshare.com/ESP32-C6-Touch-LCD-1.47).
