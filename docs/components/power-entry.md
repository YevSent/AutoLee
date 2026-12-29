# Power entry: PSU, XT60, ON/OFF switch, E-stop

```mermaid
flowchart LR
  AC["230 V mains<br/>C14 inlet"] --> PSU["36 V 10 A PSU<br/>open frame, in printed casing"]
  PSU -->|"18 AWG lead<br/>0.5–1.0 m"| XTF["XT60 female<br/>on PSU lead"]
  XTF --> XTM["XT60 male<br/>panel mount on AutoLee"]
  XTM -->|"P1 ≈ 120 mm"| SW["ON/OFF toggle"]
  SW -->|"P2 ≈ 450 mm"| ES["E-stop (NC)"]
  ES -->|"P3 ≈ 400 mm<br/>solder → twin ferrule"| J1(("TMC HVIN 8-60V<br/>= +36 V net"))
  XTM -->|"G1 ≈ 250 mm<br/>twin ferrule"| J2(("TMC HVIN GND"))

  linkStyle 1,3,4,5 stroke:#d62828,stroke-width:3px
  linkStyle 6 stroke:#000,stroke-width:3px
```

## Parts

- **PSU:** generic open-frame "36V 10A 360W" supply in the printed casing. Its real output is unverified: similar units give about 34–38 V. Measure it with no load before connecting anything, and leave its trim pot at the factory setting.
- **XT60:** **female** on the PSU lead (the live side), **male** on AutoLee, so no live pins are exposed. The male sits in the driver housing's end wall.
- **ON/OFF switch:** beside the XT60, in the + line.
- **E-stop:** in its own housing above the motor, in the + line after the switch. It cuts motor and logic power together. It has three solder tabs: find the NC pair with the meter ([Step 3.6](../wiring/build-order.md#step-36-fit-the-xt60-switch-and-e-stop)).

## Rules

- Use the E-stop's **normally closed (NC)** contact, so the circuit opens when it is pressed or when a wire falls off.
- The switch and the E-stop need contacts rated at least 40 V **DC** and 10 A, the PSU's maximum: AC-rated contacts break far less current on DC.
- The mains side (C14 inlet to PSU L/N/⏚) is inside the PSU casing only. Never power the PSU open, always connect protective ground, use strain relief and insulated terminals. See the [mains warning](../../README.md#-mains-voltage-warning--36-v-version).
- Calibrate again after every E-stop.

Wires: P1, P2, P3 and G1 in [cable-schedule.md](../wiring/cable-schedule.md#schedule).
