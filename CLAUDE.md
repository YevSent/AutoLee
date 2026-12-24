# AutoLee

## 1. Project Overview

- **Vision:** Convert a manual Lee APP reloading press into an automated decapping machine: a NEMA 23 stepper on a ball screw, driven by a TMC5160 with sensorless (StallGuard) homing and jam detection, controlled from a 1.47" ESP32-C6 touchscreen and a built-in web panel.
- **Current Phase:** Firmware v1.33 (documentation release; no behaviour changes since v1.32). Hardware has two supported power versions, 36 V (recommended) and 24 V, which run the **same firmware**. Active work is on hardware documentation (wiring, BOM, build order) and the CAD/mechanical side (a 300 mm ball-screw variant, a FreeCAD assembly generator).
- **Key Architecture:** One Arduino sketch (`AutoLee/`) compiled as a single translation unit. `AutoLee.ino` holds the shared globals and includes `config.h` → `motion.h` → `ui_touch.h` → `wifi_ota.h` → `web_server.h`, in that order. Everything runs cooperatively in `loop()`. Web (AsyncTCP task) and touch handlers only set `volatile` request flags, which `loop()` consumes. There are no ISRs, no FreeRTOS tasks of our own and no mutexes.
- **Development Strategy:** Small, versioned firmware increments. Every behaviour change bumps `FW_VERSION` and adds a CHANGELOG row. Hardware docs are derived from the wiring diagram, the firmware and vendor datasheets; anything unverified goes in `docs/open-questions.md`.

## 2. General Instructions

- Manage your own context — always read relevant files BEFORE planning changes.
- Keep documentation updates concise to prevent bloat.
- Write code following KISS, YAGNI, SOLID and DRY principles.
- Consider industry standard libraries/frameworks first over custom implementations.
- Never mock anything. Never use placeholders. Never omit code.
- Do not commit to git without user approval.
- Do not run servers — tell the user to run them for testing.
- Design database schema to be evolution-friendly (avoid breaking changes). Here the equivalent is the NVS `Preferences` keys (namespace `autolee`). Never rename or repurpose a key: devices in the field keep their old values across OTA.

### Project-specific rules

- **This machine is a press that can crush hands.** Never add a code path that can start motion without an explicit user action, and never weaken the stop, jam or `sgCalibrated` lockout logic without saying so explicitly in the plan.
- **Mains wiring (36 V PSU, 230 V AC).** Docs that touch mains must keep the safety wording from README.md. Never simplify it away.
- Do not drive motion from web or LVGL handlers. Set a request flag and handle it in `loop()` (see `handleWebRequests()`).
- A firmware release changes `FW_VERSION` in `AutoLee/config.h`, the header comment in `AutoLee/AutoLee.ino`, and a new top row in the `CHANGELOG.md` Firmware table.
- StallGuard trip values are machine-specific. Never hard-code tuned SG values as defaults.
- `docs/wiring/build-order.md` and `docs/manual/` are generated from `manual/src/steps.json` by `manual/tools/build_site.py`. Never edit them by hand: edit the JSON and rebuild per `manual/README.md`. Keep `manual/tools/*.py` byte-identical to the Maestro interactive-manual skill templates.

> **Language-specific standards, API conventions, and security rules** are in `.claude/rules/` and load automatically when you touch matching files.

## 3. Observable Systems

- A single embedded device, with no cross-service calls and no correlation IDs. Debugging relies on `webLog()`, which writes to Serial (115200 baud) and to a 300-line RAM ring buffer streamed to the web Log page over SSE.
- Log one line per meaningful event, with a short prefix and the key numbers (SG values, positions, speeds). Example: per-stroke SG min/max.
- Keep lines under `LOG_LINE_LEN` (140 chars). Never log WiFi passwords.

## 4. Post-Task Protocol

No linter, type checker or test suite exists. For firmware changes, the check is a clean compile:

```bash
arduino-cli compile --fqbn esp32:esp32:esp32c6:PartitionScheme=min_spiffs AutoLee
```

Prerequisites: the `esp32:esp32` core and the libraries listed in README.md "Dependencies" must be installed. In this environment only `TMCStepper` is installed so far, and the command above has not been verified yet. If the compile cannot run, say so; do not claim it passed. Then tell the user to flash and test on hardware. For `model/freecad/build_assembly.py`, run it headless and check `build_assembly.log`. For docs changes, verify that relative links resolve. For build-manual changes (`manual/`), run the `--check` command in `manual/README.md` (must report `0 problems, 0 warnings`) and its link check (`0 broken links`).
