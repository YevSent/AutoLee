# Adopting a 300 mm SFU1605 ball screw (X2D build)

The BOM calls for a 250 mm SFU1605 BK12/BF12 kit (`BOM.md:22`), which is hard to buy; 200 mm and 300 mm kits are common. This plan uses a **300 mm kit, uncut**, by putting all of the extra length (Δ = 50 mm, from the kit drawing; see Step 0) into **one reprinted part, Frame-Top**. Everything else stays as it is: the 270 mm backplane, every other printed part, the fasteners and the firmware.

> **Status:** plan only. Geometry is measured from the meshes in `model/AutoLeeConcept-v1.32-36v.3mf`. Frame-Top v2 exists only as a FreeCAD model (`model/freecad/`, Δ = 50 mm). Nothing has been sliced or printed. Figures below use Δ = 50 mm (Step 0).

## Why Frame-Top, and not a longer backplane

- **A 320 mm backplane does not print in one piece on the X2D.** The bed is 256 × 256 mm. The longest 64.5 mm wide part that fits, diagonally and without a brim, is 297.5 mm. A two-piece backplane would put a joint in the part that keeps the two screw supports in line, which is risky for a ball screw.
- **Frame-Top carries everything that has to move.** The BK12 (fixed support), the coupler and the motor mount sit on its top arm. Its bottom, the post clamp, bolts onto the tops of the Lee APP's guide posts and does not move.
- **Frame-Bottom and the BF12 stay put.** The nut, sled and press stroke are therefore unchanged too. The extra 50 mm of screw sits above the top of the nut's travel.

## Step 0: extra length from the kit drawing

Δ is how much longer the 300 mm screw's thread is than the 250 mm screw's. The kit drawing ([SFU1605 ball screw 300mm.jpg](img/SFU1605%20ball%20screw%20300mm.jpg)) gives every dimension it depends on, so nothing needs measuring.

![Δ from the kit drawing: the ends take 65 mm, so the thread T is 235 mm on the 300 mm kit and 185 mm on the 250 mm kit; Δ = T − 185 = 50 mm](img/ballscrew-300mm-delta.svg)

- **End machining (from the drawing).** A Ø10 × 15 motor end, then the Ø12 × 39 BK12 journal (M12×1 over its outer 14 mm), and a Ø10 × 11 BF12 end with the circlip groove 8 mm from the shoulder. The 250 mm kit is machined the same way, so the ends take 65 mm on both.
- **Thread T, shoulder to shoulder.** 300 − 65 = **235 mm**, against 185 mm on the 250 mm kit.
- **Δ = T − 185 = 50 mm.** Only T matters: the BK12 clamps against the thread's top shoulder, and the BF12 bearing sits against its bottom shoulder. Both supports are the same parts as in the 250 mm kit. With Δ = 50, every part therefore sits in the same place relative to the BK12 and BF12 as in the stock build.

**Tolerance.** The BF12 is the floating support: its 6000ZZ bearing, 8 mm wide, is not clamped axially in the 20 mm housing, so the frame has a window rather than one exact size. The stock build puts the BF12 bearing 3.3 mm above the bottom of the housing and 8.7 mm below the top. So any Δ from 46.7 to 58.7 mm keeps the bearing inside the housing, which absorbs a kit's manufacturing tolerances. These margins come from the Sorotec BK12 datasheet (25 mm housing, 5 mm collar on the shoulder side, 41 mm overall ±1) and the THK BF12 table. The bench test in step 6 confirms them.

The frame gap is 226.3 mm in the stock model, from Frame-Top's BK12 pocket ceiling (y 38.8) to Frame-Bottom's BF12 pocket floor. In v2 it is 276.3 mm.

**Only if a kit does not match the drawing** (a thread other than 235 mm): use Δ = T − 185 mm and rebuild Frame-Top v2 with that Δ.

## What changes

