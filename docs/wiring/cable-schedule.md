# Cable schedule

> **Lengths are starting cut lengths for an assumed layout, not measurements.** The 3MF has no assembled geometry. Cut long, route, then trim. Values include about 20 mm per end for stripping and termination. See [../open-questions.md](../open-questions.md).

Terminal types and sizes are in [terminations.md](terminations.md). There are no separate junction parts: nets J1 (+36 V), J2 (GND) and J3 (+24 V) meet at the HVIN terminals and the converter pads.

## Schedule

| ID | From → To | Color | Wire | End A | End B | Start cut |
|---|---|---|---|---|---|---|
| P1 | XT60 + → switch terminal A | red | 18 AWG | solder cup | fork* | 120 mm |
| P2 | Switch terminal B → E-stop **NC** terminal 1 | red | 18 AWG | fork | fork | 150 mm |
| P3 | E-stop NC terminal 2 → HVIN **8-60V** | red | 18 AWG | fork | twin ferrule (shared with P5) | 200 mm |
| P5 | HVIN **8-60V** → Buck A IN+ | red | 18 AWG | twin ferrule (shared with P3) | solder | 120 mm |
| G1 | XT60 − → HVIN **GND** (run alongside P1–P3) | black | 18 AWG | solder cup | twin ferrule (shared with G3) | 250 mm |
| G3 | HVIN **GND** → Buck A IN− | black | 18 AWG | twin ferrule (shared with G1) | solder | 120 mm |
| Fan | Fan → driver **FAN header** (+ toward the LEDs), see [fan.md](../components/fan.md) | red / black | fan's own leads | fan, as supplied | plug into the header | as supplied; must reach the driver (the fan sits inside the housing, on its floor) |
| P8 | Buck A OUT+ → Buck B IN+ | red | 22–24 AWG | solder | solder | 100 mm |
| G6 | Buck A OUT− → Buck B IN− | black | 22–24 AWG | solder | solder | 100 mm |
| P9 | Buck B OUT+ → ESP **VBUS** (top row) | orange | 24 AWG | solder | female Dupont | 300 mm |
| G7 | Buck B OUT− → ESP **GND** (top row) | black | 24 AWG | solder | female Dupont | 300 mm |
| S1–S10 | TMC 12-pin → ESP, see [logic-harness.md](logic-harness.md) | per diagram | 26 AWG pre-crimped 1.5 mm lead | 12-way 1.5 mm housing | female Dupont in housing A, B or C | 300 mm leads (bought to length), **max 300 mm** |
| S11 | TMC pin 11 (24V) → Buck B IN+; also feeds the fan through the driver's FAN header | red | 26 AWG pre-crimped 1.5 mm lead | 12-way 1.5 mm housing | solder | 300 mm lead, trim to about 150 mm |
| S12 | TMC pin 12 (G) → ESP **GND** (bottom row, position 10) | black | 26 AWG pre-crimped 1.5 mm lead | 12-way 1.5 mm housing | female Dupont in housing C | 300 mm lead (bought to length) |
| M1–M4 | Motor → MOTOR terminal, see [motor-coils.md](motor-coils.md) | motor's own | motor leads (extend with 18 AWG only if short) | ferrule at the driver | motor's own connector or ferrule | ~450 mm |

\* Fork on a screw terminal; female spade for blade tabs; solder lug if the switch has solder terminals. Check your switch.

**Wire IDs P4, G2, P6, G4, P7 and G5 no longer exist.** The HVIN terminals carry the shared wires themselves, Buck A's OUT+ pad is the +24 V point, and Buck A's OUT− is common with its IN− on the board. The fan plugs into the driver's FAN header instead of soldering to Buck A (P7/G5); that is still the fallback if the fan draws much more than about 0.2 A ([fan.md](../components/fan.md)). See [power-tree.md](power-tree.md).

## Adjustments implied by the 3MF part sizes

See [../mechanical/3d-model-parts.md](../mechanical/3d-model-parts.md). Provisional, because the layout is unconfirmed:

- If the converters sit **inside** the driver housing (36 V housing is 160 × 60 mm), the short jumpers (P5, G3, P8, G6, S11) only need about 100–150 mm. The buck most likely sits in this housing.
- LM2596-type boards are larger than the small regulators, so the Buck A and Buck B jumpers may need to be longer than 100 mm depending on where they are mounted; the module size is not confirmed.
- The PSU → XT60 lead is external (the PSU has its own 230 mm enclosure) and is not bounded by the model.
- Motor → driver cannot exceed the 270 mm backplane plus the motor's ~80 mm length, so ~450 mm is an upper bound; about 350 mm is a safer starting cut if the motor leads need extending.

## Shopping totals (with spare)

Wire:
- 18 AWG: about 0.8 m red and 0.6 m black.
- 24 AWG: about 1.5 m, red, black and orange (P8, G6, P9, G7).

Logic harness ([logic-harness.md](logic-harness.md), not in the [BOM](../../BOM.md)):
- 1 × 12-way 1.5 mm-pitch housing (JST ZHR-12 or compatible "ZH1.5"); a second one as spare.
- 12 pre-crimped single-ended 1.5 mm leads, 26 AWG, 300 mm, plus 2–3 spares. Pick a set with as many colors as you can get; label the rest.

Terminals:
- Ferrules: 4 single (MOTOR) and 2 **twin** 2 × 1.0 mm² (HVIN), plus spares.
- Fork terminals: 4 for P1–P3, plus 2 for the PSU V+/V− screws (BOM item 12b).
- Female Dupont: 13 contacts, plus spares. 11 harness contacts (S1–S10, S12) go in three housings: 1×6 (A), 1×2 (B), 1×3 (C). P9 and G7 take 1×1 housings. The crimper's smallest die must grip 26 AWG (about 0.13 mm²); test on a spare lead.
- Fan: a 2-pin housing and contacts matching the driver's FAN header, only if the fan's own plug doesn't fit. Check the header pitch first (JST-XH 2.54 mm or JST-PH 2.0 mm, not stated by BTT).
