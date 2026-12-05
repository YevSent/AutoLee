# AutoLee documentation

Electrical and build documentation derived from the 36 V wiring diagram (`AutoLeeWiringDiagram.36v.png`, now obsolete: the [build tutorial](wiring/build-order.md) is the source of truth), the firmware (`AutoLee/config.h`, `AutoLee/AutoLee.ino`), the vendor datasheets and schematic, and the 3MF print project (`model/AutoLeeConcept-v1.32-36v.3mf`).

> **Status:** wire lengths are **estimates**. The 3MF contains individual print parts, not an assembled model, so routed lengths could not be measured. See [open-questions.md](open-questions.md).

## Index

### Wiring (by purpose)
| Doc | Purpose |
|---|---|
| [wiring/power-tree.md](wiring/power-tree.md) | 36 V → 24 V → 5 V distribution, with every power wire ID |
| [wiring/logic-harness.md](wiring/logic-harness.md) | ESP32-C6 ↔ TMC5160 SPI/control harness, pin by pin |
| [wiring/motor-coils.md](wiring/motor-coils.md) | Stepper coil wiring and direction fix |
| [wiring/terminations.md](wiring/terminations.md) | Which terminal (Dupont, ferrule, fork, solder) goes on each wire end; what the J1–J3 net names mean |
| [wiring/cable-schedule.md](wiring/cable-schedule.md) | Every wire: from, to, colour, gauge, start cut length |
| [wiring/build-order.md](wiring/build-order.md) | **Start here.** Step-by-step build tutorial for the whole machine: parts, printing, mechanical assembly, wiring with test gates, first power-on and commissioning |
| [Interactive build manual](https://yevsent.github.io/AutoLee/manual/) | The same build tutorial as a 3D, animated page, generated from `manual/src/steps.json` |

### Components (by part)
| Doc | Part |
|---|---|
| [components/tmc5160t-plus.md](components/tmc5160t-plus.md) | BIGTREETECH TMC5160T Plus stepper driver |
| [components/esp32-c6.md](components/esp32-c6.md) | Waveshare ESP32-C6-Touch-LCD-1.47 |
| [components/power-conversion.md](components/power-conversion.md) | Buck A (36→24 V, LM2596HVS, 53 V max in) and Buck B (24→5 V, LM2596S), input ratings and alternatives |
| [components/power-entry.md](components/power-entry.md) | PSU, XT60, ON/OFF switch, E-stop |
| [components/fan.md](components/fan.md) | Cooling fan |

### Mechanical
| Doc | Purpose |
|---|---|
| [mechanical/3d-model-parts.md](mechanical/3d-model-parts.md) | Part sizes extracted from the 3MF and what they imply for routing |
| [mechanical/x2d-print-fit.md](mechanical/x2d-print-fit.md) | Whether each plate fits the Bambu Lab X2D bed (file is set up for the H2S), what to change, Bambu PLA settings |
| [mechanical/ballscrew-300mm.md](mechanical/ballscrew-300mm.md) | Plan for using an uncut 300 mm SFU1605 screw instead of 250 mm: Frame-Top v2 edit, wiring, firmware, X2D printing, build checks |

### Project-level
| Doc | Purpose |
|---|---|
| [../BOM.md](../BOM.md) | Bill of materials: parts for both power versions, fasteners and heat inserts |
| [risks.md](risks.md) | Electrical risks and considerations |
| [open-questions.md](open-questions.md) | What is unverified and what input would resolve it |

## Sources
- [BTT TMC5160T Plus user manual (PDF)](https://cdn.shopify.com/s/files/1/1619/4791/files/BIGTREETECH_TMC5160T_Plus_User_Manual_96001abd-70ea-471d-a44b-b6df1913fa44.pdf)
- [BTT wiki: TMC5160T Plus](https://global.bttwiki.com/TMC5160TPlus.html)
- [BTT TMC5160T Plus V1.0 schematic (GitHub)](https://github.com/bigtreetech/BIGTREETECH-Stepper-Motor-Driver/blob/master/TMC5160T%20Plus/Hardware/BIGTREETECH%20TMC5160T%20Plus%20V1.0-SCH.pdf)
- [TI LM2596 datasheet](https://www.ti.com/lit/ds/symlink/lm2596.pdf)
- [ESP32-C6 Series Datasheet v1.6](https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf)
- [RECOM R-78HB/W datasheet](https://recom-power.com/pdf/Innoline/R-78HB-0.5_W.pdf), [Traco TSR 1 datasheet](https://tracopower.com/tsr1-datasheet), [Pololu #5267](https://www.pololu.com/product/5267)
- Mini560 5V seller spec sheet (product parameters, pin definition, dimensional drawing), supplied by the project owner as images
- [Waveshare ESP32-C6-Touch-LCD-1.47 docs](https://docs.waveshare.com/ESP32-C6-Touch-LCD-1.47)
