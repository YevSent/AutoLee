# Cable schedule

> **Lengths are starting cuts for an assumed layout, not measurements.** Cut long, route, then trim. They include about 20 mm per end.

## Schedule

| ID | From → To | Color | Wire | End A | End B | Start cut |
|---|---|---|---|---|---|---|
| P1 | XT60 + → switch terminal A | red | 18 AWG | solder cup | fork* | 120 mm |
| P2 | Switch terminal B → E-stop **NC** terminal 1 | red | 18 AWG | fork | fork | 450 mm |
| P3 | E-stop NC terminal 2 → HVIN **8-60V** | red | 18 AWG | fork | twin ferrule (shared with P5) | 400 mm |
| P5 | HVIN **8-60V** → Buck A IN+ | red | 18 AWG | twin ferrule (shared with P3) | solder | 120 mm |
| G1 | XT60 − → HVIN **GND** (inside the driver housing) | black | 18 AWG | solder cup | twin ferrule (shared with G3) | 250 mm |
| G3 | HVIN **GND** → Buck A IN− | black | 18 AWG | twin ferrule (shared with G1) | solder | 120 mm |
| Fan | Fan → driver **FAN header** ([fan.md](../components/fan.md)) | red / black | fan's own leads | fan, as supplied | plug into the header | as supplied |
| P8 | Buck A OUT+ → Buck B IN+ | red | 24 AWG | solder | solder | 100 mm |
| G6 | Buck A OUT− → Buck B IN− | black | 24 AWG | solder | solder | 100 mm |
| P9 | Buck B OUT+ → ESP **VBUS** (top row) | orange | 24 AWG | solder | female Dupont | 300 mm |
| G7 | Buck B OUT− → ESP **GND** (top row) | black | 24 AWG | solder | female Dupont | 300 mm |
| S1–S10 | TMC 12-pin → ESP ([logic-harness.md](logic-harness.md)) | per diagram | 26 AWG pre-crimped 1.5 mm lead | 12-way 1.5 mm housing | female Dupont in housing A, B or C | 300 mm, **the maximum** |
| S11 | TMC pin 11 (24V) → Buck B IN+ | red | 26 AWG pre-crimped 1.5 mm lead | 12-way 1.5 mm housing | solder | trim to about 150 mm |
| S12 | TMC pin 12 (G) → ESP **GND** (bottom row, position 10) | black | 26 AWG pre-crimped 1.5 mm lead | 12-way 1.5 mm housing | female Dupont in housing C | 300 mm |
| M1–M4 | Driver MOTOR terminal → motor ([motor-coils.md](motor-coils.md)) | motor's own | motor's own leads (extend with 18 AWG if short) | ferrule at the driver | motor's own connector or ferrule | about 350 mm; 400 mm with the 300 mm screw |
| PSU lead | PSU V+ / V− → female XT60 | red / black | 18 AWG | fork | solder cup | to suit your bench; 0.5–1.0 m is typical |
| Mains | C14 inlet L / N / ⏚ → PSU L / N / ⏚ | brown / blue / green-yellow | 18 AWG, mains-rated | insulated female spade | insulated fork | long enough for the lid to lie open in front of the PSU |

\* Fork on a screw terminal; female spade for blade tabs; solder lug if the switch has solder terminals. Check your switch.

P2 and P3 run the length of the machine, from the driver housing up to the E-stop and back. The obsolete wiring diagrams also show P4, P6, P7, G2, G4 and G5, which no longer exist.

## Wire gauges

The only place with sizes in mm²; everything else uses the AWG number.

| Gauge | Copper area | Wire to buy | Used for | Ferrule |
|---|---|---|---|---|
| **18 AWG** | 0.82 mm² (sold as 0.75 or 1.0 mm²) | silicone, BOM item 9 | P1, P2, P3, P5, G1, G3, PSU lead | twin 2 × 18 AWG (2 × 1.0 mm²) at HVIN |
| **18 AWG, mains-rated** | 0.82 mm² (sold as 0.75 or 1.0 mm²) | flexible single-core, rated ≥300 V (EU: H05V-K; US: UL1015, 600 V), BOM item 19 | C14 inlet → PSU L, N, ⏚. Not the silicone wire of item 9 | none: forks and spades |
| **24 AWG** | 0.20 mm² | silicone, BOM item 10 | P8, G6, P9, G7 | none |
| **26 AWG** | 0.13 mm² | pre-crimped 1.5 mm leads, not in the BOM | S1–S12 | none |

- **Motor leads (M1–M4):** gauge not confirmed, so measure it. An 18 AWG lead takes a 0.75 or 1.0 mm² ferrule.

## Shopping totals (with spare)

| What | How much |
|---|---|
| 18 AWG silicone | 1.3 m red and 0.6 m black, plus the PSU lead's length in each colour |
| 18 AWG mains-rated | Brown, blue and green/yellow, each long enough for the lid to lie open in front of the PSU |
| 24 AWG silicone | about 1.5 m: red, black and orange |
| Harness housing and leads | see [logic-harness.md: Parts](logic-harness.md#parts) |
| Ferrules | 4 single (MOTOR), 2 **twin** 2 × 18 AWG (HVIN) |
| Fork terminals | 4 for P1–P3, 5 for the PSU's screws |
| Insulated female spades | 3, for the C14 tabs |
| Female Dupont contacts | 13. Housings: 1×6, 1×2, 1×3 and two 1×1 |
