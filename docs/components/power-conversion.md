# Power conversion: Buck A (36→24 V) and Buck B (24→5 V)

Both stages use adjustable LM2596-family buck modules with a trim pot: an **LM2596HVS** for Buck A and an **LM2596S** for Buck B ("LM2596 Power Converter Step Down Module DC to DC Buck Converter 3.2V-35V to DC1.25V-30V Voltage Regulator Power Supply Module LM2596S"). Each one must be set with a multimeter before anything is connected to its output.

| Stage | Input | Output | Module | Verdict |
|---|---|---|---|---|
| **Buck A** (36→24 V) | 36 V from the PSU | 24.0 V → rail J3 | LM2596HVS (53 V max in) | ✓ OK |
| **Buck B** (24→5 V) | 24 V from J3 | 5.0 V → ESP32 VBUS | LM2596S (35 V max in) | ✓ OK |

Chip facts, from the [TI LM2596 datasheet](https://www.ti.com/lit/ds/symlink/lm2596.pdf): adjustable output from 1.2 V, up to 3 A, 150 kHz switching, **operating input up to 40 V, absolute maximum 45 V** for the standard part. The LM2596S module's listing is stricter: **3.2–35 V in, 1.25–30 V out**, most likely because of the module's own input capacitor. The LM2596HVS uses the high-voltage (60 V-class) chip; its module is rated **53 V maximum input**.

---

## Buck A: 36 V → 24 V

Feeds the 24 V rail (J3): Buck B input and the TMC 24V pin (S11), which also feeds the fan through the driver's FAN header.

| Pad | Connects to | Wire |
|---|---|---|
| IN+ | HVIN 8–60V terminal (twin ferrule shared with P3) | P5 |
| IN− | HVIN GND terminal (twin ferrule shared with G1) | G3 |
| OUT+ | the +24 V point: Buck B IN+ (P8) | P8 |
| OUT− | Buck B IN− (G6); common with IN− on the board | G6 |

The fan used to solder to OUT+/OUT− (P7/G5); it now plugs into the driver's FAN header. Those pads take it back only in the [fan.md](fan.md) fallback.

All wires are soldered to the pads (a solder-pad module takes none of the three terminal types); at most two wires per pad. See [../wiring/terminations.md](../wiring/terminations.md).

(Pad names are the usual ones on this board type; confirm against the silkscreen.)

### Input rating: LM2596HVS, 53 V maximum

- **Margin:** the PSU is 36 V nominal and may read up to about 37.8 V ([power-entry.md](power-entry.md#parts)). At 37.8 V the module is about 15 V under its 53 V maximum. That covers the ring from the driver's two 560 µF capacitors charging and from an XT60 plug-in.
- **Not the LM2596S:** the standard LM2596S module (3.2–35 V in) is out of rating at 36 V and is used only for Buck B.
- **If it fails:** a failed buck can pass up to 36 V to J3, which feeds the TMC 24V pin (BTT: must never exceed 24 V).

Before connecting anything: measure the PSU's real no-load output with a multimeter, then set Buck A to **24.0 V with no load** (`README.md:304`).

Mounting: 2 × M3×8 screws into 2 × M3 heat inserts (README 36 V fasteners table).

---

## Buck B: 24 V → 5 V (LM2596S module)

Why it works: 24 V is well inside the listing's 3.2–35 V, 5 V is inside the 1.25–30 V output range, and the 3 A rating far exceeds the load.

| Pad | Connects to | Wire |
|---|---|---|
| IN+ | Buck A OUT+ (P8), plus the driver's 24V pin (S11, which also feeds the fan via the driver's FAN header) | P8, S11 |
| IN− | Buck A OUT− | G6 |
| OUT+ | ESP32 VBUS (top row), female Dupont at the ESP end | P9 |
| OUT− | ESP GND (top row), female Dupont at the ESP end; common with IN− on the board | G7 |

**Set it to 5.0 V first.** Power Buck B from J3 with **nothing on OUT+/OUT−**, measure with a multimeter, and trim to 5.0 V before the ESP is connected. A mis-set adjustable board puts the wrong voltage on a 5 V board.

Other notes:
- **No enable pad.** Not needed; it is always on.
- **Mounting.** On the housing's back plate directly above Buck A, the same way round: 2 × M3×8 screws into 2 × M3 heat inserts (BOM 36 V fasteners table). The 3MF's housing has no bosses for these; the redesigned housing [`AutoLee-DriverHousing-BuckB.FCStd`](../../model/freecad/AutoLee-DriverHousing-BuckB.FCStd) adds them. Buck B sits partly in front of the access holes for the backplane's upper M4 screws; take it off to reach them. Keep it away from the motor leads.
- **Noise.** LM2596-class chips switch at about 150 kHz and can be noisier than newer parts. The ESP board's 3.3 V regulator follows, so it is unlikely to matter; not measured.
- **Reverse polarity** protection: not stated for this module. Treat as none.

### Current budget

Only the ESP32-C6 board is on the 5 V rail (the fan and driver 24V pin are on the 24 V rail; the driver's VIO draws a few mA from the ESP's 3V3 pin). From the [ESP32-C6 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf) (v1.6, table 5-7), chip at 3.3 V: Wi-Fi TX up to **354 mA peak** (802.11b, 100 % duty), RX about 78 mA, CPU running with radio idle 27–38 mA. Adding the backlight, touch, IMU and SD slot (my estimate, about 50–100 mA) gives about **0.4–0.5 A worst case**, about 0.1–0.15 A with WiFi off (the default). Minimum useful rating is 0.5 A; **1 A or more is the right size**.

---

## Alternatives considered for Buck B

| Module | Input | Output | Notes |
|---|---|---|---|
| Mini560 5V (seller sheet) | 7–20 V | up to 5 A | ✗ 24 V rail exceeds it |
| RECOM R-78HB5.0-0.5/W | 9–72 V | 0.5 A | works, but at the edge of the ESP's worst case; short-circuit protection, 10 mA minimum load, 7805-style wired SIP3 |
| Traco TSR 1-2450 | 6.5–36 V | 1 A | OK at 24 V; spec from a datasheet mirror, PDF not opened |
| Pololu #5267 (original design) | 5.05–72 V | 0.5–1.5 A | best margin; small |
| Pololu D36V28F5 | 5.3–50 V | 3.2 A | overkill, US$31.95 |
| Pololu D24V10F5 | 5.1–36 V | 1 A | not recommended: Pololu says spikes above 36 V can occur from 20 V in |

The chosen option is the LM2596S already owned.

## Sources

- [TI LM2596 datasheet](https://www.ti.com/lit/ds/symlink/lm2596.pdf)
- [ESP32-C6 Series Datasheet v1.6](https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf)
- [RECOM R-78HB/W datasheet](https://recom-power.com/pdf/Innoline/R-78HB-0.5_W.pdf)
- [Traco TSR 1 datasheet](https://tracopower.com/tsr1-datasheet)
- [Pololu #5267](https://www.pololu.com/product/5267), [D36V28F5](https://www.pololu.com/product/3782), [D24V10F5](https://www.pololu.com/product/2831)
