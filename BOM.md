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
| 12c | Logic harness plug, 1 + 1 spare | **Female** ZH 1.5 mm 12-pin plug (JST ZHR-12 housing, SZH-002T-P0.5 contacts, or compatible) with 26 AWG leads, for the driver's 12-pin connector. Leads **at least 370 mm, or 420 mm with the 300 mm screw**: the common 300 mm sets are too short and have to be [extended](docs/wiring/logic-harness.md#length). Cable sets can come as male/female pairs: the male half doesn't fit the driver. Don't go by the wire colors: [logic-harness.md: Parts](docs/wiring/logic-harness.md#parts) | — |

## 36 V Version — Additional Parts (recommended)

| # | Component | Specs | Link |
|---|-----------|-------|------|
| 13 | Power Supply | 36 V, 10 A, open frame (enclosed in printed PSU casing). **Set the input voltage selector to your mains voltage before powering up** | [Amazon.se](https://www.amazon.se/dp/B0BX2HH4LX?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0DQ87D9PT?tag=kldesign00-20) |
| 14 | IEC C14 Panel Inlet | Mains inlet for the PSU casing | [Amazon.se](https://www.amazon.se/dp/B0D4MB1321?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/Panel-Adapter-Connector-Socket-MXR/dp/B07DCXKNXQ?tag=kldesign00-20) |
| 15 | Mains Power Cable | 3-core grounded, IEC C13 plug, wall plug for your country | [Amazon.se](https://www.amazon.se/dp/B06WWBPCN8?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B072LPBVP7?tag=kldesign00-20) |
| 16 | XT60 Connector, **male, panel type** with a screw ear on each side (XT60E-M or XT60E1-M), 1 pc | Mounts in the AutoLee as the power input. A plain XT60 can't be screwed to the housing. **Buy together with 16b** | [Amazon.com](https://www.amazon.com/XT60E-M-Battery-Connector-Mountable-Aircraft/dp/B0BC1TPNSK?tag=kldesign00-20) |
| 16b | XT60 Connector, **female, cable type** without ears (XT60-F, or XT60H-F with a cap), 1 pc | Goes on the end of the PSU lead and plugs into the male connector (16). **Buy together with 16** | [Amazon.com](https://www.amazon.com/ELFCULB-Terminal-Connector-Battery-Portable/dp/B0C9D7YY2T?tag=kldesign00-20) |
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
| 1 pcs | M4 x 12mm | Controlpanel mount (holds the display) to Frame-Top ([not M4 x 20mm](docs/open-questions.md#screw-lengths-to-check)) |
| 4 pcs | M3 x 30mm | 24V Fan |
| 4 pcs | M3 x 5mm | TMC5160T |
| 1 pcs | M3 x 8mm, **countersunk** | Driver housing to the backplane, at the bottom |
| 2 pcs | M4 x 20mm, **countersunk** | Driver housing, at the top, through the backplane into Frame-Top ([why](docs/open-questions.md#mechanical)) |
| 2 pcs | M3 x 10mm | Driverhousinglid|
| 4 pcs | M2 x 5mm | Display to the Controlpanel mount, into the board's own brass threads, no heat inserts |

### Lock Nuts

| Qty | Size | Used For |
|-----|------|----------|
| 3 pcs | M5 Lock nut | Sled clamp |
| 4 pcs | M3 Lock nut | 24V Fan |

### Heat Inserts

**Buy by the outside diameter, not only the thread:** the same thread is sold in several outside diameters, and one that is too thin drops straight into the hole.

| Qty | Thread | Outside Ø | Length | Holes in the prints | Used For | Link |
|-----|--------|-----------|--------|---------------------|----------|------|
| 16 pcs | M4 | **6 mm** | about 8 mm | Ø5.5–5.7 mm (Controlpanel mount: Ø6.1 mm, [glue that one](docs/wiring/build-order.md#step-31-fit-the-heat-inserts)) | Frame-Top (8, one of them in the front for the Controlpanel mount), Frame-Bottom (4), Motor mount (4) | [Amazon.se](https://www.amazon.se/dp/B09MTTC7S9?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FCXXW62N?tag=kldesign00-20) ¹ |
| 8 pcs | M5 | **about 7 mm** | up to 9.5 mm | Ø6.5 mm | Frame-Top (4), Frame-Bottom (4), for the ball screw's BK12 and BF12 | [Amazon.se](https://www.amazon.se/dp/B07YSVXWS8?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FCXXW62N?tag=kldesign00-20) ¹ |
| 7 pcs | M3 | **5 mm** | up to 5 mm | Ø4.1–4.3 mm | Driver housing (4 for the driver, 2 for its lid), Backplane (1) | [Amazon.se](https://www.amazon.se/dp/B08BCRZZS3?tag=kldesign-21) · [Amazon.com](https://www.amazon.com/dp/B0FCXXW62N?tag=kldesign00-20) ¹ |

**The 36 V version needs 17 of the M3 inserts:** 10 more, 4 for the step-downs and 6 for the PSU casing's lid ([listed below](#36-v-version--additional-fasteners)).

> ¹ The US link is a bundle kit that includes M3, M4, and M5 inserts.
>
> The outside diameters in the linked kits are not confirmed: compare the listing with the table before you order. Hole sizes are measured on the 3MF.

### Also needed

Not counted in the tables above:

| Qty | What | Used For |
|-----|------|----------|
| 1 | Lee APP press | The machine you convert |
| — | PLA filament, black and red | Printed parts. The slicer shows how much |
| 3 pcs | M4 washer, about 12 mm wide | Motor mount to Frame-Top |
| — | Lithium grease, a little | Ball screw |
| 1 pcs | M6 grease nipple, 45°, **optional** | Ball nut. Some kits include it |
| 6 pcs | M5 screws for the ball nut's 5.5 mm flange holes, length to fit your bracket | Ball nut to its bracket |
| 2 pcs | M2.5 x 8mm, socket head | Panel XT60 to the driver housing, into the nuts in its ears. No nuts in yours: M2.5 x 12mm and 2 M2.5 nuts |
| 2 or 3 pcs | Screws for 8 mm holes, size not known | Frame-Bottom to the press's base ([open question](docs/open-questions.md#mechanical)) |
| 4 pcs | M5 washer, 1 mm thick | BK12 to Frame-Top |
| 4 pcs | M5 x 30mm | Shorter screws for the BF12: [Screw lengths to check](docs/open-questions.md#screw-lengths-to-check) |
| 2 pcs + spares | Twin ferrules, 2 × 18 AWG (36 V version) | HVIN terminals ([mm² sizes](docs/wiring/cable-schedule.md#wire-gauges)); the ferrule kit may not include them |
| — | Solder, flux, desoldering wick, heat-shrink | XT60, E-stop tabs and converter pads |

### 36 V Version — Additional Fasteners

The 36 V version uses the same hardware as above (the XT60 mount replaces the DC jack mount), plus:

| Qty | Size | Used For |
|-----|------|----------|
| 2 pcs | M3 x 6mm | 36 V → 24 V step-down |
| 2 pcs | [M3 heat insert, Ø5 mm](#heat-inserts) | 36 V → 24 V step-down |
| 2 pcs | M3 x 6mm | 24 V → 5 V step-down (Buck B) |
| 2 pcs | M3 x 8mm, **countersunk** | PSU casing's lid, one through each side of the casing |
| 2 pcs | [M3 heat insert, Ø5 mm](#heat-inserts) | PSU casing's lid, in its side tabs |
| 2 pcs | M3 x 10mm, head to suit the inlet, usually countersunk | C14 inlet to the PSU casing's lid |
| 2 pcs | [M3 heat insert, Ø5 mm](#heat-inserts) | PSU casing's lid, beside the C14 opening |
| 2 pcs | M3 x 10mm, socket head | Clamp for the 36 V lead, inside the PSU casing's lid. Print the clamp: [AutoLee-PSU-Lead-Clamp.3mf](model/freecad/AutoLee-PSU-Lead-Clamp.3mf) |
| 2 pcs | [M3 heat insert, Ø5 mm](#heat-inserts) | PSU casing's lid, inside, for the clamp |
| 2 pcs | [M3 heat insert, Ø5 mm](#heat-inserts) | 24 V → 5 V step-down (Buck B); needs the redesigned housing, [AutoLee-DriverHousing-BuckB.3mf](model/freecad/AutoLee-DriverHousing-BuckB.3mf) |

### Case Feeder Link (optional)

For the [printed parts](docs/mechanical/3d-model-parts.md) that feed 9 mm cases from a Dillon case feeder into Lee's case slider:

| Qty | What | Used For |
|-----|------|----------|
| 1 pc | ¼-20 support bolt, comes with Lee's tube support | Drop block to the press's base, from below |
| 3 pcs | ¼-20 nut, 7/16" across flats | One above the press's base, one in the drop block's channel, one on top |
| 1 pc | ¼" washer | Under the top nut |
| 3 pcs | Cable tie, up to 5 mm wide | Spring adapters |
| 1 pc | Steel spring tube, 15 mm outside, 1.4 mm wire, 1000 mm long, touching coils | From the Dillon tube to the drop block. Cut to length |
