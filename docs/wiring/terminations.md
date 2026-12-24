# Terminations: which terminal goes where

The terminal on each wire end is in [cable-schedule.md](cable-schedule.md#schedule).

| Wire ends on | Terminal | BOM item |
|---|---|---|
| Screw clamp (driver MOTOR, HVIN) | **Ferrule**; a **twin ferrule** where two wires share the terminal | 12 |
| Screw head (switch, E-stop, PSU) | **Insulated fork** | 12b |
| Blade tab (C14 inlet, some switches) | **Fully insulated female spade** | 12b |
| 2.54 mm header pin (ESP32) | **Female Dupont** | 11 |
| Solder cup or pad (XT60, converters) | **Solder**, with strain relief | — |
| Driver's 12-pin connector | **12-way 1.5 mm housing** with pre-crimped leads ([logic-harness.md](logic-harness.md#parts)) | not in BOM |
| Driver's FAN header | The fan's own plug | — |

## Nets J1, J2, J3

These are net names, not connectors. The wires meet at terminals and pads:

| Net | Where the wires meet |
|---|---|
| J1 (+36 V) | Driver **HVIN 8–60V**: P3 in, P5 out to Buck A |
| J2 (ground) | Driver **HVIN GND** (G1, G3), then through both converters (G6, G7) to the ESP's GND pins (S9, S12) |
| J3 (+24 V) | Buck A **OUT+** (P8) and Buck B **IN+** (P8, S11) |

J2 only works if IN− and OUT− are common on each converter: check it in [Step 2.6](build-order.md#step-26-check-the-converter-modules).

## Sizes

- **HVIN:** twin ferrules for 2 × 18 AWG ([mm² sizes](cable-schedule.md#wire-gauges)). Check that the silicone insulation fits the collar.
- **Motor leads:** measure the wire and pick the ferrule to match.
- **Forks:** size to the screw (M3 or M4) and the wire; flanged or locking type.
- **Dupont:** 24–26 AWG only. The BOM's crimper is listed for thicker wire, so test-crimp a spare 26 AWG lead and tug it.

## Rules

- One wire per Dupont contact, one fork per screw, at most two wires per pad.
- **Crimp ferrules, never solder them**, and don't tin the wire first: solder creeps under a screw clamp. Tug-test every crimp.
- Tighten the clamp on the ferrule's barrel, not on the insulation. Leave no bare strands showing.
- Don't put a Dupont on a wire carrying more than about 2 A.
- Strain-relieve every pad joint with hot glue or a cable tie.
