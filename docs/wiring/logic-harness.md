# Logic harness: ESP32-C6 ↔ TMC5160T Plus

12 wires leave the driver's "ordinary drive connector": 11 go to the ESP32-C6 headers and one (S11, 24V) goes to the +24 V rail. Pin assignments match `AutoLee/config.h:14-25`; moving a wire to another GPIO means editing that file and reflashing.

The harness is built new, not from the cable that comes with the driver (see [Why not the supplied cable](#why-not-the-supplied-cable)):

- **Driver end:** one **12-way 1.5 mm-pitch housing** (JST ZHR-12 or a compatible "ZH1.5" housing) holding 12 **pre-crimped single-ended 26 AWG leads**, 300 mm long.
- **ESP end:** female Dupont contacts in **three grouped housings, A, B and C** (see [ESP-end housings](#esp-end-housings)).
- **S11** is trimmed and soldered to the Buck B IN+ pad.

Driver positions are counted from the DIAG1 end, as printed on the driver board. ESP header positions are counted from the end whose silkscreen reads **6** (top row) and **7** (bottom row). Edge colours match the wire colours in the wiring diagram.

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

| ID | TMC pin (pos.) | Function | Far end | ESP header pos. | Dupont housing | Color | Wire | Driver end | Far-end terminal | Firmware |
|---|---|---|---|---|---|---|---|---|---|---|
| S1 | DIAG1 (1) | StallGuard diag output | ESP GPIO7 | bottom 1 | B | brown | 26 AWG pre-crimped lead | 1.5 mm housing pos. 1 | female Dupont | `TMC_DIAG_PIN` |
| S2 | CFG3 = CS (2) | SPI chip select | ESP GPIO8 | bottom 2 | B | dark green | 26 AWG pre-crimped lead | 1.5 mm housing pos. 2 | female Dupont | `TMC_CS` |
| S3 | CFG2 = SCK (3) | SPI clock | ESP GPIO1 | top 6 | A | magenta | 26 AWG pre-crimped lead | 1.5 mm housing pos. 3 | female Dupont | `SPI_SCK` |
| S4 | CFG1 = SDI (4) | SPI data in (MOSI) | ESP GPIO2 | top 5 | A | blue | 26 AWG pre-crimped lead | 1.5 mm housing pos. 4 | female Dupont | `SPI_MOSI` |
| S5 | CFG0 = SDO (5) | SPI data out (MISO) | ESP GPIO3 | top 4 | A | cyan | 26 AWG pre-crimped lead | 1.5 mm housing pos. 5 | female Dupont | `SPI_MISO` |
| S6 | EN (6) | Enable, active low | ESP GPIO4 | top 3 | A | light green | 26 AWG pre-crimped lead | 1.5 mm housing pos. 6 | female Dupont | `ENABLE_PIN` |
| S7 | STEP (7) | Step pulse | ESP GPIO5 | top 2 | A | orange | 26 AWG pre-crimped lead | 1.5 mm housing pos. 7 | female Dupont | `STEP_PIN` |
| S8 | DIR (8) | Direction | ESP GPIO6 | top 1 | A | purple | 26 AWG pre-crimped lead | 1.5 mm housing pos. 8 | female Dupont | `DIR_PIN` |
| S9 | G (9) | Logic ground | ESP GND | bottom 9 | C | black | 26 AWG pre-crimped lead | 1.5 mm housing pos. 9 | female Dupont | — |
| S10 | VIO (10) | Logic voltage reference | ESP 3V3 | bottom 8 | C | yellow | 26 AWG pre-crimped lead | 1.5 mm housing pos. 10 | female Dupont | — |
| S11 | 24V (11) | Driver 24 V supply; also feeds the FAN header (fan) | Buck B IN+ pad (+24 V net) | — (**never the ESP**) | — | red | 26 AWG pre-crimped lead | 1.5 mm housing pos. 11 | solder to pad | — |
| S12 | G (12) | Ground | ESP GND | bottom 10 | C | black | 26 AWG pre-crimped lead | 1.5 mm housing pos. 12 | female Dupont | — |

- **No SPI crossover.** The driver labels are from the driver's side: SDI is its input (ESP MOSI), SDO its output (ESP MISO).
- **No level shifting.** VIO = 3.3 V from the ESP, so the driver's logic, DIAG1 included, runs at 3.3 V.
- **Colors** follow the wiring diagram where your lead set offers them. Pre-crimped sets often come in a few colors only; then label each lead with its S-number at both ends.

## ESP-end housings

The ESP header pins fall into three groups, so the 11 Dupont contacts go into three housings instead of 11 singles:

| Housing | Size | ESP header positions | ESP pins (in position order) | Driver pins (in the same order) | Wires |
|---|---|---|---|---|---|
| **A** | 1×6 | top row 1–6 | GPIO6, GPIO5, GPIO4, GPIO3, GPIO2, GPIO1 | 8, 7, 6, 5, 4, 3 | S8, S7, S6, S5, S4, S3 |
| **B** | 1×2 | bottom row 1–2 | GPIO7, GPIO8 | 1, 2 | S1, S2 |
| **C** | 1×3 | bottom row 8–10 | 3V3, GND, GND | 10, 9, 12 | S10, S9, S12 |

- Housing A takes driver pins 3–8 in **reverse** order.
- **Leave bottom position 3 (GPIO9, the BOOT pin) and bottom position 11 (VBAT) empty.** Waveshare warns against connecting VBAT.
- Top positions 10 and 11 (GND, VBUS) take G7 and P9 from Buck B as single contacts ([power-tree.md](power-tree.md)).
- **Mark the position-1 end of every housing** (paint dot or tape). Housing C one position off is a short: shifted left it puts driver G on 3V3, shifted right it puts G on VBAT ([../risks.md](../risks.md)).
- Housing B can be unplugged on its own for BOOT-button flashing; see the GPIO8 note in [../components/esp32-c6.md](../components/esp32-c6.md).

## Why not the supplied cable

The cable that comes with the TMC5160T Plus is **not used**; keep it as a spare.

- BTT's manual (p.7) shows it as a **12-pin ↔ 12-pin cable with the same 1.5 mm housing on both ends**, wired pin to pin. It joins the driver to BTT's **TMC Driver Adaptor**, which plugs into a mainboard's StepStick socket.
- Its length is about **15 cm** ([../components/tmc5160t-plus.md](../components/tmc5160t-plus.md)), against the 300 mm leads this harness uses ([cable-schedule.md](cable-schedule.md)).
- A 1.5 mm housing cannot go onto the ESP's 2.54 mm header pins, and the 12 signals land on scattered pins in two rows, plus one converter pad.
- 1.5 mm crimp contacts only take 26–28 AWG (or 28–32 AWG), so 24 AWG wire cannot be used at the driver end.

The **1.5 mm pitch is measured from BTT's dimension drawing** (manual p.5: the housing spans 8.47 mm to 27.98 mm from the board edge, so it is 19.51 mm wide, which matches a 12-way JST ZH header). BTT does not name the connector. Confirm with calipers before buying: across 12 pins the outer pin centres are **16.5 mm** apart at 1.5 mm pitch (22 mm at 2.0 mm, 27.9 mm at 2.54 mm).

## Wire gauge

All twelve wires are **26 AWG**, set by the 1.5 mm crimp contacts at the driver end (JST SZH-002T-P0.5: 26–28 AWG, contact rated 1 A). The signal lines carry milliamps and S9/S10 only a few mA. S11 carries the driver's 24V control-pin supply plus the fan, which the driver's FAN header takes from the same pin: about 0.25 A worst case (fan about 0.05–0.15 A, driver at most about 0.1 A). That is about 4× inside the 1 A contact rating, and about 5 mV drop over 150 mm of 26 AWG. The return goes through the driver's ground, mostly back via HVIN GND and G3.

Female Dupont contacts accept 26 AWG, but the crimper's smallest die must grip it. [BOM](../../BOM.md#wiring-supplies) item 11's tool is listed as 0.25–1.5 mm², and 26 AWG is about 0.13 mm². Test-crimp one spare lead and tug it before doing the harness ([terminations.md](terminations.md)).

## Parts

None of these are in the [BOM](../../BOM.md):

| Qty | Part | Notes |
|---|---|---|
| 1 | 12-way 1.5 mm-pitch housing | JST **ZHR-12** or a compatible "ZH1.5" housing. Buy two in case one cracks |
| 12 (+ spares) | Pre-crimped single-ended 1.5 mm leads, 26 AWG, 300 mm | Contacts already crimped (JST SZH-002T-P0.5 or compatible). Hand-crimping 1.5 mm contacts needs a fine-pitch crimper that is not in the BOM |
| 1 each | 2.54 mm Dupont housings: 1×6, 1×2, 1×3 | From the README Dupont kit (item 11) |
| 11 | Female Dupont contacts | From the README Dupont kit |

## Before first power-on

With everything unpowered and the harness plugged in at both ends:

1. Beep each driver connector position through to its ESP pin, per the pin table.
2. Check that no two neighbouring positions are shorted, at either end.
3. Check that 3V3 to GND is not a short (housing C).
4. Check that S11 reaches only the Buck B IN+ pad and nothing on the ESP.
5. Check that bottom positions 3 (GPIO9) and 11 (VBAT) are empty.

The firmware does not test the SPI link at boot (`AutoLee/AutoLee.ino:546-571`), so a miswire fails silently. If SPI writes don't arrive, the driver stays in its power-on state with the output stage off and the motor never holds. If only SDO/MISO is broken, StallGuard readings stay flat and calibration cannot find the stops. A **successful calibration** is the end-to-end test of the whole harness; keep a hand on the E-stop the first time ([build-order.md, Step 7.3](build-order.md#step-73-first-calibration)).

## Notes

- **SPI mode needs no jumper caps** on the driver. The 2×2 MODE header stays empty (two caps = UART, one cap = Standalone). Leave the CFG microstep header empty too: in SPI mode CFG0–CFG3 carry the bus lines, so a cap would short one (my inference from the shared pins, not stated in the manual).
- The SPI bus runs at 4 MHz (`AutoLee/AutoLee.ino:547`) and SCK/MOSI are shared with the on-board LCD (`AutoLee/AutoLee.ino:507`). A noisy harness can disturb both the display and StallGuard readings.
- DIAG1 is configured as a push-pull stall output but stall detection is polled over SPI; the pin is reserved for a future interrupt implementation (`AutoLee/AutoLee.ino:562-566`).
- Keep the harness **≤ 300 mm**, bundle S3/S4/S5/S2 with the S9 ground wire, and route it away from the motor leads.
- The 1.5 mm housing holds by friction only. Tie the harness down close to the driver so vibration and cable pull don't walk it out of the connector.
