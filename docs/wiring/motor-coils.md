# Motor coil wiring

NEMA 23, 4-wire bipolar stepper (2.4 Nm, 4.0 A per the [BOM](../../BOM.md#mechanical)) into the driver's MOTOR terminal.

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
  MG ---|"M1"| T1B
  MK ---|"M2"| T2B
  MR ---|"M3"| T1A
  MB ---|"M4"| T2A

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

Green + black is one coil, red + blue is the other (colours follow the wiring diagram). Confirm with an ohmmeter: wires of the same coil read about 1 Ω or less, and there is no continuity between the two pairs. Motor colour codes vary by manufacturer, so trust the meter over the colours.

## If the press moves the wrong way

During Calibrate, if the carriage goes the wrong direction, swap the two wires of **one** coil (for example 1A ↔ 2A). Do not change the firmware: direction is fixed at `AutoLee/AutoLee.ino:576`.

## Rules

- Never connect or disconnect the motor while powered (BTT warning).
- Terminate with ferrules into the screw terminal.
- Route away from the logic harness; the motor leads carry 3.5 A chopped at 36 V. Cross at 90° if they must meet.
- Run current defaults to 3,500 mA; above 4,000 mA the UI warns (exceeds motor rating).
