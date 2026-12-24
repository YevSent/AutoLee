# AutoLee documentation

**Start with the build tutorial:** as a [3D interactive manual](https://yevsent.github.io/AutoLee/manual/) or as [markdown](wiring/build-order.md). The docs below hold the details its steps link to. They cover the 36 V version.

Wire lengths are **estimates**, and other facts are still unconfirmed: see [open-questions.md](open-questions.md).

| Wiring | |
|---|---|
| [power-tree.md](wiring/power-tree.md) | 36 V → 24 V → 5 V wiring diagram |
| [cable-schedule.md](wiring/cable-schedule.md) | Every wire: ends, colour, gauge, length. The [gauge table](wiring/cable-schedule.md#wire-gauges) is the only place with mm² sizes |
| [terminations.md](wiring/terminations.md) | Which terminal goes where, and crimping rules |
| [logic-harness.md](wiring/logic-harness.md) | ESP32-C6 ↔ driver harness, pin by pin |
| [motor-coils.md](wiring/motor-coils.md) | Motor wiring and direction fix |

| Components | |
|---|---|
| [tmc5160t-plus.md](components/tmc5160t-plus.md) | Stepper driver |
| [esp32-c6.md](components/esp32-c6.md) | Controller and display board |
| [power-conversion.md](components/power-conversion.md) | Buck A (36→24 V) and Buck B (24→5 V) |
| [power-entry.md](components/power-entry.md) | PSU, XT60, ON/OFF switch, E-stop |
| [fan.md](components/fan.md) | Cooling fan |

| Mechanical | |
|---|---|
| [3d-model-parts.md](mechanical/3d-model-parts.md) | Printed parts and their sizes |
| [x2d-print-fit.md](mechanical/x2d-print-fit.md) | Printing on the Bambu Lab X2D |
| [ballscrew-300mm.md](mechanical/ballscrew-300mm.md) | Using a 300 mm ball screw instead of 250 mm |

| Project | |
|---|---|
| [BOM.md](../BOM.md) | Parts, fasteners and heat inserts |
| [risks.md](risks.md) | Electrical risks, worst first |
| [open-questions.md](open-questions.md) | What is unverified |
