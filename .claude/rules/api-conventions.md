---
paths:
  - "AutoLee/web_server.h"
  - "AutoLee/wifi_ota.h"
---

# Web API Conventions (on-device ESPAsyncWebServer)

## Shape of the API

- Control endpoints are `POST /api/<verb>` with **query/form parameters**, not JSON bodies (e.g. `/api/profile?idx=1`, `/api/action?do=calibrate`). Follow this pattern for new endpoints. Group related one-shot commands under `/api/action?do=…` rather than adding a route for each.
- Responses are short `text/plain`. The current code returns `ok` even when `loop()` later ignores the request (wrong `runState`), and 400 only for missing required params (`/api/wifi`). For new endpoints, return 400 for bad params and 409 when the current state refuses the command, checked in the handler, instead of a silent `ok`.
- State is **pushed**, not polled. `broadcastState()` sends one JSON object over SSE (`/events`) every `SSE_INTERVAL_MS` (250 ms), plus up to 20 new log lines as `log` events. `GET /api/state` returns the same JSON for a one-off read.
- New state fields are added to the shared state-JSON builder. Never remove or rename an existing key; the panel JS and users' bookmarks depend on them.
- No API versioning. The device serves its own UI (`INDEX_HTML` in PROGMEM), so UI and API ship together in one firmware image.

## Handler rules

- Handlers run on the AsyncTCP task. Validate parameters, set a `volatile` request flag (and its argument variables), and return immediately. `handleWebRequests()` in `loop()` performs the action.
- Never call TMC/FastAccelStepper/LVGL or blocking code from a handler, and never `delay()` in one.
- Clamp numeric inputs to the ranges in `config.h` (current 1000–4500 mA, offsets ±8000, SG 0–1023) before use. The existing code clamps in `handleWebRequests()`.
- Delta params (`delta=`) accumulate into a shared variable that `loop()` clears, a read-modify-write across tasks. Prefer absolute values for new params.
- Persisted changes call `markSettingsDirty()`. The debounced save only writes while `IDLE`.

## Captive portal

- In AP mode (`AutoLee-Setup`), `/` serves the WiFi form, and OS probe URLs (`generate_204`, `hotspot-detect.html`, …) redirect to `/`. Keep that list intact when you add routes.
