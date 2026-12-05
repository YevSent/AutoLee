# Power entry: PSU, XT60, ON/OFF switch, E-stop

Source: `README.md` (36 V version) and the wiring diagram.

## Chain

```mermaid
flowchart LR
  AC["230 V mains<br/>C14 inlet"] --> PSU["36 V 10 A PSU<br/>open frame, in printed casing"]
  PSU -->|"18 AWG lead"| XTF["XT60 female<br/>on PSU lead"]
  XTF --> XTM["XT60 male<br/>panel mount on AutoLee"]
  XTM -->|"P1 +"| SW["ON/OFF toggle"]
  SW -->|"P2"| ES["E-stop (NC)"]
  ES -->|"P3 · fork → twin ferrule"| J1(("TMC HVIN 8-60V<br/>= +36 V net"))
  XTM -->|"G1 · twin ferrule"| J2(("TMC HVIN GND"))

  linkStyle 1,3,4,5 stroke:#d62828,stroke-width:3px
  linkStyle 6 stroke:#000,stroke-width:3px
```

## Parts

- **PSU:** "36V 10A Power Supply 360W AC 110-220V to DC 36V 10Amp", a generic open-frame supply enclosed in the printed PSU casing. Set the input-voltage selector to your mains (230 V Europe, 110 V US) before first power-on.
  - **Real output is unverified.** Supplies of this type (S-360-36 style) usually have an output trim pot. One S-360-36 approval sheet shows an output range of 34.28–37.8 V (tolerance or adjust range unclear); a Mean Well S-350-36 spec copy shows 32–40 V adjust in a jumbled table. Neither is confirmed for your unit.
  - **Measure the no-load voltage** with a multimeter before connecting anything. Expect about 34–38 V, well inside Buck A's input rating ([power-conversion.md](power-conversion.md#input-rating-lm2596hvs-53-v-maximum)).
  - **Leave the PSU's trim pot at its factory setting.** Buck A doesn't need a lower supply voltage, and the README forbids running the PSU open. If the supply voltage ever changes, re-run Auto SG.
- **XT60:** the **female** goes on the PSU lead (the live side) and the **male** is the panel connector on AutoLee, so no live pins are exposed.
- **ON/OFF switch and E-stop:** in series on the + supply line only. The E-stop cuts all power: motor and logic (`README.md:134`).

## Rules

- Use the E-stop's **normally closed (NC)** contact so the circuit opens when pressed (or when a wire falls off).
- Check the switch and E-stop **DC** voltage/current ratings. Contacts rated in AC volts break far less current on DC; 36 V at several amps is the motor-start case.
- The mains side (C14 inlet to PSU L/N/PE) is inside the PSU casing only. Never power the PSU open, always connect protective earth, use strain relief and insulated terminals. See the mains warning in the main `README.md`.
- Calibration is not saved across power cycles, so after an E-stop you must calibrate again.

## Wires

P1, P2, P3 (+36 V path) and G1 (return) are in [../wiring/cable-schedule.md](../wiring/cable-schedule.md); terminals are in [../wiring/terminations.md](../wiring/terminations.md): XT60 solder cups, fork terminals on the switch and E-stop, twin ferrules on the driver's HVIN terminals. Route G1 alongside P1–P3 rather than round the top of the machine as the diagram draws it.

## 3MF note

The 36 V 3MF includes the PSU enclosure (230 × 117.5 × 61.5 mm) and lid, an E-STOP housing and a control-panel mount. The PSU enclosure is separate from the backplane, so the PSU → XT60 lead is an external cable; see [../mechanical/3d-model-parts.md](../mechanical/3d-model-parts.md).
