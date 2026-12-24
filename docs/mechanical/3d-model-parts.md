# 3D model: printed parts

Measured from `model/AutoLeeConcept-v1.32-36v.3mf`. The file holds 11 print plates, not an assembly, so part sizes can be measured but wire lengths can't.

| Part | Size (mm) | Notes |
|---|---|---|
| Frame – Backplane 36v | 64.5 × **270** × 25 | "AUTOLEE" lettering is a separate 1 mm solid |
| Frame – Top | 64.5 × 118 × 101 | |
| Frame – Bottom | 64.5 × 43.5 × 83 | |
| Motor mount | 64.5 × 32 × 91 | |
| Sled, bottom and top | 84.8 × 7.5 × 36 and 84.8 × 43.3 × 46 | |
| DriverHousing 36v | 60 × **160** × 53 | End wall: fan opening, 12 mm hole for the ON/OFF switch, keyed slot for the XT60. Open slot at the other end |
| DriverHousingLid 36v | 62.4 × 162.6 × 55 | |
| E-STOP Housing | 60 × 145 × 100 | Slides over the motor onto the motor mount. 16 mm hole for the E-stop |
| Controlpanel mount | 30 × 61.3 × 45.3 | Display mount |
| 36v PSU Enclosure | 117.5 × **230** × 61.5 | Separate box for the PSU and the C14 inlet |
| 36v PSU Enclosure Lid | 117.5 × 26 × 55.5 | |

**Redesigned driver housing:** the 3MF's housing has no mounting bosses for Buck B. [`AutoLee-DriverHousing-BuckB.FCStd`](../../model/freecad/AutoLee-DriverHousing-BuckB.FCStd) adds them, 22.75 mm above Buck A's.
