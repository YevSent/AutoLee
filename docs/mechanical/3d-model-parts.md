# 3D model: parts and what they imply for routing

Source: `AutoLeeConcept-v1.32-36v.3mf` (now in `model/`), unpacked and measured from vertex bounding boxes.

## What the file is

Eleven build plates, each holding printable parts. Placements and rotations in the file are positions on the print beds, not assembly positions. There is no assembled geometry, so **routed wire lengths cannot be measured from it**. Part sizes can.

## Parts (36 V build)

| Plate | Part | Size (mm) | Notes |
|---|---|---|---|
| Frame – Backplane 36v | backplane | 64.5 × **270** × 25 | The 1 mm solids are the "AUTOLEE" lettering |
| DriverHousing 36v | driver housing | 60 × **160** × 53 | Fan opening at one end (the fan mounts inside, on the floor), one round cable hole beside it, an extra rectangular slot and bosses near the fan end, open slot at the opposite end |
| DriverHousingLid 36v | lid | 62.4 × 162.6 × 55 | |
| 36v PSU Enclosure | PSU casing | 117.5 × **230** × 61.5 | Holds the open-frame 36 V PSU and the C14 inlet |
| 36v PSU Enclosure Lid | PSU casing lid | 117.5 × 26 × 55.5 | |
| E-STOP Housing | switch/E-stop housing | 60 × 145 × 100 | Three square holes on the front, a round hole on an angled face. Its open bottom slides over the motor and sits on the motor mount |
| Controlpanel mount | likely display mount | 30 × 61.3 × 45.3 | Not confirmed as the display mount |
| Motor mount | motor mount | 64.5 × 32 × 91 | |
| Frame – Top | top frame | 64.5 × 118 × 101 | |
| Frame – Bottom | base | 64.5 × 43.5 × 83 | |
| Sled | bottom / top | 84.8 × 7.5 × 36 / 84.8 × 43.3 × 46 | |

Axes are as exported in the 3MF object frame, so which dimension is "length" is as listed, not necessarily the assembled orientation.

## 36 V-specific parts

- **Driver housing is 160 mm long.** Its preview shows an extra rectangular slot and bosses near the fan end. The BOM says the 36→24 V buck mounts with 2 × M3 screws into 2 × M3 heat inserts, so the buck most likely sits inside this housing. This is an inference, not stated anywhere. Buck B mounts on the back plate directly above Buck A, also with 2 × M3 inserts. The 3MF's housing has no bosses for them; [`model/freecad/AutoLee-DriverHousing-BuckB.FCStd`](../../model/freecad/AutoLee-DriverHousing-BuckB.FCStd) is the redesigned housing that adds them (Buck A's bosses copied 22.75 mm higher).
- **Separate PSU enclosure** (230 × 117.5 × 61.5 mm) with its own lid. The PSU is not on the backplane, so the 36 V lead from PSU to the AutoLee XT60 is an external cable whose length depends on where you place the enclosure.

## Implications for wiring

- **Backplane is 270 mm long.** The driver housing now takes 160 mm of it, leaving about 110 mm.
- **Driver housing interior is at most 160 × 60 mm.** If Buck A and Buck B (LM2596-type boards, size not confirmed) sit inside (likely for Buck A, unconfirmed for Buck B), power jumpers inside the housing need only about 100–150 mm.
- **Motor → driver is bounded** by the backplane length plus the motor's ~80 mm. The 450 mm start cut in [../wiring/cable-schedule.md](../wiring/cable-schedule.md) is an upper bound; about 350 mm is a safer start.
- **PSU → XT60 lead (18 AWG)** is external and not bounded by the model. Choose it for your bench layout; 0.5–1.0 m is typical.
- **Housing cable openings:** the 36 V housing has one round hole beside the fan and one slot at the opposite end. Which wires use which opening is not defined in the file.

## What would give measured lengths

See [../open-questions.md](../open-questions.md).