| Item | Change |
|---|---|
| **Frame-Top** | The only printed part that changes. It grows from 64.5 × 118 × 101 mm to 64.5 × (118 + Δ) × 111 mm. See [the edit](#frame-top-v2-the-edit). |
| Ball screw kit (`BOM.md:22`) | SFU1605, **300 mm overall**, standard BK12/BF12 end machining, Ø10 mm motor end, same nut. Do not switch to a 1610 or 1204: the lead and nut flange would change. |
| Motor leads M1–M4 | The motor rises Δ, so its route to the driver grows by about 50 mm. Start cut about 400 mm instead of 350 mm; upper bound about 500 mm instead of 450 mm (`docs/wiring/cable-schedule.md:25`, `:38`). |
| Display harness S1–S12 | The display mount sits on the arm and rises Δ; the driver housing does not. The route may grow by up to 50 mm against a 300 mm limit. See [Risks](#risks-and-open-checks). |
| Firmware | **No change.** See [Motor, motion and firmware](#motor-motion-and-firmware). |

**Unchanged:** backplane, Frame-Bottom, motor mount, control-panel (display) mount, both sled parts, driver housing and lid, E-stop housing, PSU enclosure and lid, the 8→10 mm coupler, and every fastener and heat insert in the [BOM](../../BOM.md#hardware-fasteners--inserts)'s tables.

## Frame-Top v2: the edit

![Side cut through Frame-Top, stock and v2: the arm with the BK12 pocket and motor mount rises by Δ, a filler block closes the front column, and a new back column joins the arm to the unmoved back strip](img/frame-top-300mm-section.svg)

Coordinates are in Frame-Top's own mesh frame inside the 3MF, in mm, with the origin at the centre of its bounding box: **x** is width (±32.27), **y** is height (−59 at the post clamp, +59 at the top face) and **z** is depth (−50.5 on the backplane side, +50.5 at the front).

**Every move is a pure +y translation.** Any shift in x or z throws the BK12 out of line with the BF12. The step numbers match the figure.

1. **Split the part** with a horizontal plane at **y = −15**. At that height the front column is a plain solid block, 64.54 × 24 mm (z 26.5…50.5), running from y −36.75 to +5.25.
2. **Keep the back strip where it is:** everything in the upper piece at **z < −32** (y 24…59). It holds the tongue that slots into the backplane's channel, the 4 × M4 inserts at y 34 and y 49, and the exit of the motor-wire groove.
3. **Move the rest of the upper piece up by Δ.** That carries:
    - the BK12 pocket (61 × 32 mm with its 34 mm notch) and its 4 × M5 inserts (46 × 18.4 mm pattern)
    - the Ø32 coupler bore and the Ø10 side hole used to reach the coupler screws
    - the two motor-mount inserts at x ±20.3, z 22.5
    - the display-mount insert at y 12.8 and the motor-wire groove on the top face
4. **Fill the front-column gap** with a solid block: x ±32.27, y −15…−15 + Δ, z 26.5…50.5.
5. **Add the back column:** x ±32.27, y 59…59 + Δ, **z −60.5…−32**. It ties the unmoved back strip to the raised arm. Running it back to z −60.5 makes it flush with the backplane's back face. That matters because the rear 10 mm of the motor mount currently rests on the backplane's top end.
6. **Re-add the third motor-mount insert** in the new top face: Ø5.5 mm, 13 mm deep, at x 0.9, z −46.5. The old hole ends up buried inside the part. Fill it or leave it.
7. **Add a vertical cable channel**, about 8 mm wide (x −12.3…−4.3), through the back column. It runs from the raised top-face groove down to the old groove exit at y 53.75…59, so the motor wires drop into the backplane's top notch and on to the driver housing.

**Tools.** The 3MF holds meshes only. Convert to solids (Fusion "Convert Mesh", FreeCAD). `model/freecad/build_assembly.py` does all seven operations from the 3MF. It writes five FreeCAD files to `model/freecad/`: the coloured 300 mm build with the changes highlighted (`AutoLee-assembly-250-vs-300mm.FCStd`), the stock 250 mm build (`AutoLee-stock-250mm.FCStd`), the printable Frame-Top v2 (`AutoLee-Frame-Top-v2.FCStd`), the separate boxes (`AutoLee-separate-boxes.FCStd`) and the driver housing with Buck B's bosses (`AutoLee-DriverHousing-BuckB.FCStd`). It uses Δ = 50 mm; set `AUTOLEE_DELTA` only for a kit that does not match the drawing. The build log prints the BF12 bearing margins.

## Motor, motion and firmware

The longer screw adds about 4 % rotating inertia. Every other figure is either unchanged or keeps a large margin.

| | 250 mm (stock) | 300 mm | Limit or demand |
|---|---|---|---|
| Rotating inertia, rotor + coupler + screw (g·cm²) | 633 | 658 | |
| Torque to accelerate at `RUN_DECEL` = 800,000 steps/s² (Nm) | 0.099 | 0.103 | 2.4 Nm motor |
| Thrust per Nm of motor torque, 90 % efficiency (N) | 1,131 | 1,131 | set by the 5 mm lead |
| Speed on Fast, 40 kHz at 640 steps/mm (mm/s) | 62.5 | 62.5 | set by the lead |
| Critical speed, BK12 fixed / BF12 supported (rpm) | ~46,000 | ~30,000 | 750 rpm at 40 kHz |
| Buckling load, fixed–free, worst case (kN) | ~9 | ~5.8 | 2.7 kN at the full 2.4 Nm |

- **Stroke is unchanged.** The upper stop is the press head and sled meeting Frame-Top's post clamp, and the clamp does not move. `CAL_SEARCH_STEPS` (120,000 steps = 187.5 mm, `AutoLee/config.h:126`) and the ±12.5 mm endpoint offsets (`config.h:98-99`) still cover it. The nut gains 50 mm of clearance below the BK12.
- **Sensorless homing needs no change.** `calibrateEndpointsSensorless()` and `safeCreepHome()` in `AutoLee/motion.h` find both stops with StallGuard and assume no screw length.
- **After the rebuild,** run Calibrate, then Auto SG with the press empty (`README.md:404`). The StallGuard trips depend on the mechanics.

## Printing on the X2D

Frame-Top v2 is the only new print. Every other plate follows [x2d-print-fit.md](x2d-print-fit.md) as written, including re-centring plate 9 and moving the prime towers on plates 6 and 9.

| Frame-Top v2 (plate 2) | Value |
|---|---|
| Orientation | Same as the stock part in the 3MF (tilted 45°). Upright also fits (64.5 × 111 mm footprint, 168 mm tall) |
| Footprint in the stock orientation | 184.1 × 184.1 mm |
| Height | 120.9 mm. The limit is 261 mm |
| Free space per side, centred, 5 mm brim | 31 mm |
| Nozzle and tower | Main nozzle, single colour, no prime tower |
| Presets | `Bambu Lab X2D 0.4 nozzle`, `0.20mm Standard @BBL X2D`, `Bambu PLA Basic @BBL X2D 0.4 nozzle` (220 °C, bed 55 °C, Textured PEI) |
| Walls and infill | 6 walls and 30 % gyroid, as in the file. The new columns carry the screw's axial load |
| Supports | **Repaint.** The stock part has painted supports, and an edited mesh comes in without them. Paint the overhangs of the raised arm and of the new back column, then check the preview |

Before printing, slice plate 2 on the X2D preset. Look for "outside printable area" warnings and for unsupported overhangs under the raised arm.

## Build and verification sequence

```mermaid
flowchart TD
  A["1 · Get the 300 mm SFU1605 kit<br/>machined as in the drawing"] --> B["2 · Δ = 50 mm<br/>thread 235 − 185"]
  B --> D["3 · Edit Frame-Top: 7 operations<br/>pure +y moves only"]
  D --> D1{"Check in the slicer<br/>BK12 pocket centre 47 mm in front of the tongue end face<br/>coupler bore axis 38.7 mm in front of it<br/>post holes unchanged"}
  D1 -->|off| D
  D1 -->|ok| E["4 · Repaint supports<br/>slice plate 2 on the X2D preset"]
  E --> F["5 · Print Frame-Top v2<br/>reuse every other printed part"]
  F --> G["6 · Bench assembly, off the press<br/>backplane + Frame-Bottom + Frame-Top v2<br/>screw in BK12 / BF12<br/>BF12 bearing inside its housing?"]
  G --> G1{"Turn the screw by hand<br/>through full travel:<br/>smooth, no tight spots?"}
  G1 -->|tight| G2["Look for an x/z shift in the edit<br/>or a tilted support"] --> D
  G1 -->|smooth| H["7 · Mount on the press<br/>motor, motor mount, coupler through the side hole<br/>motor wires down the new channel"]
  H --> H1{"Display harness route<br/>≤ 300 mm?"}
  H1 -->|no| H2["350 mm leads bundled with GND<br/>SPI errors → 2 MHz fallback"] --> I
  H1 -->|yes| I["8 · Power on, Calibrate<br/>check travel= in the log"]
  I --> J["9 · Auto SG with the press empty<br/>then a test run"]
```

- **Step 3:** the two slicer checks hold the screw axis in place. The BK12 pocket centre stays 47 mm in front of the tongue's end face, and the coupler bore axis 38.7 mm.
- **Step 6:** do the hand-turn test before any wiring. A tight spot means the supports are out of line. It would show up later as binding and false jam detections.
- **Step 8:** the `travel=` value should match the stock machine's, because the stroke is unchanged.

## Docs to update once Frame-Top v2 exists

These describe the current build. Change them only when the new part is real.

- [ ] `BOM.md:22`: ball screw kit 250 mm → 300 mm.
- [ ] `docs/mechanical/3d-model-parts.md:21`: Frame-Top 64.5 × 118 × 101 → 64.5 × 168 × 111 mm (Δ = 50), with a note on the back column. Also `:36`, the motor-lead bound.
- [ ] `docs/mechanical/x2d-print-fit.md:62`: plate 2 row 151.3 × 151.3 / 85.6 / 47 → 184.1 × 184.1 / 120.9 / 31.
- [ ] `docs/wiring/cable-schedule.md:25` and `:38`: motor leads, about 400 mm start, about 500 mm upper bound.
- [ ] `docs/risks.md:12`: only if the display harness has to exceed 300 mm.
- [ ] `AutoLee/AutoLee.ino:547`: only if the SPI fallback is needed (`setSPISpeed(4000000)` → `2000000`).

## Risks and open checks

- **Display harness length.** The docs cap the 4 MHz SPI harness at 300 mm (`docs/risks.md:12`). Measure the new route.
    - Over 300 mm: use 350 mm leads, bundled with their ground wire.
    - SPI errors after that: drop to 2 MHz at `AutoLee/AutoLee.ino:547`. That is the only firmware change in this plan, and it is a fallback.
    - Alternative: keep the display at its old height with a new insert in the filler block at y 12.8. The display mount's wedge is shaped for the top corner it sits on now, so it may not seat on a flat front face.
- **Alignment.** A small x or z error in the mesh edit means binding and false jam detections. Run the slicer checks and the hand-turn test.
- **Stiffness.** The front column's free length grows from 61 mm to 111 mm. The new back column ties the arm to the backplane and closes the frame, so it is probably at least as stiff as stock. The post clamp's floor, about 3 mm thick, is unchanged and was already the thin spot.
- **Kit not as drawn.** Δ = 50 mm assumes the kit matches the drawing (thread 235 mm). A kit with other machining needs Δ = T − 185 mm and a Frame-Top v2 rebuilt for it. Different journal lengths would also change the coupler engagement and the BF12 circlip position.
- **Axial window.** The 46.7–58.7 mm window for Δ rests on datasheet values (BK12 overall length ±1 mm). In the bench assembly (step 6), check that the BF12 bearing sits fully inside its housing with the BK12 clamped in its pocket.
- **Mesh-only source.** Converting meshes to solids can move faces by fractions of a millimetre. Check the BK12 pocket and the post holes against the stock part after conversion.

## Sources

- `model/AutoLeeConcept-v1.32-36v.3mf`: every Frame-Top dimension, the stock print orientation and the support painting, measured from the meshes.
- [x2d-print-fit.md](x2d-print-fit.md): X2D bed, height, nozzle reach, presets and plate layout.
- [SFU1605 ball screw 300mm.jpg](img/SFU1605%20ball%20screw%20300mm.jpg): end machining of the 300 mm kit.
- [Sorotec BK fixed bearing block datasheet](https://www.upload.sorotec.de/doku/manuals/Datasheet_BearingBlock_BK_en_210119_soro.pdf): BK12 dimensions (housing 25, overall 41, collar 5, B 60, H 43, h 25, P 46, E 18).
- [THK BF support unit table (A15-318)](https://tech.thk.com/en/products/pdfs/en_a15_318.pdf): BF12 dimensions (housing 20, 6000ZZ bearing, C10 snap ring).
- [MISUMI BK support unit table](https://in.c.misumi-ec.com/book/VONA1_SGL_V/pdf/0072.pdf): BK12 dimensions (refused automated access in the latest check).
- [Sorotec ball screw datasheet](https://www.upload.sorotec.de/doku/manuals/Datasheet_Ball_Spindles_en_Soro.pdf): SFU1605 data.
- [VXB SFU1605 BK/BF kit](https://vxb.com/products/sfu1605-ball-screw-1050mm-cnc-kit): standard BK12/BF12 end machining.
