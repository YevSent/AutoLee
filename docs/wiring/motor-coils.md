# Motor coil wiring

NEMA 23, 4-wire, 4.0 A, into the driver's MOTOR terminal with ferrules. M1–M4 are the motor's own leads: match the ferrule to their gauge, and extend them with 18 AWG if they are short ([sizes](cable-schedule.md#wire-gauges)).

```mermaid
flowchart LR
  subgraph MOT["NEMA 23 · 4-wire"]
    MG["green"]
    MK["black"]
    MR["red"]
    MB["blue"]
  end
  subgraph TM["TMC5160T Plus MOTOR terminal"]
    T1B["1B · silk B1"]
    T2B["2B · silk B2"]
    T1A["1A · silk A1"]
    T2A["2A · silk A2"]
  end
  MG ---|"M1 ≈ 350 mm"| T1B
  MK ---|"M2 ≈ 350 mm"| T2B
  MR ---|"M3 ≈ 350 mm"| T1A
  MB ---|"M4 ≈ 350 mm"| T2A

  linkStyle 0 stroke:#3cb043,stroke-width:3px
  linkStyle 1 stroke:#000,stroke-width:3px
  linkStyle 2 stroke:#d62828,stroke-width:3px
  linkStyle 3 stroke:#1e5bff,stroke-width:3px
```

| ID | Motor wire | Driver terminal |
|---|---|---|
| M1 | green | 1B (silk B1) |
| M2 | black | 2B (silk B2) |
| M3 | red | 1A (silk A1) |
| M4 | blue | 2A (silk A2) |

## Verify the coil pairs

Green + black is one coil, red + blue the other. Colours vary by maker, so trust the meter: wires of one coil read about 1 Ω or less, and there is no continuity between the two coils.

## If the press moves the wrong way

Swap the two wires of **one** coil, for example 1A ↔ 2A. Do not change the firmware.

## Rules

- Never connect or disconnect the motor while powered.
- Keep the leads away from the logic harness; cross it at 90° if they must meet.
