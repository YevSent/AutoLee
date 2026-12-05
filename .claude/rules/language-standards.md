---
paths:
  - "AutoLee/**/*.ino"
  - "AutoLee/**/*.h"
  - "**/*.py"
---

# Language Standards

## Arduino C++ (ESP32-C6 firmware, `AutoLee/`)

- **Single translation unit.** `AutoLee.ino` includes the headers in a fixed order: `config.h` → globals → `motion.h` → `ui_touch.h` → `wifi_ota.h` → `web_server.h`. New functions go into the header that owns the concern. A call into a later header needs a forward declaration near the top of `AutoLee.ino`. Do not add `.cpp` files or include guards that change this model.
- **Concurrency:** everything runs in `loop()`, except ESPAsyncWebServer handlers, which run on the AsyncTCP task. A variable written by a handler and read by `loop()` must be `volatile` and act as a request flag (`webXxxRequested`). Handlers never call motion, TMC or LVGL functions.
- **Blocking:** `loop()` must keep calling `lv_timer_handler()` and `handleMotion()`. Long routines (calibration, Auto SG, creep home) are the only allowed blocking calls. They must keep servicing STOP.
- **Memory:** no `String` concatenation in hot paths or in per-stroke code. Use fixed `char[]` and `snprintf`. Large constant HTML/text lives in `PROGMEM`. The LVGL pool is 80 KB (`lv_conf.h`); do not shrink it (v1.15 black-screen hang).
- **Integer types:** use `int32_t` for step positions and `uint16_t` for SG readings (0–1023). Use `uint32_t` with `millis()` arithmetic for timers (wraparound-safe subtraction).
- **Naming:** constants and pins are `UPPER_SNAKE_CASE` (in `config.h`). Functions and globals are `camelCase`. LVGL callbacks use `snake_case` with a `_cb` suffix, matching the existing code. Enum values are `UPPER_SNAKE_CASE`.
- **Tunables** go in `config.h` with a one-line comment giving the unit and the reason. Hardware-specific values (SG trips) are never hard-coded defaults.
- **Comments:** explain *why* (hardware behaviour, version history), not *what*. Reference the firmware version when a value was changed for a known issue.
- **Files:** headers are already 700–1000 lines. Do not grow one further when a cohesive block can move into its own header in the include chain.

## Python (`model/freecad/build_assembly.py`)

- Runs inside FreeCAD's bundled Python (flatpak), not `.venv`. It may only import what FreeCAD ships (`FreeCAD`, `Part`, `Mesh`, `numpy`).
- Configure through environment variables (`AUTOLEE_REPO`, `AUTOLEE_DELTA`, `AUTOLEE_CHECKS`), never hard-coded absolute paths.
- Add type hints on new functions. Constants are `UPPER_SNAKE_CASE` in millimetres; say so in the name or a comment.
