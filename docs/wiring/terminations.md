# Terminations: which terminal goes where

The terminal on each wire end is in [cable-schedule.md](cable-schedule.md#schedule).

| Wire ends on | Terminal | BOM item |
|---|---|---|
| Screw clamp (driver MOTOR, HVIN) | **Ferrule**; a **twin ferrule** where two wires share the terminal | 12 |
| Screw head (switch, PSU) | **Insulated fork** | 12b |
| Blade tab (C14 inlet, some switches) | **Fully insulated female spade** | 12b |
| 2.54 mm header pin (ESP32) | **Female Dupont** | 11 |
| Solder cup, tab or pad (XT60, E-stop, converters) | **Solder**, with strain relief; heat-shrink over cups and tabs | — |
| Driver's 12-pin connector | **Female ZH 1.5 mm 12-pin plug**, bought with its leads ([logic-harness.md](logic-harness.md#parts)) | 12c |
| Driver's FAN header | The fan's own plug | — |

## Nets J1, J2, J3

These are net names, not connectors. The wires meet at terminals and pads:

| Net | Where the wires meet |
|---|---|
| J1 (+36 V) | Driver **HVIN 8–60V**: P3 in, P5 out to Buck A |
| J2 (ground) | Driver **HVIN GND** (G1, G3), then through both converters (G6, G7) to the ESP's GND pins (S9, S12) |
| J3 (+24 V) | Buck A **OUT+** (P8) and Buck B **IN+** (P8, S11) |

J2 only works if IN− and OUT− are common on each converter: check it in [Step 2.5](build-order.md#step-25-check-the-converter-modules).

## Sizes

- **HVIN:** twin ferrules for 2 × 18 AWG ([mm² sizes](cable-schedule.md#wire-gauges)). Check that the silicone insulation fits the collar.
- **Motor leads:** pick the ferrule to match the lead's gauge ([sizes](cable-schedule.md#wire-gauges)).
- **Forks:** size to the screw (M3 or M4) and the wire; flanged or locking type.
- **Dupont:** 24–26 AWG only. The BOM's crimper is listed for thicker wire, so tug every crimped lead.

## Rules

- One wire per Dupont contact, one fork per screw, at most two wires per pad.
- **Crimp ferrules, never solder them**, and don't tin the wire first: solder creeps under a screw clamp. Tug-test every crimp.
- XT60 cups: solder them as in [Step 3.6](build-order.md#step-36-fit-the-xt60-switch-and-e-stop).
- Tighten the clamp on the ferrule's barrel, not on the insulation. Leave no bare strands showing.
- Don't put a Dupont on a wire carrying more than about 2 A.
- Converter pads: bring the wires up from under the board and solder them on top ([power-conversion.md](../components/power-conversion.md#wiring-from-under-the-boards)).
- Strain-relieve every pad joint with hot glue or a cable tie, before the board is screwed down. At the E-stop, tie P2 and P3 together just below the tabs.
