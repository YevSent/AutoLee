# Power tree (36 V version)

Line colours show the voltage, not the wire: red = positive, orange = 5 V, black = ground, dotted grey = connection inside a module. In the logic harness S11 (+24 V) is **green** and S9 (ground) is **blue**. At most two wires meet at any terminal or pad.

```mermaid
flowchart LR
  subgraph ENTRY["Power entry"]
    XTP["XT60 male +<br/>solder cup"]
    XTN["XT60 male −<br/>solder cup"]
    SW["ON/OFF toggle<br/>fork terminals"]
    ES["E-stop NC contact<br/>solder tabs"]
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

  XTP -->|"P1 ≈ 120 mm<br/>solder → fork"| SW
  SW -->|"P2 ≈ 450 mm<br/>fork → solder"| ES
  ES -->|"P3 ≈ 400 mm<br/>solder → twin ferrule"| HVP
  HVP -->|"P5 ≈ 120 mm<br/>twin ferrule → solder"| AIP
  XTN ---|"G1 ≈ 250 mm<br/>solder → twin ferrule"| HVN
  HVN ---|"G3 ≈ 120 mm<br/>twin ferrule → solder"| AIN
  AIN -.-|"on-board common"| AON
  FHP -->|"fan lead · plug"| FANP
  AOP -->|"P8 ≈ 90 mm<br/>solder"| BIP
  FHN ---|"fan lead · plug"| FANN
  AON ---|"G6 ≈ 90 mm<br/>solder"| BIN
  BIP -->|"S11 ≈ 170 mm<br/>solder → harness"| T11
  BIN -.-|"on-board common"| BON
  BOP -->|"P9 ≈ 300 mm<br/>solder → Dupont"| ESPV
  BON ---|"G7 ≈ 300 mm<br/>solder → Dupont"| ESPG
  T9 ---|"S9 ≈ 370–420 mm<br/>harness → Dupont"| ESPG
  T12 ---|"S12 ≈ 370–420 mm<br/>harness → Dupont"| ESPG
  T11 -.-|"on-board 24V net"| FHP
  HVN -.-|"on-board GND"| FHN

  linkStyle 0,1,2,3,7,8,11 stroke:#d62828,stroke-width:3px
  linkStyle 4,5,9,10,14,15,16 stroke:#000,stroke-width:3px
  linkStyle 6,12,17,18 stroke:#888,stroke-width:1px,stroke-dasharray:2 3
  linkStyle 13 stroke:#f08c00,stroke-width:3px
```

Lengths are start cuts: cut long, route, then trim. Wire details are in [cable-schedule.md](cable-schedule.md); converter settings in [power-conversion.md](../components/power-conversion.md).

## Ground path

XT60 − → HVIN GND → Buck A IN− = OUT− → Buck B IN− = OUT− → ESP GND. Check it for continuity before the first power-on.

## Power-up order

36 V reaches the driver's HVIN directly, and logic power only after both converters start. That is the order BTT requires. The E-stop cuts everything at once.
