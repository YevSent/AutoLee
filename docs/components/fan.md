# Cooling fan

BTT requires active cooling above 3 A, and the firmware runs the motor at 3.5 A by default.

## Specification

24 V, 40 × 40 × 20 mm ([BOM](../../BOM.md#cooling) item 8), on the floor inside the driver housing: 4 × M3×30 with M3 lock nuts, 32 mm hole pattern. Its outer edges touch the lid's walls, so check that the lid still slides on.

## Wiring

Plug the fan's own leads into the driver's **FAN header**, with the power off:

| Fan lead | FAN header |
|---|---|
| + (red) | **+**, the end nearer the HV / VIO / 24V LEDs |
| − (black) | **−** |

- **Check the polarity.** The board does not protect a reversed fan, and a plug that fits can still be wired the other way round.
- The header is fed from the driver's 24V pin (S11), never from 36 V. The driver's **24V** LED shows it has power.
- The fan is always on. A seized fan is not detected. If S11 comes loose, the fan and the driver stop together.

## Current check

**Read the current on the fan's label before fitting it.** Up to about **0.2 A** is fine. BTT gives no rating for the header; this limit keeps S11 (fan plus at most about 0.1 A for the driver) well under its contacts' 1 A.

## Fallback: solder to Buck A

If the fan draws much more than 0.2 A, or its leads don't reach: solder fan + to Buck A OUT+ and fan − to Buck A OUT−.

Source: [BTT V1.0 schematic](https://github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver/blob/master/TMC5160T%20Plus/Hardware/BIGTREETECH%20TMC5160T%20Plus%20V1.0-SCH.pdf).
