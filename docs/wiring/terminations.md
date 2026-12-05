# Terminations: Dupont, ferrule and fork terminals

Which terminal goes on which wire end, using the parts in the [BOM](../../BOM.md#wiring-supplies) "Wiring Supplies" (items 9–12b), plus the logic-harness housing and leads, which are not in the BOM:

| Part (README item) | Use for |
|---|---|
| **Ferrules** + crimper (12) | Wires into screw-clamp terminals: the driver's MOTOR and HVIN blocks |
| **Insulated fork terminals** (12b) | Wires under a screw head: switch, E-stop contact block, PSU V+/V− screws |
| **Female spade connectors** (12b) | 6.3 / 4.8 mm blade tabs: C14 inlet, or the switch if it has blade tabs |
| **Dupont connectors** + crimper (11) | Thin 24–26 AWG signal wires onto 2.54 mm header pins |
| **12-way 1.5 mm housing + pre-crimped 26 AWG leads** (not in BOM) | The driver's 12-pin connector: the logic harness S1–S12 ([logic-harness.md](logic-harness.md)) |
| 18 AWG / 24 AWG silicone (9, 10) | Power wires / P8, G6, P9, G7 (the S-wires are 26 AWG pre-crimped leads) |

## Choosing a terminal

```mermaid
flowchart TD
  Q{"What does the wire end on?"}
  FER["Ferrule<br/>twin ferrule if two wires share the terminal"]
  FRK["Insulated fork terminal"]
  SPD["Female spade"]
  DUP["Female Dupont<br/>24–26 AWG"]
  SLD["Solder<br/>+ strain relief"]
  SUP["12-way 1.5 mm housing<br/>pre-crimped 26 AWG leads"]

  Q -->|"screw-clamp block<br/>(driver MOTOR, HVIN)"| FER
  Q -->|"screw under a head<br/>(switch, E-stop, PSU V+ / V−)"| FRK
  Q -->|"6.3 / 4.8 mm blade tab<br/>(C14 inlet, switch tabs)"| SPD
  Q -->|"2.54 mm header pin<br/>(ESP32)"| DUP
  Q -->|"solder cup or pad<br/>(XT60, converter modules)"| SLD
  Q -->|"driver 12-pin connector"| SUP
  Q -->|"driver FAN header"| PLG["Fan's own plug<br/>fits the header"]

  classDef ferrule fill:#cfe8ff,stroke:#1f6fb2,color:#0b2e4f
  classDef fork fill:#ffe0b3,stroke:#c26a00,color:#4a2800
  classDef solder fill:#e4e4e4,stroke:#777,color:#222
  classDef dupont fill:#d4f2d4,stroke:#2e8b2e,color:#0e3a0e
  classDef zh fill:#e6d9f5,stroke:#7a4fb0,color:#2a1346
  classDef plug fill:#fde2e4,stroke:#b23a48,color:#4a0f18
  class FER ferrule
  class FRK,SPD fork
  class DUP dupont
  class SLD solder
  class SUP zh
  class PLG plug
```

None of these three terminal types can **join** more than two wires, and the converter modules have solder pads, not terminals. So the three nets J1, J2 and J3 (see below) need no separate junction part: they are built by using a screw terminal with a twin ferrule, or a solder pad, as the meeting point.

## Nets J1, J2, J3

`J1`, `J2` and `J3` are **net names** used in the older diagrams: J1 = +36 V, J2 = ground, J3 = +24 V. They are not connectors. Where each one physically sits:

| Net | Physical meeting point | Wires there |
|---|---|---|
| J1 (+36 V) | Driver **HVIN 8–60V** screw terminal, with a **twin ferrule** | P3 in, P5 out to Buck A |
| J2 (GND) | Driver **HVIN GND** screw terminal, **twin ferrule**; then Buck A OUT− pad; Buck B OUT− pad; ESP GND pins | G1, G3 at HVIN; G6 at Buck A OUT−; G7 at Buck B OUT−; S9, S12 at the ESP. The fan's − lead returns through the driver's FAN header, which is board ground, common with HVIN GND |
| J3 (+24 V) | Buck A **OUT+** pad and Buck B **IN+** pad | P8 at Buck A OUT+; P8, S11 at Buck B IN+. S11 carries it to the driver, which passes it on to the FAN header (fan +) |

```mermaid
flowchart LR
  subgraph N1["J1 · +36 V net"]
    direction LR
    P3a["P3 from E-stop"] --> HV1["HVIN 8-60V<br/>twin ferrule"] --> P5a["P5 to Buck A IN+"]
  end
  subgraph N2["J2 · ground net"]
    direction LR
    G1a["G1 from XT60 −"] --> HV2["HVIN GND<br/>twin ferrule"] --> G3a["G3 to Buck A IN−"] --> AGND["Buck A IN− = OUT−<br/>on the board"]
    HV2 --> FANG["fan − lead<br/>via driver FAN header −"]
    AGND --> G6a["G6 to Buck B IN−"] --> BGND["Buck B IN− = OUT−<br/>on the board"] --> G7a["G7 to ESP GND"]
    G7a --> ESPG2["ESP GND pins"]
    S9a["S9 driver pin 9"] --> ESPG2
    S12a["S12 driver pin 12"] --> ESPG2
  end
  subgraph N3["J3 · +24 V net"]
    direction LR
    AOP2["Buck A OUT+ pad"] --> P8a["P8"] --> BIP2["Buck B IN+ pad"]
    S11a["S11 driver pin 11"] --> BIP2
    S11a --> FANH["fan + lead<br/>via driver FAN header +"]
  end

  linkStyle 0,1,12,13,14,15 stroke:#d62828,stroke-width:3px
  linkStyle 2,3,4,5,6,7,8,9,10,11 stroke:#000,stroke-width:3px
```

This relies on each module being a non-isolated buck, so IN− and OUT− are the same net on the board. Check that with a continuity test on each module before relying on it ([build-order.md, Step 2.6](build-order.md#step-26-check-the-converter-modules)).

## Per connection

| Connection | Wire | End A | End B |
|---|---|---|---|
| XT60 + → switch | P1, 18 AWG | solder into XT60 cup | **fork** on the switch terminal (if screw); **female spade** if blade tab; solder lug if solder |
| Switch → E-stop NC | P2, 18 AWG | fork | fork on the E-stop contact-block screw |
| E-stop NC → HVIN+ | P3, 18 AWG | fork | **twin ferrule** into HVIN 8–60V (shared with P5) |
| HVIN+ → Buck A IN+ | P5, 18 AWG | twin ferrule (shared with P3) | solder to pad |
| XT60 − → HVIN GND | G1, 18 AWG | solder into XT60 cup | **twin ferrule** into HVIN GND (shared with G3) |
| HVIN GND → Buck A IN− | G3, 18 AWG | twin ferrule (shared with G1) | solder to pad |
| Fan → driver FAN header | fan's own leads | at the fan, as supplied | **plug** into the 2-pin header, + toward the LEDs; the fan's plug fits ([fan.md](../components/fan.md)) |
| Buck A OUT+ → Buck B IN+ | P8, 22–24 AWG | solder | solder |
| Buck A OUT− → Buck B IN− | G6, 22–24 AWG | solder | solder |
| Buck B OUT+ → ESP VBUS | P9, 24 AWG | solder | **female Dupont** on the ESP pin |
| Buck B OUT− → ESP GND | G7, 24 AWG | solder | **female Dupont** |
| Driver 12-pin → ESP | S1–S10, S12, 26 AWG pre-crimped leads | **12-way 1.5 mm housing** at the driver | **female Dupont** at the ESP, in housings A (1×6), B (1×2), C (1×3); see [logic-harness.md](logic-harness.md) |
| Driver pin 11 → Buck B IN+ | S11, 26 AWG pre-crimped lead | 12-way 1.5 mm housing | solder to pad |
| Motor → driver MOTOR | M1–M4 | ferrule into the driver's 1B/2B/1A/2A terminals | the motor's own connector, or ferrule if bare leads |
| PSU → XT60 (external lead) | 18 AWG | **fork terminals** on the PSU V+/V− screws (BOM item 12b) | solder into the XT60 **female** cups |

Mains side (C14 inlet, PSU L/N/PE): fork terminals on the PSU screws and fully insulated female spades on the C14 tabs, as in BOM item 12b. That wiring stays under the README's mains warning and is outside this document.

## Termination map

Each node is colored by the terminal used on that end. Each edge is drawn in the **color of its wire** (red = +, black = ground, orange = 5 V, the S-wires in their harness colors, the motor in its coil colors); dotted grey edges are connections inside a part (XT60 mating, switch, E-stop contact). Black edges are hard to see on a dark theme.

```mermaid
flowchart LR
  subgraph LEG["Legend"]
    direction LR
    L1["ferrule"]
    L2["fork / spade"]
    L3["solder"]
    L4["female Dupont"]
    L5["1.5 mm housing"]
    L6["plug into header"]
  end
  subgraph PSU["PSU, external lead"]
    PV["V+ screw"]
    PN["V− screw"]
  end
  subgraph XT["XT60 pair"]
    XFP["female +"]
    XFN["female −"]
    XMP["male + · panel"]
    XMN["male − · panel"]
  end
  subgraph PANEL["Switch and E-stop"]
    SWA["switch A"]
    SWB["switch B"]
    ES1["E-stop NC 1"]
    ES2["E-stop NC 2"]
  end
  subgraph DRV["TMC5160T Plus"]
    HVP["HVIN 8-60V<br/>twin ferrule"]
    HVN["HVIN GND<br/>twin ferrule"]
    MOT["MOTOR<br/>1B 2B 1A 2A"]
    H110["12-pin<br/>pins 1-8, 10"]
    H11["12-pin<br/>pin 11 · 24V"]
    H9["12-pin<br/>pin 9 · G"]
    H12["12-pin<br/>pin 12 · G"]
    HFP["FAN header +<br/>from pin 11 on the board"]
    HFN["FAN header −"]
  end
  subgraph BA["Buck A pads"]
    AIP["IN+"]
    AIN["IN−"]
    AOP["OUT+"]
    AON["OUT−"]
  end
  subgraph BB["Buck B pads"]
    BIP["IN+"]
    BIN["IN−"]
    BOP["OUT+"]
    BON["OUT−"]
  end
  subgraph FAN["Fan leads"]
    FANP["+"]
    FANN["−"]
  end
  subgraph ESP["ESP32-C6 pins"]
    ESPIO["GPIO1-8 · 3V3"]
    ESPV["VBUS"]
    ESPG["GND"]
  end
  MOTR["Motor leads"]

  PV -->|"18 AWG"| XFP
  PN ---|"18 AWG"| XFN
  XFP -.-|"mate"| XMP
  XFN -.-|"mate"| XMN
  XMP -->|"P1 · 18 AWG"| SWA
  SWA -.-|"switch"| SWB
  SWB -->|"P2 · 18 AWG"| ES1
  ES1 -.-|"NC contact"| ES2
  ES2 -->|"P3 · 18 AWG"| HVP
  HVP -->|"P5 · 18 AWG"| AIP
  XMN ---|"G1 · 18 AWG"| HVN
  HVN ---|"G3 · 18 AWG"| AIN
  HFP -->|"fan lead"| FANP
  HFN ---|"fan lead"| FANN
  AOP -->|"P8 · 24 AWG"| BIP
  AON ---|"G6 · 24 AWG"| BIN
  BIP -->|"S11 · 26 AWG"| H11
  BOP -->|"P9 · 24 AWG"| ESPV
  BON ---|"G7 · 24 AWG"| ESPG
  H110 ---|"S1"| ESPIO
  H110 ---|"S2"| ESPIO
  H110 ---|"S3"| ESPIO
  H110 ---|"S4"| ESPIO
  H110 ---|"S5"| ESPIO
  H110 ---|"S6"| ESPIO
  H110 ---|"S7"| ESPIO
  H110 ---|"S8"| ESPIO
  H110 ---|"S10"| ESPIO
  H9 ---|"S9 · 26 AWG"| ESPG
  H12 ---|"S12 · 26 AWG"| ESPG
  MOT ---|"M1"| MOTR
  MOT ---|"M2"| MOTR
  MOT ---|"M3"| MOTR
  MOT ---|"M4"| MOTR

  classDef ferrule fill:#cfe8ff,stroke:#1f6fb2,color:#0b2e4f
  classDef fork fill:#ffe0b3,stroke:#c26a00,color:#4a2800
  classDef solder fill:#e4e4e4,stroke:#777,color:#222
  classDef dupont fill:#d4f2d4,stroke:#2e8b2e,color:#0e3a0e
  classDef zh fill:#e6d9f5,stroke:#7a4fb0,color:#2a1346
  classDef plug fill:#fde2e4,stroke:#b23a48,color:#4a0f18
  class L1,HVP,HVN,MOT ferrule
  class L2,PV,PN,SWA,SWB,ES1,ES2 fork
  class L3,XFP,XFN,XMP,XMN,AIP,AIN,AOP,AON,BIP,BIN,BOP,BON solder
  class L4,ESPIO,ESPV,ESPG dupont
  class L5,H110,H11,H9,H12 zh
  class L6,HFP,HFN plug

  linkStyle 0,4,6,8,9,12,14,16 stroke:#d62828,stroke-width:3px
  linkStyle 1,10,11,13,15,18,28,29,31 stroke:#000,stroke-width:3px
  linkStyle 17 stroke:#ff8c00,stroke-width:3px
  linkStyle 2,3,5,7 stroke:#888,stroke-width:1px,stroke-dasharray:2 3
  linkStyle 19 stroke:#8b4513,stroke-width:3px
  linkStyle 20 stroke:#2d6a2d,stroke-width:3px
  linkStyle 21 stroke:#d63af9,stroke-width:3px
  linkStyle 22 stroke:#1e5bff,stroke-width:3px
  linkStyle 23 stroke:#00bcd4,stroke-width:3px
  linkStyle 24 stroke:#7ed957,stroke-width:3px
  linkStyle 25 stroke:#ff8c00,stroke-width:3px
  linkStyle 26 stroke:#6a1b9a,stroke-width:3px
  linkStyle 27 stroke:#f5d300,stroke-width:3px
  linkStyle 30 stroke:#3cb043,stroke-width:3px
  linkStyle 32 stroke:#d62828,stroke-width:3px
  linkStyle 33 stroke:#1e5bff,stroke-width:3px
```

Notes on the map:
- The switch and E-stop ends are drawn as forks; they become female spades or solder lugs if those parts have blade tabs or solder terminals.
- The motor end ("Motor leads") uses the motor's own connector, or a ferrule if the leads are bare.
- The fan plugs into the driver's FAN header on its own leads; the header takes its 24 V from pin 11 on the board. If the fan has to go back on Buck A ([fan.md](../components/fan.md) fallback), its leads solder to Buck A OUT+ / OUT− instead.
- At most two wires meet at any node.

## Sizes

- **Ferrules for 18 AWG silicone** (0.82 mm²): single 0.75–1.0 mm², twin **2 × 1.0 mm²**. Check that the thick silicone insulation fits the collar.
- **Ferrules for the motor leads:** size to the lead gauge (not confirmed; measure it).
- **Fork terminals:** size to the screw (M3 or M4, check the switch, E-stop and PSU) and the wire; flanged or locking type, as the README recommends.
- **Dupont:** 24–26 AWG (24 AWG for P9/G7, 26 AWG for the harness leads). Do not crimp 18 AWG into a Dupont contact. README item 11's crimper is listed as 0.25–1.5 mm²; 26 AWG is about 0.13 mm², so check that its smallest die grips it: crimp a spare lead and tug-test before doing the harness.
- **1.5 mm housing at the driver:** do not crimp these contacts by hand; buy the leads pre-crimped (26 AWG) and click them into the housing ([logic-harness.md](logic-harness.md)).

## Rules

- **One wire per Dupont contact, one fork per screw.** Do not stack two forks under one screw.
- **Crimp ferrules, never solder them** (single or twin). Solder under a screw clamp creeps loose and leaves the wire brittle at the ferrule. Don't tin the wire end first, and tug-test every crimp. Soldering is only for the XT60 cups and the converter module pads.
- Do not put a Dupont on a wire carrying more than about 2 A; the 26 AWG S-wires and the ~0.5 A 5 V pair are well inside that.
- Leave the screw terminal tightened on the ferrule's barrel, not the insulation, and leave no bare strands showing.
- Solder joints on the module pads need strain relief (a drop of hot glue or a cable tie close to the board).

## Not in the BOM

- **Twin (dual-wire) ferrules.** The kit may not include them.
- **Solder, flux and heat-shrink** for the XT60 cups and the module pads.
- **Logic-harness housing and leads:** a 12-way 1.5 mm-pitch housing (JST ZHR-12 or compatible) and 12 pre-crimped single-ended 26 AWG leads, 300 mm. The driver's supplied 12-pin cable is not used ([logic-harness.md](logic-harness.md#why-not-the-supplied-cable)).
- Switch and E-stop contact-block **terminal types** are assumptions from product photos; confirm on your parts.
- A **2-pin housing and crimp contacts matching the driver's FAN header**, only if the fan's plug doesn't fit. BTT doesn't state the header type (it looks like JST-XH 2.54 mm or JST-PH 2.0 mm); check the pitch before buying.
