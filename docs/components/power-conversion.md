# Power conversion: Buck A (36→24 V) and Buck B (24→5 V)

Both are adjustable LM2596-family modules. **Set each one with a multimeter, with nothing on its output, before connecting a load.**

| | Buck A | Buck B |
|---|---|---|
| Module | **LM2596HVS**, 53 V maximum input | LM2596S, 3.2–35 V input |
| Input | 36 V from the driver's HVIN terminals (P5, G3) | 24 V from Buck A (P8, G6) |
| Set to | **24.0 V** (23.5–24.0, never above) | **5.0 V** (4.9–5.1) |
| Feeds | Buck B, the driver's 24V pin (S11) and, through the driver, the fan | ESP32 VBUS (P9, G7) |
| Mounting | 2 × M3×8 into 2 × M3 inserts | same, directly above Buck A |

Wire ends are in [cable-schedule.md](../wiring/cable-schedule.md#schedule). IN− and OUT− must be common on each board: check with a continuity test.

## Buck A: 36 V → 24 V

### Input rating: LM2596HVS, 53 V maximum

Never fit a standard LM2596S here: its module is rated for 35 V. The HVS leaves about 15 V of margin over the PSU's possible 37.8 V, for the ring when the driver's capacitors charge.

If Buck A fails or is set wrong, up to 36 V reaches the driver's 24V pin, which must never exceed 24 V.

## Buck B: 24 V → 5 V (LM2596S module)

- Its inserts need the redesigned driver housing, [`AutoLee-DriverHousing-BuckB.FCStd`](../../model/freecad/AutoLee-DriverHousing-BuckB.FCStd).
- It partly covers the access holes for the backplane's upper M4 screws. Take it off to reach them.
- Keep it away from the motor leads.
- Treat it as having no reverse-polarity protection.

**Load:** only the ESP board, about 0.4–0.5 A worst case with WiFi transmitting and 0.1–0.15 A with WiFi off (chip figures from the datasheet, the rest estimated). Use a converter rated 1 A or more.

## Alternatives considered for Buck B

| Module | Input | Output | Verdict |
|---|---|---|---|
| Pololu #5267 (original design) | 5.05–72 V | 0.5–1.5 A | works, but doesn't fit the housing's screw holes |
| Traco TSR 1-2450 | 6.5–36 V | 1 A | works |
| Pololu D36V28F5 | 5.3–50 V | 3.2 A | works, more than needed |
| RECOM R-78HB5.0-0.5/W | 9–72 V | 0.5 A | at the edge of the ESP's worst case |
| Pololu D24V10F5 | 5.1–36 V | 1 A | no: Pololu warns of spikes above 36 V |
| Mini560 5V | 7–20 V | up to 5 A | no: input too low for 24 V |

## Sources

- [TI LM2596 datasheet](https://www.ti.com/lit/ds/symlink/lm2596.pdf)
- [ESP32-C6 datasheet v1.6](https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf), table 5-7
- [RECOM R-78HB/W](https://recom-power.com/pdf/Innoline/R-78HB-0.5_W.pdf), [Traco TSR 1](https://tracopower.com/tsr1-datasheet)
- Pololu [#5267](https://www.pololu.com/product/5267), [D36V28F5](https://www.pololu.com/product/3782), [D24V10F5](https://www.pololu.com/product/2831)
- Mini560: seller's spec sheet
