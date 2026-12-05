# Printing on the Bambu Lab X2D: bed fit

The project file (`model/AutoLeeConcept-v1.32-36v.3mf`) was saved for a **Bambu Lab H2S** (340 × 320 mm bed). The parts will be printed on a **Bambu Lab X2D** (256 × 256 mm bed), so every plate was checked against the smaller bed.

> **Status:** computed from the 3MF meshes and the official Bambu Studio printer profiles. Nothing was sliced. Slice each plate once on the X2D preset before printing. See [Recommendations](#recommendations).

## Result

All 11 plates fit on the X2D. Three things need doing first:

1. **Plate 9 (backplane) must be re-centred.** It only fits diagonally and overhangs the bed as saved.
2. **The prime towers on plates 6 and 9 must be moved** (or removed, which is untested; see below). Both are saved at H2S positions that fall off the X2D bed.
3. **The red parts must go on the auxiliary nozzle** (plates 6 and 9).

## What the project file is set up for

| Setting | Value in the file |
|---|---|
| Printer / process | Bambu Lab H2S 0.4 nozzle, `0.20mm Standard @BBL H2S` |
| Plate type | Textured PEI, no per-plate overrides |
| Filament in the file | Bambu PLA **Matte** (black and red) |
| Object settings | 6 walls, 30 % gyroid infill, supports only where painted, auto brim 5 mm, 60 mm prime tower |
| Print order | By layer |
| Two-colour plates | Plate 6 (E-STOP housing, button labels) and plate 9 (backplane, "AUTOLEE" lettering). Only these two build a prime tower |

## Printer comparison

From the Bambu Studio profiles (`resources/profiles/BBL/machine/` in the BambuStudio repository):

| | H2S | X2D |
|---|---|---|
| Bed (X × Y) | 340 × 320 | **256 × 256** |
| Max height | 340 | **261** (main nozzle); 260 on the published spec sheet |
| Second nozzle | none | Auxiliary nozzle: **X 20.5–256 only, max height 256** |
| Excluded bed areas | none | none |
| Default plate | Textured PEI | Textured PEI |

The X2D needs a current-generation **256 × 256 mm** plate. Plates from the H2 series (340 × 320) do not fit it, and the X2D FAQ is reported to exclude first-generation plates. Bambu's site refused automated access, so the FAQ itself was not read.

## Filament: Bambu PLA instead of PLA Matte

The project owner will print with **Bambu PLA, not PLA Matte**. This is assumed to mean **Bambu PLA Basic**, which is also the X2D's default filament profile.

| | Value |
|---|---|
| Preset | `Bambu PLA Basic @BBL X2D 0.4 nozzle` |
| Nozzle | 220 °C (initial layer 220 °C) |
| Textured PEI bed | 55 °C (initial layer 55 °C) |
| Compatible printer | X2D 0.4 nozzle |

These temperatures are the same as the Matte preset in the file, so the plate and temperature settings do not change. The preset's max volumetric speed differs from Matte's; Bambu Studio applies it when you switch.

Colours are not set by the preset. The file uses black (`#191919`) and red (`#DE4343`); pick the matching PLA colours in the AMS or on the nozzles.

## Plate-by-plate fit

Footprints are measured from the meshes and their placement on each plate, with the 45° rotations applied. The last column is the gap to the bed edge on each side when the plate is centred, after a 5 mm brim.

| Plate | Part | Footprint (mm) | Height (mm) | Gap per side with brim (mm) |
|---|---|---|---|---|
| 1 | Frame – Bottom | 101.5 × 101.5 | 43.5 | 72 |
| 2 | Frame – Top | 151.3 × 151.3 | 85.6 | 47 |
| 3 | Motor mount | 108.6 × 108.6 | 32.0 | 69 |
| 4 | Controlpanel mount | 47.6 × 46.0 | 51.7 | 99 |
| 5 | Sled (2 parts) | 159.6 × 66.6 | 62.9 | 43 / 90 |
| 6 | E-STOP Housing | 96.7 × 96.7 | 145.0 | 75 |
| 7 | DriverHousing 36v | 154.9 × 154.9 | 53.0 | 46 |
| 8 | DriverHousingLid 36v (printed standing) | 82.3 × 82.3 | 162.6 | 82 |
| **9** | **Frame – Backplane 36v** | **236.6 × 236.6** | 25.0 | **4.7** |
| 10 | 36v PSU Enclosure (printed standing) | 120.9 × 120.9 | **230.0** | 62; **31 mm** of height left |
| 11 | 36v PSU Enclosure Lid | 120.9 × 120.9 | 26.0 | 62 |

Plates 1–8, 10 and 11 land inside the X2D bed as saved. Only plate 9 does not.

## Things to fix or watch

1. **Backplane (plate 9) fits only diagonally.** The part is 64.5 × 270 mm, longer than the 256 mm bed. At 45° it takes 236.6 mm each way, leaving 9.7 mm per side (4.7 mm with a 5 mm brim). If auto-arrange rotates it to 0° or 90°, it no longer fits. A brim wider than about 9 mm will not fit either; use mouse ears if the corners lift.
2. **Backplane position.** As saved around the H2S centre (170, 160), it reaches X 288 and Y 278. Move it to the bed centre (128, 128).
3. **Prime towers.** Saved positions are (165, 250) on most plates and (229.7, 107.1) on plate 9. A 60 mm tower there runs past the X2D bed on both. On plate 9, once centred, the only room for a 60 mm tower is the front-right or back-left corner (about 118 mm square each). The other two corners have only 30–41 mm. Plate 6 has 85–102 mm free in every corner.
4. **PSU enclosure height.** 230 mm leaves 31 mm of headroom on the X2D, against 110 mm on the H2S. It stands on a narrow 61.5 × 117.5 mm base, so it is the part most likely to wobble.
5. **Stored filament presets.** The file also carries three leftover project filament presets based on the X1C (from AutoLeeConcept v1.7 and v1.8). They are not used by the active filament, so nothing custom is lost by switching.

## Red parts on the auxiliary nozzle (required on the X2D)

On the X2D the red parts of both two-colour plates are printed with the **auxiliary nozzle** and the black parts with the main nozzle, so each nozzle keeps one filament. Both sets of red parts sit inside the auxiliary nozzle's reach:

| Plate | Red parts, X range when centred (mm) | Red parts, height (mm) |
|---|---|---|
| 6 | 86–120 | 112–119 |
| 9 | 68–192 | 9–10 |

Both are within X ≥ 20.5 and height ≤ 256, so the assignment is possible. Keep the backplane centred so its lettering (X 68–192) stays well inside the X ≥ 20.5 limit.

### Can the prime tower be removed?

**Not established.** What is known:

- The X2D process profile (`0.20mm Standard @BBL X2D`) does not force a tower. It only sets tower brim width and interface options, so the tower is an ordinary setting in Process > Prime Tower.
- No Bambu statement was found on whether a tower is needed when each nozzle prints one filament. The evidence is forum posts only. Most say to keep it, because the nozzle oozes during switches and needs to build pressure, and one says the auxiliary Bowden nozzle needs more time to build pressure than a direct-drive one. One user disables it on an H2D when a perfect finish isn't needed, and another says the cost is a rougher finish. None of them cover small two-colour lettering.
- The Bambu wiki page on nozzle clumping detection could not be read, so whether that feature forces a tower is unknown.

For this project the question matters mainly on plate 9, where the tower competes with the backplane for space. Its red lettering is only 1 mm thick (Z 9–10), so any ooze problem is limited to those layers. Plate 6 has room for a tower anyway.

Treat tower removal as a test, not a given: slice plate 9 with the tower off, check the preview for the nozzle-switch moves, and print it. Keep the tower if the lettering or the layers around it come out stringy or blobby.

## Recommendations

1. **Switch the presets.** In Bambu Studio, change the printer to **Bambu Lab X2D 0.4 nozzle**, the process to **0.20mm Standard @BBL X2D**, and the filament to **Bambu PLA Basic @BBL X2D 0.4 nozzle**. Update Bambu Studio if the X2D is not listed.
2. **Plate 9:** centre the backplane at (128, 128) and keep it at 45°. Arrange with auto-rotate off, or set the position by hand.
3. **Plates 6 and 9:** keep the prime tower for the first prints and drag it into a free corner. On plate 9 that means front-right or back-left.
4. **Required:** assign the red parts to the X2D's auxiliary nozzle and the black parts to the main nozzle (see the section above).
5. **Optional test:** try plate 9 with the prime tower off (see "Can the prime tower be removed?"). This is unverified; fall back to step 3 if the print is rough.
6. **Plate type:** keep Textured PEI (the 256 mm version) at 55 °C. Nothing else depends on the plate type.
7. **Final check:** slice every plate once on the X2D preset and look for "outside printable area" and prime tower warnings, especially on plates 6, 9 and 10. Nothing here has been sliced yet.

## Sources

- [Bambu Studio printer profiles (GitHub)](https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL/machine): bed size, height and nozzle reach for both printers
- [Bambu Studio filament profiles (GitHub)](https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL/filament): PLA Basic temperatures
- [Bambu Lab X2D FAQ](https://bambulab.com/en-us/x2d/faq): plate compatibility, known only from search summaries
- [GoodPrints3D: X2D bed size and build volume](https://www.goodprints3d.com/blogs/3d/bambu-lab-x2d-build-plate-size-and-build-volume-what-you-actually-get)
