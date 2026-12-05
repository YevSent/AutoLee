# Cooling fan

## Specification

[BOM](../../BOM.md#cooling) item 8: **24 V, 40 × 40 × 20 mm**. Mounted **inside** the driver housing, on its floor over the fan cut-out at one end, with 4 × M3×30 bolts and 4 × M3 lock nuts (32 mm hole pattern, 4 mm floor). Seated on those holes, the fan's outer edges meet the lid's inner side and front walls with no clearance: check that the lid still slides on once the fan is in.

The wiring diagram shows a larger Sunon-style fan photo; treat it as an illustration. The BOM and fastener table say 40 mm.

## Wiring

The fan plugs into the TMC5160T Plus **FAN header** on its own leads. Nothing is soldered for it; the old wires P7 and G5 (to Buck A's OUT pads) are retired.

| Fan lead | Goes to |
|---|---|
| + (red) | FAN header **+**, the end nearer the HV / VIO / 24V LEDs |
| − (black) | FAN header **−** |

- **Connector.** The fan's plug fits the header, so nothing is crimped or soldered. Check polarity before plugging in: + toward the LEDs. D2 on the board does not protect a fan plugged in backwards, and a plug that fits mechanically can still be wired the other way round.
- **Reach.** The fan sits on the housing floor, below the driver; its leads must reach the driver's FAN header. The lid carries nothing, so no loop is needed for it.
- **Plug in with power off** (BTT: no hot-plugging on the module).

## Where the power comes from

BTT's [V1.0 schematic](https://github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver/blob/master/TMC5160T%20Plus/Hardware/BIGTREETECH%20TMC5160T%20Plus%20V1.0-SCH.pdf) wires header J1 pin 2 to the board's `24V` net, which is the control connector's pin 11 with nothing in between (no regulator, no fuse). Pin 1 is ground. So the header only passes power through: the fan still runs from Buck A, along this path:

Buck A OUT+ → P8 → Buck B IN+ pad → S11 → driver pin 11 → board `24V` net → FAN header

It never sees HVIN (36 V). See [tmc5160t-plus.md](tmc5160t-plus.md) for the rest of the board's 24V net.

What follows from that:
- **The fan and the driver fail together.** The TMC5160 chip is powered from the same pin (through the on-board 78L12). If S11 comes loose, both stop, so the motor cannot run with the fan unpowered. A seized fan is still not detected.
- **Always on.** No speed control and no firmware involvement, same as before.
- The driver's **24V LED** lit means the header has power.

## Current check

**Read the current on the fan's label before fitting it.**

| Load on the S11 path | Current |
|---|---|
| Fan (typical 24 V 40 mm fan) | about 0.05–0.15 A |
| Driver's own use of pin 11 | at most about 0.1 A (the 78L12's limit) |
| **Total, worst case** | **about 0.25 A** |

S11 (26 AWG, about 5 mV drop over 150 mm at that current) has ample margin. The 12-pin connector's 1.5 mm contacts are rated about 1 A (JST ZH class, [../wiring/logic-harness.md](../wiring/logic-harness.md)), so about 4× margin. The FAN header contacts (2–3 A if they are JST-PH/XH, not confirmed) have about 10×. Buck A's total load is unchanged by the move. BTT publishes **no current rating** for the header or its board trace; their wiki suggests a 30 × 30 × 10 fan (about 0.05–0.08 A). Up to about **0.2 A (about 5 W)** is fine. If the label shows much more, use the fallback below.

## Fallback: solder to Buck A

Use this if the fan draws much more than about 0.2 A or its leads don't reach the driver: solder fan + to Buck A OUT+ and fan − to Buck A OUT− (the former wires P7 and G5). Each of those pads then carries two wires, which is still within the two-per-pad rule ([../wiring/terminations.md](../wiring/terminations.md)). This is how the wiring diagram PNGs drew it before.

## Why it matters

BTT requires active cooling above 3 A; the firmware defaults to 3,500 mA run current.
