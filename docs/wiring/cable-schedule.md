# Cable schedule

> **Lengths are starting cuts for an assumed layout, not measurements.** Cut long, route, then trim. They include about 20 mm per end. P8 and G6 start long, so that Buck B can lie in front of the housing while it is set. [Step 6.2](build-order.md#step-62-plug-in-the-harness-and-connect-s11) trims them.

## Schedule

| ID | From → To | Color | Wire | End A | End B | Start cut |
|---|---|---|---|---|---|---|
| P1 | XT60 + → switch terminal A | red | 18 AWG | solder cup | fork* | 120 mm |
| P2 | Switch terminal B → E-stop **NC** terminal 1 | red | 18 AWG | fork* | solder* | 450 mm |
| P3 | E-stop NC terminal 2 → HVIN **8-60V** | red | 18 AWG | solder* | twin ferrule (shared with P5) | 400 mm |
| P5 | HVIN **8-60V** → Buck A IN+ | red | 18 AWG | twin ferrule (shared with P3) | solder | 120 mm |
| G1 | XT60 − → HVIN **GND** (inside the driver housing) | black | 18 AWG | solder cup | twin ferrule (shared with G3) | 250 mm |
| G3 | HVIN **GND** → Buck A IN− | black | 18 AWG | twin ferrule (shared with G1) | solder | 120 mm |
| Fan | Fan → driver **FAN header** ([fan.md](../components/fan.md)) | red / black | fan's own leads | fan, as supplied | plug into the header | as supplied |
| P8 | Buck A OUT+ → Buck B IN+ | red | 24 AWG | solder | solder | 90 mm, later trimmed to about 35 mm |
| G6 | Buck A OUT− → Buck B IN− | black | 24 AWG | solder | solder | 90 mm, later trimmed to about 70 mm |
| P9 | Buck B OUT+ → ESP **VBUS** (top row) | orange | 24 AWG | solder | female Dupont | 300 mm |
| G7 | Buck B OUT− → ESP **GND** (top row) | black | 24 AWG | solder | female Dupont | 300 mm |
| S1–S10 | TMC 12-pin → ESP ([logic-harness.md](logic-harness.md)) | per diagram | 26 AWG, harness wire | female ZH 1.5 mm 12-pin plug | female Dupont in housing A, B or C | 370 mm; 420 mm with the 300 mm screw |
| S11 | TMC pin 11 (24V) → Buck B IN+ | **green**, marked with red tape | 26 AWG, harness wire | female ZH 1.5 mm 12-pin plug | solder | trim to about 150 mm |
| S12 | TMC pin 12 (G) → ESP **GND** (bottom row, position 10) | black | 26 AWG, harness wire | female ZH 1.5 mm 12-pin plug | female Dupont in housing C | 370 mm; 420 mm with the 300 mm screw |
| M1–M4 | Driver MOTOR terminal → motor ([motor-coils.md](motor-coils.md)) | motor's own | motor's own leads (extend with 18 AWG if short) | ferrule at the driver | motor's own connector or ferrule | about 350 mm; 400 mm with the 300 mm screw |
| PSU lead | PSU V+ / V− → female XT60 | red / black | 18 AWG | fork | solder cup | to suit your bench; 0.5–1.0 m is typical |
| Mains | C14 inlet L / N / ⏚ → PSU L / N / ⏚ | brown / blue / green-yellow | 18 AWG, mains-rated | insulated female spade | insulated fork | about 50 mm: there is no room for more behind the lid |

\* Go by your switch and E-stop: fork on a screw terminal, solder on a small tab with a hole, insulated female spade on a 4.8 or 6.3 mm blade tab.

All wires to Buck A and Buck B (P5, G3, P8, G6, S11, P9, G7) come up from under the board ([power-conversion.md](../components/power-conversion.md#wiring-from-under-the-boards)).

S1–S10, S12, P2 and P3 run up the driver housing's back wall, beside the converters' posts. Lay them **before** the converters are screwed down (P2 and P3 in [Step 3.6](build-order.md#step-36-fit-the-xt60-switch-and-e-stop), the harness in [Step 3.9](build-order.md#step-39-lay-the-wires-behind-the-converters)). A 300 mm harness is too short ([logic-harness.md](logic-harness.md#length)).

P2 and P3 run the length of the machine, from the driver housing up to the E-stop and back. By the CAD they need about 310 and 280 mm, or 360 and 330 mm with the 300 mm screw, so their start cuts fit both. The obsolete wiring diagrams also show P4, P6, P7, G2, G4 and G5, which no longer exist.

## Wire gauges

The only place with sizes in mm²; everything else uses the AWG number.

| Gauge | Copper area | Wire to buy | Used for | Ferrule |
|---|---|---|---|---|
| **18 AWG** | 0.82 mm² (sold as 0.75 or 1.0 mm²) | silicone, BOM item 9 | P1, P2, P3, P5, G1, G3, PSU lead | twin 2 × 18 AWG (2 × 1.0 mm²) at HVIN |
| **18 AWG, mains-rated** | 0.82 mm² (sold as 0.75 or 1.0 mm²) | flexible single-core, rated ≥300 V (EU: H05V-K; US: UL1015, 600 V), BOM item 19 | C14 inlet → PSU L, N, ⏚. Not the silicone wire of item 9 | none: forks and spades |
| **24 AWG** | 0.20 mm² | silicone, BOM item 10 | P8, G6, P9, G7 | none |
| **26 AWG** | 0.13 mm² | leads of the ZH 1.5 mm plug, BOM item 12c | S1–S12 | none |

- **Motor leads (M1–M4):** they come with the motor, and the BOM motor's gauge is not confirmed. Read it off the insulation, or use the smallest ferrule that takes every strand: 18 AWG takes a 0.75 or 1.0 mm² ferrule, 20 AWG 0.5 or 0.75 mm², 22 AWG 0.34 or 0.5 mm². Extend short leads with 18 AWG (BOM item 9).

## Shopping totals (with spare)

| What | How much |
|---|---|
| 18 AWG silicone | 1.3 m red and 0.6 m black, plus the PSU lead's length in each colour |
| 18 AWG mains-rated | Brown, blue and green/yellow, about 50 mm each |
| 24 AWG silicone | about 1.5 m: red, black and orange |
| Logic harness | see [logic-harness.md: Parts](logic-harness.md#parts) |
| Ferrules | 4 single (MOTOR), 2 **twin** 2 × 18 AWG (HVIN) |
| Fork terminals | 2 for the switch (P1, P2), 5 for the PSU's screws |
| Insulated female spades | 3, for the C14 tabs |
| Female Dupont contacts | 13. Housings: 1×6, 1×2, 1×3 and two 1×1 |
