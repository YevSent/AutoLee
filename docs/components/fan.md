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

## Airflow

**The fan blows into the housing:** cool air comes in through the opening in the floor and goes straight over the driver. Warm air leaves through the vent holes in the lid, near the top. This is our recommendation from the housing's layout; the designer doesn't give a direction.

- **Mounting:** the side the air leaves on goes up, towards the driver. On most fans that is the side with the label and the thin struts. Arrows on the frame, if there are any, show it for certain.
- **Check once it runs:** a strip of paper under the opening is pulled towards the housing. Keep fingers away from the blades.
- **Wrong way:** power off, then turn the fan over. **Never swap its wires.**
- Keep the opening and the vent holes clear.
- **Dust:** the fan draws in air from around the press, and decapping dust contains lead with most primers. Now and then, with the power unplugged, wipe the fan clean with a damp cloth. Don't blow the dust out.

## Current check

**Read the current on the fan's label before fitting it.** Up to about **0.2 A** is fine. BTT gives no rating for the header; this limit keeps S11 (fan plus at most about 0.1 A for the driver) well under its contacts' 1 A.

## Fallback: solder to Buck A

If the fan draws much more than 0.2 A, or its leads don't reach: cut its plug off, extend its leads with 24 AWG if they are short, and solder fan + to Buck A OUT+ and fan − to Buck A OUT−, from under the board and before it is screwed down ([Step 5.4](../wiring/build-order.md#step-54-build-the-24-v-net)).

Source: [BTT V1.0 schematic](https://github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver/blob/master/TMC5160T%20Plus/Hardware/BIGTREETECH%20TMC5160T%20Plus%20V1.0-SCH.pdf).
