# Power conversion: Buck A (36→24 V) and Buck B (24→5 V)

Both are adjustable LM2596-family modules. **Set each one with a multimeter, with nothing on its output, before connecting a load.**

| | Buck A | Buck B |
|---|---|---|
| Module | **LM2596HVS**, 53 V maximum input | LM2596S, 3.2–35 V input |
| Input | 36 V from the driver's HVIN terminals (P5, G3) | 24 V from Buck A (P8, G6) |
| Set to | **24.0 V** (23.5–24.0, never above) | **5.0 V** (4.9–5.1) |
| Feeds | Buck B, the driver's 24V pin (S11) and, through the driver, the fan | ESP32 VBUS (P9, G7) |
| Mounting | 2 × M3×6 into 2 × M3 inserts, [Step 5.4](../wiring/build-order.md#step-54-build-the-24-v-net) | same, above Buck A and [turned round](#buck-b-is-turned-round), [Step 6.5](../wiring/build-order.md#step-65-connect-the-esps-power-last) |

Wire ends are in [cable-schedule.md](../wiring/cable-schedule.md#schedule). IN− and OUT− must be common on each board: check with a continuity test.

## Wiring from under the boards

> **Tried on the test plate only.** Both boards fit the posts there, Buck A with its four wires soldered on. The whole housing, with the lid and the wires beside the boards, is not tried yet. By the CAD, the posts reach under the edge of the IN+ holes, so bend those wires away from the post.

Every wire to Buck A and Buck B comes up from under the board, through its pad's hole, and is soldered on the top side. The rules are in [Step 5.2](../wiring/build-order.md#step-52-set-buck-a-to-240-v).

The harness to the display and the E-stop wires P2 and P3 run behind the boards too, flat on the housing's back wall: the harness beside Buck A's OUT pads, P2 and P3 beside its IN pads. They go in before either board ([Step 3.9](../wiring/build-order.md#step-39-lay-the-wires-behind-the-converters)). There is no lane through the middle: ribs, posts and the chips are in the way.

A board can't be soldered from below once it is screwed down, so all its wires go on first:

| Board | Solder first | Then screw it down |
|---|---|---|
| Buck A | P5, G3 (Step 5.2), P8, G6 (Step 5.4) | Step 5.4 |
| Buck B | P8, G6 (Step 5.4), S11 (Step 6.2), P9, G7 (Step 6.5) | Step 6.5. Until then it lies on an insulating surface, also while it is powered in Steps 5.5 and 5.6 |

S11 joins Buck B IN+ only after Buck A is confirmed at 24.0 V.

### Buck B is turned round

Its two screw holes also fit the posts with the board turned by 180°. Its IN pads then lie at Buck A's OUT end:

- **P8** is a hop of about 6 mm between the two boards. **G6** runs about 40 mm along the boards' edge, beside the harness. No wire crosses under the middle of a board.
- **S11** comes up with the harness, on the same side.
- **P9** and **G7** start at the other end and run along Buck B's top edge to the notch.
- Buck B's printed text is upside down. Go by the names at the pads, not by position.
- By the CAD the lid clears the turned board by about 0.9 mm.

## Buck A: 36 V → 24 V

### Input rating: LM2596HVS, 53 V maximum

Never fit a standard LM2596S here: its module is rated for 35 V. The HVS leaves about 15 V of margin over the PSU's possible 37.8 V, for the ring when the driver's capacitors charge.

If Buck A fails or is set wrong, up to 36 V reaches the driver's 24V pin, which must never exceed 24 V.

## Buck B: 24 V → 5 V (LM2596S module)

- Its inserts need the redesigned driver housing, [`AutoLee-DriverHousing-BuckB.3mf`](../../model/freecad/AutoLee-DriverHousing-BuckB.3mf).
- It covers the driver housing's two M4 screws. Take it off to reach them.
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
