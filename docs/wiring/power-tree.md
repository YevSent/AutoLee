# Power tree (36 V version)

Four voltage levels: **36 V** (motor), **24 V** (Buck B input and the driver 24V pin, which also feeds the fan through the driver's FAN header), **5 V** (ESP32 VBUS), **3.3 V** (made on the ESP board, feeds the driver VIO pin).

There are no separate junction parts. Each net is built at a **device terminal or solder pad**, with at most two wires per terminal or pad (see [terminations.md](terminations.md)). The net names are still used in the text: **J1** = +36 V, **J2** = ground, **J3** = +24 V.

Edges are drawn in the color of their wire: red = positive feeds, orange = 5 V, black = ground wires. Dotted grey edges are on-board connections inside a module. Black edges are hard to see on a dark theme.

```mermaid
flowchart LR
  subgraph ENTRY["Power entry"]
    XTP["XT60 male +<br/>solder cup"]
    XTN["XT60 male −<br/>solder cup"]
    SW["ON/OFF toggle<br/>fork terminals"]
    ES["E-stop NC contact<br/>fork terminals"]
  end
  subgraph HV["TMC5160T Plus · HVIN screw terminal<br/>twin ferrules"]
    HVP["8-60V = J1 +36 V"]
    HVN["GND = J2"]
  end
  subgraph BA["Buck A 36→24 V · solder pads<br/>LM2596HVS 53 V max in, set 24.0 V"]
    AIP["IN+"]
    AIN["IN−"]
    AOP["OUT+ = J3 +24 V"]
    AON["OUT−"]
  end
  subgraph BB["Buck B 24→5 V · solder pads<br/>LM2596S, set 5.0 V"]
    BIP["IN+"]
    BIN["IN−"]
    BOP["OUT+"]
    BON["OUT−"]
  end
  FANP["Fan +"]
  FANN["Fan −"]
  subgraph TL["TMC5160T Plus · 12-pin connector"]
    T11["pin 11 · 24V"]
    T9["pin 9 · G"]
    T12["pin 12 · G"]
  end
  subgraph FH["TMC5160T Plus · FAN header"]
    FHP["+ · 24V net"]
    FHN["− · board GND"]
  end
  ESPV["ESP32 VBUS"]
  ESPG["ESP32 GND pins<br/>Dupont"]

  XTP -->|"P1 · solder → fork"| SW
  SW -->|"P2 · fork → fork"| ES
  ES -->|"P3 · fork → twin ferrule"| HVP
  HVP -->|"P5 · twin ferrule → solder"| AIP
  XTN ---|"G1 · solder → twin ferrule"| HVN
  HVN ---|"G3 · twin ferrule → solder"| AIN
  AIN -.-|"on-board common"| AON
  FHP -->|"fan lead · plug"| FANP
  AOP -->|"P8 · solder"| BIP
  FHN ---|"fan lead · plug"| FANN
  AON ---|"G6 · solder"| BIN
  BIP -->|"S11 · solder → harness"| T11
  BIN -.-|"on-board common"| BON
  BOP -->|"P9 · solder → Dupont"| ESPV
  BON ---|"G7 · solder → Dupont"| ESPG
  T9 ---|"S9 · harness → Dupont"| ESPG
  T12 ---|"S12 · harness → Dupont"| ESPG
  T11 -.-|"on-board 24V net"| FHP
  HVN -.-|"on-board GND"| FHN

  linkStyle 0,1,2,3,7,8,11 stroke:#d62828,stroke-width:3px
  linkStyle 4,5,9,10,14,15,16 stroke:#000,stroke-width:3px
  linkStyle 6,12,17,18 stroke:#888,stroke-width:1px,stroke-dasharray:2 3
  linkStyle 13 stroke:#f08c00,stroke-width:3px
```

## Fan on the driver's FAN header

- **Removed wires:** P7 and G5. The fan no longer solders to Buck A's OUT pads; it plugs into the driver's FAN header on its own leads.
- **Same source:** the header is fed from the driver's pin 11, so the fan still runs from Buck A, through P8, S11 and the driver board. It never sees 36 V. Its return goes through the driver's ground, mostly back via HVIN GND and G3.
- **Buck A's pads now carry one wire each on the output side:** P8 on OUT+, G6 on OUT−.
- If the fan draws much more than about 0.2 A, or its leads or plug don't suit the header, solder it to Buck A as before. See [../components/fan.md](../components/fan.md).

## What changed from the earlier junction drawing

- **Removed wires:** P4 and G2 (the HVIN terminals now carry the shared wires themselves), P6 (Buck A's OUT+ pad is the +24 V point) and G4 (Buck A's OUT− is common with its IN− on the board).
- **S12 now goes to a second ESP GND pin** (bottom row) instead of the ground star. Its ground is common with the rest through the ESP.
- **Ground path:** XT60 − → HVIN GND → Buck A IN− = OUT− → Buck B IN− = OUT− → ESP GND. Confirm continuity along it before first power-on.

## Chain

PSU 36 V → XT60 → ON/OFF switch → E-stop → HVIN+ (J1, 36 V) → Buck A → +24 V net (J3) → Buck B → 5 V → ESP's onboard regulator → 3V3 → TMC VIO.

The +24 V net also feeds the TMC 24V pin through S11, and the driver passes that on to its FAN header.

A fault anywhere upstream kills everything downstream. That is how the E-stop works: it cuts motor and logic power together (`README.md:134`).

## Power-up order

BTT requires driver power before logic power. HVIN gets 36 V directly; logic only comes up after two soft-starting converters, so the order is safe as drawn.

## Hard rules

- Buck A must be the LM2596HVS (53 V maximum input), never a 35 V LM2596S. See [../components/power-conversion.md](../components/power-conversion.md).
- Measure the PSU's no-load voltage before connecting anything to it.
- The TMC5160 **24V** pin must come from the +24 V net (S11 to Buck B IN+, fed from Buck A), **never** from the 36 V net. Only HVIN takes 36 V (`README.md:298`, `README.md:306`).
- Set Buck A to 24.0 V and Buck B to 5.0 V with no load before connecting anything to them (`README.md:304`).
- At most two wires per terminal or pad; one twin ferrule per HVIN terminal.
- Ground wires should run next to their positive wires.

See [cable-schedule.md](cable-schedule.md) for per-wire detail and [terminations.md](terminations.md) for the terminal on each end.
