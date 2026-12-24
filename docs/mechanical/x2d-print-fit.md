# Printing on the Bambu Lab X2D

The project file is saved for a **Bambu Lab H2S** (340 × 320 mm bed). All 11 plates also fit the **X2D** (256 × 256 mm, 261 mm high) once you make the changes below.

> **Status:** computed from the meshes and Bambu Studio's printer profiles. Nothing was sliced.

## Recommendations

1. **Presets:** printer **Bambu Lab X2D 0.4 nozzle**, process **0.20mm Standard @BBL X2D**, filament **Bambu PLA Basic @BBL X2D 0.4 nozzle** (nozzle 220 °C, Textured PEI at 55 °C). Pick black and red in the AMS.
2. **Plate 9 (backplane):** centre it at (128, 128) and keep it at 45°. It fits only diagonally, so turn auto-rotate off. A brim wider than 9 mm won't fit; use mouse ears if the corners lift.
3. **Prime towers on plates 6 and 9:** drag them onto the bed. On plate 9 only the front-right and back-left corners have room.
4. **Red parts on plates 6 and 9:** assign them to the auxiliary nozzle and the black parts to the main nozzle. The auxiliary nozzle reaches only X ≥ 20.5 mm, so keep both plates centred.
5. **Plate 10 (PSU enclosure)** is 230 mm tall on a narrow base, the most likely to wobble.
6. **Slice every plate once** and look for "outside printable area" and prime tower warnings.

The file's own object settings stay as they are: 6 walls, 30 % gyroid, painted supports, 5 mm brim.

**Printing plate 9 without a prime tower** is untested. If you try it, check the lettering for stringing or blobs, and go back to the tower if you see any.

## Plate-by-plate fit

The gap is the space left on each side of the centred plate, after a 5 mm brim.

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

## Sources

- Bambu Studio [printer](https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL/machine) and [filament](https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL/filament) profiles
- [GoodPrints3D: X2D build volume](https://www.goodprints3d.com/blogs/3d/bambu-lab-x2d-build-plate-size-and-build-volume-what-you-actually-get)
