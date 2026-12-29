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
| Controlpanel mount | 30 × 61.3 × 45.3 | Holds the display. 4 × Ø2.0 mm holes for the board's M2×5 screws, 1 × Ø3.4 mm hole for the M4×12 into Frame-Top (drill it to 4.5 mm). No heat inserts in the mount: its one insert is in Frame-Top ([Step 6.7](../wiring/build-order.md#step-67-fit-the-display-and-the-controlpanel-mount)) |
| 36v PSU Enclosure | 117.5 × **230** × 61.5 | Separate box for the PSU and the C14 inlet |
| 36v PSU Enclosure Lid | 117.5 × 26 × 55.5 | |

**Redesigned driver housing:** the 3MF's housing has no mounting bosses for Buck B, and Buck A's are 29.1 × 15.5 mm apart. [`AutoLee-DriverHousing-BuckB.FCStd`](../../model/freecad/AutoLee-DriverHousing-BuckB.FCStd) spaces them 30 × 16 mm, like the boards' holes, and adds Buck B's 21.75 mm above. Buck B sits on them [turned round](../components/power-conversion.md#buck-b-is-turned-round). To print: [`AutoLee-DriverHousing-BuckB.3mf`](../../model/freecad/AutoLee-DriverHousing-BuckB.3mf), a Bambu Studio project for a Bambu Lab X2D and PLA Matte, 6 walls, 30% infill. Posts, holes up to about Ø12 mm and the first layer's walls print at 30 mm/s.

**PSU lead clamp (added):** holds the 36 V lead inside the PSU casing's lid, 24.6 × 9.6 × 6.5 mm. It uses the two insert holes beside the lead's slot. To print, flat and without supports: [`AutoLee-PSU-Lead-Clamp.3mf`](../../model/freecad/AutoLee-PSU-Lead-Clamp.3mf). Built by [`build_psu_lead_clamp.py`](../../tools/build_psu_lead_clamp.py).

**Case feeder parts (added, optional):** feed 9 mm cases from a Dillon case feeder standing beside the press into Lee's case slider. Not printed or tried yet.

| Part | What it does | Files |
|---|---|---|
| Drop block | Bolts to the press base with Lee's ¼-20 support bolt ([parts](../../BOM.md#case-feeder-link-optional)) and drops the cases into the slider. Takes an 18 mm tube. Its nut channel needs supports | [`3mf`](../../model/freecad/AutoLee-CaseFeeder-DropBlock.3mf), [`FCStd`](../../model/freecad/AutoLee-CaseFeeder-DropBlock.FCStd) |
| Spring adapters, top and bottom | Join a steel spring tube (15 mm outside, 1.4 mm wire) to the Dillon tube (18 mm outside, 14 mm inside) and to the drop block. Need 3 cable ties, up to 5 mm wide; no supports | [`3mf`](../../model/freecad/AutoLee-CaseFeeder-SpringAdapters.3mf), [`FCStd`](../../model/freecad/AutoLee-CaseFeeder-SpringAdapters.FCStd), [`build_casefeed_spring_adapters.py`](../../tools/build_casefeed_spring_adapters.py) |

The Dillon tube must be fixed at the feeder, because the spring hangs from it. That holder isn't designed yet.
