# Logic harness: ESP32-C6 ↔ TMC5160T Plus

Twelve pre-crimped 26 AWG leads, 300 mm, from a 12-way 1.5 mm housing at the driver. Eleven end in female Dupont housings A, B and C at the ESP. S11 is trimmed and soldered to Buck B's IN+ pad.

Driver positions count from the DIAG1 end. ESP positions count from the end silkscreened **6** (top row) and **7** (bottom row).

```mermaid
flowchart LR
  subgraph TMC["TMC5160T Plus · ordinary drive connector"]
    direction TB
    T1["1 · DIAG1"]
    T2["2 · CFG3 = CS"]
    T3["3 · CFG2 = SCK"]
    T4["4 · CFG1 = SDI"]
    T5["5 · CFG0 = SDO"]
    T6["6 · EN"]
    T7["7 · STEP"]
    T8["8 · DIR"]
    T9["9 · G"]
    T10["10 · VIO"]
    T11["11 · 24V"]
    T12["12 · G"]
  end
  subgraph ESPH["ESP32-C6 headers"]
    direction TB
    E7["GPIO7 · bottom pos 1 · B"]
    E8["GPIO8 · bottom pos 2 · B"]
    E1["GPIO1 · top pos 6 · A"]
    E2["GPIO2 · top pos 5 · A"]
    E3["GPIO3 · top pos 4 · A"]
    E4["GPIO4 · top pos 3 · A"]
    E5["GPIO5 · top pos 2 · A"]
    E6["GPIO6 · top pos 1 · A"]
    EG["GND · bottom pos 9 · C"]
    E33["3V3 · bottom pos 8 · C"]
  end
  BIP(("Buck B IN+ pad<br/>+24 V"))
  EG2(("GND · bottom pos 10 · C"))

  T1 ---|"S1 brown"| E7
  T2 ---|"S2 dark green"| E8
  T3 ---|"S3 magenta"| E1
  T4 ---|"S4 blue"| E2
  T5 ---|"S5 cyan"| E3
  T6 ---|"S6 light green"| E4
  T7 ---|"S7 orange"| E5
  T8 ---|"S8 purple"| E6
  T9 ---|"S9 black"| EG
  T10 ---|"S10 yellow"| E33
  T11 ---|"S11 red"| BIP
  T12 ---|"S12 black"| EG2

  linkStyle 0 stroke:#8b4513,stroke-width:3px
  linkStyle 1 stroke:#2d6a2d,stroke-width:3px
  linkStyle 2 stroke:#d63af9,stroke-width:3px
  linkStyle 3 stroke:#1e5bff,stroke-width:3px
  linkStyle 4 stroke:#00bcd4,stroke-width:3px
  linkStyle 5 stroke:#7ed957,stroke-width:3px
  linkStyle 6 stroke:#ff8c00,stroke-width:3px
  linkStyle 7 stroke:#6a1b9a,stroke-width:3px
  linkStyle 8,11 stroke:#000,stroke-width:3px
  linkStyle 9 stroke:#f5d300,stroke-width:3px
  linkStyle 10 stroke:#d62828,stroke-width:3px
```

## Pin table

| ID | Driver pin | Function | ESP pin | Header position | Housing | Color | Firmware |
|---|---|---|---|---|---|---|---|
| S1 | 1 · DIAG1 | StallGuard output | GPIO7 | bottom 1 | B | brown | `TMC_DIAG_PIN` |
| S2 | 2 · CFG3 = CS | SPI chip select | GPIO8 | bottom 2 | B | dark green | `TMC_CS` |
| S3 | 3 · CFG2 = SCK | SPI clock | GPIO1 | top 6 | A | magenta | `SPI_SCK` |
| S4 | 4 · CFG1 = SDI | SPI data in (MOSI) | GPIO2 | top 5 | A | blue | `SPI_MOSI` |
| S5 | 5 · CFG0 = SDO | SPI data out (MISO) | GPIO3 | top 4 | A | cyan | `SPI_MISO` |
| S6 | 6 · EN | Enable, active low | GPIO4 | top 3 | A | light green | `ENABLE_PIN` |
| S7 | 7 · STEP | Step pulse | GPIO5 | top 2 | A | orange | `STEP_PIN` |
| S8 | 8 · DIR | Direction | GPIO6 | top 1 | A | purple | `DIR_PIN` |
| S9 | 9 · G | Logic ground | GND | bottom 9 | C | black | — |
| S10 | 10 · VIO | Logic voltage | 3V3 | bottom 8 | C | yellow | — |
| S11 | 11 · 24V | Driver 24 V supply and fan | **never the ESP:** Buck B IN+ pad | — | solder | red | — |
| S12 | 12 · G | Ground | GND | bottom 10 | C | black | — |

- **No SPI crossover:** SDI is the driver's input (ESP MOSI), SDO its output (ESP MISO).
- If your lead set repeats colors, label each lead with its S-number at both ends.
- Pins are set in `AutoLee/config.h`.

## ESP-end housings

| Housing | Size | ESP positions | ESP pins, in order | Wires, in order |
|---|---|---|---|---|
| **A** | 1×6 | top 1–6 | GPIO6, 5, 4, 3, 2, 1 | S8, S7, S6, S5, S4, S3 |
| **B** | 1×2 | bottom 1–2 | GPIO7, GPIO8 | S1, S2 |
| **C** | 1×3 | bottom 8–10 | 3V3, GND, GND | S10, S9, S12 |

- Housing A takes driver pins 3–8 in **reverse** order.
- **Mark the position-1 end of every housing.** Housing C one position off is a short: shifted left it puts ground on 3V3, shifted right on VBAT.
- Leave bottom 3 (GPIO9) and bottom 11 (VBAT) empty.

## Parts

Not in the [BOM](../../BOM.md)'s tables:

| Qty | Part | Notes |
|---|---|---|
| 1 + spare | 12-way 1.5 mm-pitch housing | JST **ZHR-12** or a compatible "ZH1.5" |
| 12 + spares | Pre-crimped single-ended 1.5 mm leads, 26 AWG, 300 mm | JST SZH-002T-P0.5 contacts or compatible. Hand-crimping these needs a special crimper |

The Dupont housings and contacts come from BOM item 11.

**Check the pitch with calipers before you buy.** 1.5 mm is measured from BTT's drawing; BTT doesn't name the connector. The outer pin centres are **16.5 mm** apart at 1.5 mm pitch (22 mm at 2.0 mm).

## Why not the supplied cable

The driver's 12-pin cable has the same 1.5 mm housing on both ends, for BTT's own adaptor. It doesn't fit the ESP's 2.54 mm pins, and it is only about 15 cm long.

## Before first power-on

With everything unpowered and the harness plugged in at both ends:

1. Beep each driver position through to its ESP pin.
2. Neighbouring positions are not shorted, at either end. Only the two grounds in housing C (positions 2 and 3) beep.
3. 3V3 to GND is not a short (housing C).
4. S11 reaches only the Buck B IN+ pad.
5. Bottom positions 3 and 11 are empty.

The firmware does not test the SPI link at boot, so a **successful calibration** is the first full test of the harness ([Step 7.3](build-order.md#step-73-first-calibration)).

## Routing

From the driver housing through the notch at the top of the backplane, then along the groove in Frame-Top's top face to the display. The groove is about 8 mm wide and 5.6 mm deep, and the motor mount closes it, so fit housings A, B and C only after the leads are through.

Keep the harness **≤ 300 mm**: the SPI bus runs at 4 MHz and is shared with the display. Bundle S2–S5 with the S9 ground wire, keep it away from the motor leads, and tie it down close to the driver, where the housing holds by friction only.
