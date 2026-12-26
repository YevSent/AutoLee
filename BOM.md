# Bill of Materials

Parts for both AutoLee power versions. See [README: Two power versions](README.md#two-power-versions) for which one to build; the build tutorial is [docs/wiring/build-order.md](docs/wiring/build-order.md).

> **Support this project:** The Amazon links below are affiliate links. If you purchase through them, I earn a small commission at no extra cost to you — it's a simple way to help fund continued development of AutoLee. Thank you!

## Common Parts (both versions)

### Electronics

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 1 | WaveShare 1.47" ESP32-C6 | Touchscreen controller & UI | [Amazon.se](https://www.amazon.se/dp/B0F8B845Y6?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FC5LWVXG?tag=kldesign00-20) |
| 2 | TMC5160T Plus | Silent stepper driver with StallGuard2 (8–60 V) | [Amazon.se](https://www.amazon.se/dp/B0D5HQWW1C?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0CHFK7VBL?tag=kldesign00-20) |

### Mechanical

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 3 | NEMA 23 Stepper Motor | 2.4 Nm, 4.0 A, 57×57×82 mm, 8 mm shaft | [Amazon.se](https://www.amazon.se/dp/B091C37FJ2?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B091C37FJ2?tag=kldesign00-20) |
| 4 | Shaft Coupling | Motor-to-leadscrew (8 mm to 10 mm) | [Amazon.se](https://www.amazon.se/dp/B07CLLW7Z3?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B08QV1QN81?tag=kldesign00-20) |
| 5 | Ball Screw Kit SFU1605 250 mm | 250mm SFU1605 BK12/BF12 10 mm Shaft | [Amazon.de](https://www.amazon.de/dp/B08WRJRM22?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B09BQSWPM4?tag=kldesign00-20) |

### Controls

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 6 | On/Off Switch | Panel mount, 12 mm hole. Contacts rated at least 40 V DC and 10 A | [Amazon.se](https://www.amazon.se/dp/B07GDCNXKP?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B078KBC5VH?tag=kldesign00-20) |
| 7 | Emergency Stop | Button with a **normally closed** contact, 16 mm hole. Contacts rated at least 40 V DC and 10 A | [Amazon.se](https://www.amazon.se/dp/B0FFMTCFLK?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FFMTCFLK?tag=kldesign00-20) |

### Cooling

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 8 | Fan | 24 V, 40×40×20 mm, ≤ about 0.2 A; plug must fit the driver's 2-pin FAN header | [Amazon.se](https://www.amazon.se/dp/B00MNJD8BE?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B07B66DJYX?tag=kldesign00-20) |

### Wiring Supplies

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 9 | Silicone Wire | 18 AWG, power wiring (PSU → driver, step-downs). Red and black | [Amazon.com](https://www.amazon.com/Silicone-Electrical-Conductor-Parallel-Flexible/dp/B07FMRDP87?tag=kldesign00-20) |
| 10 | Silicone Wire | 24 AWG, flexible stranded, low-current wiring (step-downs → ESP32). Red, black and orange | [Amazon.com](https://www.amazon.com/TUOFENG-Wire-Stranded-Flexible-Silicone-Different/dp/B07G2BWBX8?tag=kldesign00-20) |
| 11 | Dupont Connector Kit + Crimping Tool | 2.54 mm connectors, housings, and ratcheting crimper | [Amazon.com](https://www.amazon.com/Crimping-Connector-Assortment-Ratcheting-0-25-1-5mm%C2%B2/dp/B0FJ8LCZ9W?tag=kldesign00-20) |
| 12 | Ferrule Connector Kit + Crimping Tool | For power and motor wires to the TMC5160 clamp terminals | [Amazon.com](https://www.amazon.com/Preciva-Hexagonal-Self-adjustable-Terminals-Connectors/dp/B0D3D65VZT?tag=kldesign00-20) |
| 12b | Insulated Fork Terminals + Female Spade Connectors (36 V version) | Forks for the PSU screw terminals (size to the terminal screw; flanged/locking type recommended). Fully insulated female spades for the C14 inlet tabs (size to the tabs, typically 4.8 or 6.3 mm) | [Amazon.se](https://www.amazon.se/dp/B0H7WBF4PW?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0DMRWTW7J?tag=kldesign00-20) |

## 36 V Version — Additional Parts (recommended)

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 13 | Power Supply | 36 V, 10 A, open frame (enclosed in printed PSU casing). **Set the input voltage selector to your mains voltage before powering up** | [Amazon.se](https://www.amazon.se/dp/B0BX2HH4LX?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0DQ87D9PT?tag=kldesign00-20) |
| 14 | IEC C14 Panel Inlet | Mains inlet for the PSU casing | [Amazon.se](https://www.amazon.se/dp/B0D4MB1321?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/Panel-Adapter-Connector-Socket-MXR/dp/B07DCXKNXQ?tag=kldesign00-20) |
| 15 | Mains Power Cable | 3-core grounded, IEC C13 plug, wall plug for your country | [Amazon.se](https://www.amazon.se/dp/B06WWBPCN8?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B072LPBVP7?tag=kldesign00-20) |
| 16 | XT60 Connector, male panel-mount | Mounts in the AutoLee as the power input. **Buy together with 16b** | [Amazon.com](https://www.amazon.com/XT60E-M-Battery-Connector-Mountable-Aircraft/dp/B0BC1TPNSK?tag=kldesign00-20) |
| 16b | XT60 Connector, female | Goes on the end of the PSU lead and plugs into the male connector (16). **Buy together with 16** | [Amazon.com](https://www.amazon.com/ELFCULB-Terminal-Connector-Battery-Portable/dp/B0C9D7YY2T?tag=kldesign00-20) |
| 17 | Step-down 36 V → 24 V (Buck A) | LM2596HVS adjustable buck module (53 V maximum input; a 35 V LM2596S is out of rating) — **must be set to 24 V before connecting loads** | [Amazon.se](https://www.amazon.se/dp/B0DK6M63YL?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0D7ZWVSFW?tag=kldesign00-20) |
| 18 | Step-down 24 V → 5 V (Buck B) | LM2596S adjustable buck module, 43.3 × 21.2 mm, set to 5.0 V | — |
| 19 | Mains-rated wire | C14 inlet → PSU L/N/⏚ inside the casing. Flexible stranded, 18 AWG, mains-rated: type and voltage rating in [cable-schedule.md: Wire gauges](docs/wiring/cable-schedule.md#wire-gauges). Either three single-core wires in brown (L), blue (N) and green/yellow (⏚), or 3-core jacketed cable (Amazon.com link, 18 AWG, 600 V): **red (L), black (N), yellow (⏚)** | [Amazon.com](https://www.amazon.com/CONEPY-Conductor-Electrical-Waterproof-Automotive/dp/B0DZXPWMLF?tag=kldesign00-20) |

> **XT60 orientation:** put the **female** XT60 on the PSU lead (the side that is live) and the **male** panel connector on the AutoLee, so no live pins are ever exposed.

## 24 V Version — Additional Parts

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 20 | Power Supply | 24 V, 5 A DC | [Amazon.se](https://www.amazon.se/dp/B0CNPMCP6F?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0BY7P38Q5?tag=kldesign00-20) |
| 21 | DC Power Jack | 2.5 mm socket | [Amazon.se](https://www.amazon.se/dp/B081CM1G4M?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B09W9SJ1B6?tag=kldesign00-20) |
| 22 | Buck Converter | 24 V → 5 V | [Amazon.se](https://www.amazon.se/dp/B07DJ5HZ7G?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0DC3N7PMY?tag=kldesign00-20) |

## Hardware (Fasteners & Inserts)

### Bolts / Screws

| Qty | Size | Used For |
|-----|------|----------|
| 15 pcs | M4 x 16mm | Motor, Motor mount, Backplane upper, Backplane lower |
| 11 pcs | M5 x 40mm | Ballscrew mounts, Sled clamp |
| 4 pcs | M5 x 25mm | Sled mount |
| 1 pcs | M4 x 20mm | Display mount |
| 4 pcs | M3 x 30mm | 24V Fan |
| 4 pcs | M3 x 5mm | TMC5160T |
| 1 pcs | M3 x 10mm | Driverhousing mounting to backplane|
| 2 pcs | M3 x 10mm | Driverhousinglid|
| 4 pcs | M2 x 5mm | Display |

### Lock Nuts

| Qty | Size | Used For |
|-----|------|----------|
| 3 pcs | M5 Lock nut | Sled clamp |
| 4 pcs | M3 Lock nut | 24V Fan |

### Heat Inserts

| Qty | Size | Used For | Link |
|-----|------|----------|------|
| 16 pcs | M4 Heat insert | Motor, Motor mount, Backplane upper, Backplane lower, Display mount | [Amazon.se](https://www.amazon.se/dp/B09MTTC7S9?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FCXXW62N?tag=kldesign00-20) ¹ |
| 8 pcs | M5 Heat insert | Ballscrew mount | [Amazon.se](https://www.amazon.se/dp/B07YSVXWS8?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FCXXW62N?tag=kldesign00-20) ¹ |
| 5 pcs | M3 Heat insert | TMC5160T mount, Driverhousing to backplane | [Amazon.se](https://www.amazon.se/dp/B08BCRZZS3?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FCXXW62N?tag=kldesign00-20) ¹ |

> ¹ The US link is a bundle kit that includes M3, M4, and M5 inserts.

### Also needed

Not counted in the tables above:

| Qty | What | Used For |
|-----|------|----------|
| 1 | Lee APP press | The machine you convert |
| — | PLA filament, black and red | Printed parts. The slicer shows how much |
| 3 pcs | M4 washer, about 12 mm wide | Motor mount to Frame-Top |
| 6 pcs | M5 screws for the ball nut's 5.5 mm flange holes, length to fit your bracket | Ball nut to its bracket |
| 2 pcs | Screws for 3 mm holes | Panel XT60 to the driver housing |
| 2 pcs | Screws for 8 mm holes, size not known | Frame-Bottom to the press's base |
| 4 pcs | M5 washer, 1 mm thick | BK12 to Frame-Top |
| 4 + 4 + 1 pcs | M5 x 30mm, M3 x 6mm, M4 x 12mm | Shorter screws for the BF12, the two step-downs (36 V version) and the display mount: [Screw lengths to check](docs/open-questions.md#screw-lengths-to-check) |
| 2 + 2 pcs | M3 screws and M3 heat inserts (36 V version) | PSU casing lid |
| 2 + 2 pcs | M3 screws and M3 heat inserts (36 V version) | C14 inlet to the PSU casing lid |
| 2 pcs + spares | Twin ferrules, 2 × 18 AWG (36 V version) | HVIN terminals ([mm² sizes](docs/wiring/cable-schedule.md#wire-gauges)); the ferrule kit may not include them |
| 1 set | Logic harness housing and leads | [logic-harness.md: Parts](docs/wiring/logic-harness.md#parts) |
| — | Solder, flux, heat-shrink | XT60 and converter pads |

### 36 V Version — Additional Fasteners

The 36 V version uses the same hardware as above (the XT60 mount replaces the DC jack mount), plus:

| Qty | Size | Used For |
|-----|------|----------|
| 2 pcs | M3 x 8mm | 36 V → 24 V step-down |
| 2 pcs | M3 Heat insert | 36 V → 24 V step-down |
| 2 pcs | M3 x 8mm | 24 V → 5 V step-down (Buck B) |
| 2 pcs | M3 Heat insert | 24 V → 5 V step-down (Buck B); needs the redesigned housing, `model/freecad/AutoLee-DriverHousing-BuckB.FCStd` |
