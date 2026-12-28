# Logic harness: ESP32-C6 ↔ TMC5160T Plus

A female ZH 1.5 mm 12-pin plug with 26 AWG leads, cut to 370 mm, or 420 mm with the 300 mm screw ([Length](#length)). Eleven end in female Dupont housings A, B and C at the ESP. S11 is trimmed and soldered to Buck B's IN+ pad.

Driver positions count from DIAG1, at the board's corner by the microstep header; position 12 is next to the flat ribbon-cable socket. ESP positions count from the end silkscreened **6** (top row) and **7** (bottom row).

> [!IMPORTANT]
> **Red is not +24 V in the harness drawn here.** Red is S1 (DIAG1), a signal wire for the ESP. The 24 V wire is **S11, green**, next to the black end wire. S6 is green too and goes to the ESP: swapping them puts 24 V on the ESP and destroys it. Mark S11 with red tape at both ends. Bought cables come in other color orders: go by position and check each wire with a multimeter.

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

  T1 ---|"S1 red ≈ 370–420 mm"| E7
  T2 ---|"S2 black ≈ 370–420 mm"| E8
  T3 ---|"S3 yellow ≈ 370–420 mm"| E1
  T4 ---|"S4 blue ≈ 370–420 mm"| E2
  T5 ---|"S5 white ≈ 370–420 mm"| E3
  T6 ---|"S6 green ≈ 370–420 mm"| E4
  T7 ---|"S7 black ≈ 370–420 mm"| E5
  T8 ---|"S8 yellow ≈ 370–420 mm"| E6
  T9 ---|"S9 blue ≈ 370–420 mm"| EG
  T10 ---|"S10 white ≈ 370–420 mm"| E33
  T11 ---|"S11 green ≈ 170 mm"| BIP
  T12 ---|"S12 black ≈ 370–420 mm"| EG2

  linkStyle 0 stroke:#d62828,stroke-width:3px
  linkStyle 1,6,11 stroke:#000,stroke-width:3px
  linkStyle 2,7 stroke:#f5d300,stroke-width:3px
  linkStyle 3,8 stroke:#1e40af,stroke-width:3px
  linkStyle 4,9 stroke:#b8bcc0,stroke-width:3px
  linkStyle 5,10 stroke:#0f8a6d,stroke-width:3px
```

## Pin table

| ID | Driver pin | Function | ESP pin | Header position | Housing | Color | Firmware |
|---|---|---|---|---|---|---|---|
| S1 | 1 · DIAG1 | StallGuard output | GPIO7 | bottom 1 | B | red | `TMC_DIAG_PIN` |
| S2 | 2 · CFG3 = CS | SPI chip select | GPIO8 | bottom 2 | B | black | `TMC_CS` |
| S3 | 3 · CFG2 = SCK | SPI clock | GPIO1 | top 6 | A | yellow | `SPI_SCK` |
| S4 | 4 · CFG1 = SDI | SPI data in (MOSI) | GPIO2 | top 5 | A | blue | `SPI_MOSI` |
| S5 | 5 · CFG0 = SDO | SPI data out (MISO) | GPIO3 | top 4 | A | white | `SPI_MISO` |
| S6 | 6 · EN | Enable, active low | GPIO4 | top 3 | A | green | `ENABLE_PIN` |
| S7 | 7 · STEP | Step pulse | GPIO5 | top 2 | A | black | `STEP_PIN` |
| S8 | 8 · DIR | Direction | GPIO6 | top 1 | A | yellow | `DIR_PIN` |
| S9 | 9 · G | Logic ground | GND | bottom 9 | C | blue | — |
| S10 | 10 · VIO | Logic voltage | 3V3 | bottom 8 | C | white | — |
| S11 | 11 · 24V | Driver 24 V supply and fan | **never the ESP:** Buck B IN+ pad | — | solder | **green** (mark it with red tape) | — |
| S12 | 12 · G | Ground | GND | bottom 10 | C | black | — |

- **No SPI crossover:** SDI is the driver's input (ESP MOSI), SDO its output (ESP MISO).
- The colors are those of one ready-made harness, and five of the six repeat. Another harness can differ, so go by position: count from DIAG1, label each wire with its S-number at both ends, and check each one with a multimeter.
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

The driver's connector has the pins, so the harness needs the **female** ZH 1.5 mm 12-pin plug (confirmed on the real board): BOM item 12c, one plus a spare.

| Part | Specs |
|---|---|
| Plug | JST **ZHR-12** housing with SZH-002T-P0.5 contacts, or compatible. Hand-crimping these needs a special crimper, so buy it with its leads fitted |
| Leads | 26 AWG, at least 370 mm (420 mm with the 300 mm screw), the other end loose. Shorter ones have to be [extended](#length) |

- **Male/female pairs:** ZH 1.5 mm cable sets can come as pairs. The male half doesn't fit the driver.
- **Don't go by wire color on bought cables.** Pin 1 (DIAG1) is at the board's corner, pin 12 (G) is next to the flat ribbon-cable socket. Check each wire with a multimeter.
- **Gauge:** check the print on the wires. 28 AWG is sold too, and is thinner than the Dupont contacts are meant for (24–26 AWG).

The Dupont housings and contacts come from BOM item 11.

## Why not the supplied cable

The driver's 12-pin cable has the same 1.5 mm plug on both ends, for BTT's own adaptor. It doesn't fit the ESP's 2.54 mm pins, and it is only about 15 cm long.

## Before first power-on

With everything unpowered:

1. Driver end only: S9 and S12 beep to the HVIN **GND** screw, S1 is silent. If S1 beeps, the wires were counted from the wrong end.

Then, with the harness plugged in at both ends:

1. Beep each driver position, at the back of the plug where the wires go in, through to its ESP pin.
2. Neighbouring positions are not shorted, at either end. Only the two grounds in housing C (positions 2 and 3) beep.
3. 3V3 to GND is not a short (housing C).
4. S11 reaches only the Buck B IN+ pad.
5. Bottom positions 3 and 11 are empty.

The firmware does not test the SPI link at boot, so a **successful calibration** is the first full test of the harness ([Step 7.3](build-order.md#step-73-first-calibration)).

## Routing

From the 12-pin connector over the driver's front, up the driver housing's back wall in the strip beside the converters' OUT pads, through the notch at the top of the backplane, then along the groove in Frame-Top's top face to the display.

- **Lay it before the converters are screwed down** ([Step 3.9](build-order.md#step-39-lay-the-wires-behind-the-converters)). Plug it in after Buck A is confirmed at 24.0 V ([Step 6.2](build-order.md#step-62-plug-in-the-harness-and-connect-s11)).
- The groove is about 8 mm wide and 5.6 mm deep, and the motor mount closes it, so fit housings A, B and C only after the leads are through.
- Lay S9 (ground) right beside S2–S5 all the way: once the boards are in, you can't bundle them. Keep the harness away from the motor leads, and tie it down close to the driver, where the plug holds by friction only.

### Length

| Screw | Longest lead by the CAD, without slack | Cut |
|---|---|---|
| 250 mm | about 330 mm | **370 mm** |
| 300 mm | about 380 mm | **420 mm** |

**A ready-made 300 mm harness is too short with either screw.** Not measured on a built machine: check with a string ([Step 3.7](build-order.md#step-37-route-and-measure-the-cable-paths)).

To extend it, solder 26 AWG wire to every lead except S11, with heat-shrink over each joint. Stagger the joints and keep them within 80 mm of the plug, so that none ends up behind a converter or in the groove.

Don't make it longer than you need: the SPI bus runs at 4 MHz and is shared with the display. SPI at this length is not tested. If errors follow, change `setSPISpeed(4000000)` to `2000000` in `AutoLee/AutoLee.ino`.
