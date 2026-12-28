# Using a 300 mm SFU1605 ball screw

The BOM's 250 mm SFU1605 BK12/BF12 kit is hard to buy. A **300 mm kit works uncut** if you print one different part, **Frame-Top v2**, which takes up the extra Δ = 50 mm. Every other printed part, the fasteners and the firmware stay the same.

> **Status:** not sliced or printed yet. Model: [`AutoLee-Frame-Top-v2.FCStd`](../../model/freecad/AutoLee-Frame-Top-v2.FCStd); to print: [`AutoLee-Frame-Top-v2.3mf`](../../model/freecad/AutoLee-Frame-Top-v2.3mf), already tilted like plate 2.

## Why Frame-Top and not a longer backplane

- A 320 mm backplane doesn't fit the X2D in one piece (297.5 mm at most, diagonally), and a joint there could put the screw supports out of line.
- The BK12, coupler and motor mount all sit on Frame-Top's arm, so raising the arm is enough. Its post clamp stays on the guide posts, and Frame-Bottom, BF12 and the press stroke don't change.

## Step 0: extra length from the kit drawing

![Δ from the kit drawing: the ends take 65 mm, so the thread T is 235 mm on the 300 mm kit and 185 mm on the 250 mm kit; Δ = T − 185 = 50 mm](img/ballscrew-300mm-delta.svg)

The machined ends take 65 mm on both kits ([kit drawing](img/SFU1605%20ball%20screw%20300mm.jpg)), so the thread T is 235 mm instead of 185 mm: **Δ = T − 185 = 50 mm**.

The BF12's bearing can sit anywhere inside its 20 mm housing, so any Δ from 46.7 to 58.7 mm works. If your kit's thread isn't 235 mm, rebuild Frame-Top v2 with your own Δ.

## What changes

| Item | Change |
|---|---|
| **Frame-Top** | 64.5 × 118 × 101 mm → 64.5 × 168 × 111 mm |
| Ball screw kit | SFU1605, 300 mm overall, standard BK12/BF12 ends, Ø10 mm motor end. Not 1610 or 1204: their lead and nut differ |
| Motor leads | About 50 mm longer route |
| Display harness | 50 mm longer route: about 380 mm by the CAD, so cut it to **420 mm**. A 300 mm harness is too short ([logic-harness.md](../wiring/logic-harness.md#length)) |

## Frame-Top v2: the edit

![Side cut through Frame-Top, stock and v2: the arm with the BK12 pocket and motor mount rises by Δ, a filler block closes the front column, and a new back column joins the arm to the unmoved back strip](img/frame-top-300mm-section.svg)

`tools/build_assembly.py` makes all seven edits from the 3MF. Set `AUTOLEE_DELTA` for a Δ other than 50 mm. To do them by hand, use this list; the numbers match the figure.

Coordinates are Frame-Top's own in the 3MF, in mm from the centre of its bounding box: **x** is width, **y** is height and **z** is depth (negative towards the backplane). **Move parts only along +y:** any x or z shift puts the BK12 out of line with the BF12.

1. **Split the part** with a horizontal plane at **y = −15**.
2. **Keep the back strip where it is:** everything in the upper piece at **z < −32** (y 24…59). It holds the tongue that slots into the backplane's channel, the 4 × M4 inserts at y 34 and y 49, and the exit of the display-harness groove.
3. **Move the rest of the upper piece up by Δ.** That carries:
    - the BK12 pocket (61 × 32 mm with its 34 mm notch) and its 4 × M5 inserts (46 × 18.4 mm pattern)
    - the Ø32 coupler bore and the Ø10 side hole used to reach the coupler screws
    - the two motor-mount inserts at x ±20.3, z 22.5
    - the display-mount insert at y 12.8 and the display-harness groove on the top face
4. **Fill the front-column gap** with a solid block: x ±32.27, y −15…−15 + Δ, z 26.5…50.5.
5. **Add the back column:** x ±32.27, y 59…59 + Δ, **z −60.5…−32**. It joins the back strip to the raised arm. Its back face is flush with the backplane's, so the motor mount rests on it.
6. **Re-add the third motor-mount insert** in the new top face: Ø5.5 mm, 13 mm deep, at x 0.9, z −46.5. The old hole ends up inside the part.
7. **Add a vertical cable channel**, about 8 mm wide (x −12.3…−4.3), through the back column. It runs from the raised top-face groove down to the old groove exit at y 53.75…59, so the display harness drops into the backplane's top notch and on to the driver housing.

## Motor, motion and firmware

No firmware change. The stroke, speed and thrust stay the same, because the lead and both stops do. The longer screw adds about 4 % rotating inertia, and its critical speed (about 30,000 rpm) and buckling load (about 5.8 kN) stay far above what the machine reaches (750 rpm and 2.7 kN). After the rebuild, run Calibrate and then Auto SG with the press empty.

## Printing on the X2D

Frame-Top v2 replaces plate 2; print the other plates as in [x2d-print-fit.md](x2d-print-fit.md).

- **Fit:** in the stock 45° tilt it is 184 × 184 mm and 121 mm high, with 31 mm free per side.
- **Settings:** main nozzle, one colour, no prime tower, 6 walls, 30 % gyroid.
- **Repaint the supports.** The edited part comes in without them: paint the overhangs of the raised arm and the back column, then check the preview.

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
  G1 -->|smooth| H1{"Display harness leads<br/>≥ 420 mm?"}
  H1 -->|no| H2["Extend them on the bench<br/>build manual, Step 3.8"] --> H
  H1 -->|yes| H["7 · Mount on the press<br/>sled onto the posts, then the frame<br/>motor mount, coupler, motor<br/>display harness down the new channel"]
  H --> I["8 · Power on, Calibrate<br/>check travel= in the log"]
  I --> J["9 · Auto SG with the press empty<br/>then a test run"]
```

## Risks and open checks

- **Display harness:** its leads need 420 mm, bundled with their ground wire. SPI is not tested at that length. If SPI errors follow, change `setSPISpeed(4000000)` to `2000000` in `AutoLee/AutoLee.ino`.
- **Alignment:** a small x or z error causes binding and false jam detections. Do the slicer checks and the hand-turn test before any wiring.
- **BF12 bearing:** with the BK12 clamped in its pocket, check that the bearing sits fully inside its housing.
- **Converted meshes** can shift by fractions of a millimetre. Check the BK12 pocket and the post holes against the stock part.
- **Stiffness** is untested. The front column's free length grows from 61 to 111 mm; the new back column supports it.

## Sources

- [Sorotec BK12 datasheet](https://www.upload.sorotec.de/doku/manuals/Datasheet_BearingBlock_BK_en_210119_soro.pdf) and [ball screw datasheet](https://www.upload.sorotec.de/doku/manuals/Datasheet_Ball_Spindles_en_Soro.pdf)
- [THK BF12 table](https://tech.thk.com/en/products/pdfs/en_a15_318.pdf)
- [VXB SFU1605 BK/BF kit](https://vxb.com/products/sfu1605-ball-screw-1050mm-cnc-kit): end machining
