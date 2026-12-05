---
paths:
  - "AutoLee/web_server.h"
  - "AutoLee/wifi_ota.h"
  - "AutoLee/motion.h"
  - "AutoLee/AutoLee.ino"
---

# Security & Safety Rules

## Physical safety first

- The device moves a press with enough force to crush fingers. Any remote input (web, OTA, captive portal) that can start motion is a safety surface, not just a security one.
- Do not weaken the motion interlocks: `sgCalibrated` lockout, jam detection (`sg > trip` for `RUN_SG_TRIP_NEEDED` samples), `STOP_TIMEOUT`, `ENDPOINT_GUARD`, and stop-before-OTA. A change to any of them must be called out in the plan and in the CHANGELOG.
- STOP must stay reachable from the touch screen and the web during every blocking routine.
- Before OTA flash erase or reboot, stop motion and clear `batchActive`. ArduinoOTA `onStart` waits up to 4 s for the ram to park. Web `/api/ota` only requests a stop, and the reboot path force-stops mid-stroke. Do not copy the weaker pattern.

## Known exposure (document; do not make it worse)

- The web panel, `/api/*` and `/api/ota` have **no authentication**. The setup AP `AutoLee-Setup` is open. ArduinoOTA (port 3232) uses the published password `autolee`. No TLS. OTA images are not signed. Do not add endpoints that widen this exposure (remote shell, file read, settings export containing credentials) without adding authentication first.
- WiFi is **off by default** on new installs (v1.14). Keep that default.

## Secrets

- WiFi credentials are entered at runtime and stored in NVS (`ssid`, `pass`). Never hard-code credentials. Never log, echo in `/api/state` or show on screen the WiFi password.
- New credential inputs go in the POST body, not the URL query string. Note that the existing `/api/wifi` still sends them in the query string.

## Input validation

- Validate and clamp every parameter in the handler before setting a request flag. Reject with 400 rather than coerce silently when a value is out of range.
- Bound every length when copying into fixed buffers (`strlcpy`, `snprintf`). SSIDs are at most 32 bytes and passphrases at most 64.
