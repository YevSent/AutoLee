# Changelog

Hardware revision and firmware version history for AutoLee.

### Hardware

| Revision | Changes |
|---|---|
| **36 V** | 36 V motor supply (recommended) — XT60 input, 36 V → 24 V → 5 V step-down chain, open-frame 36 V 10 A PSU in a printed casing with C14 mains inlet, dedicated 36 V print profile on MakerWorld |
| **24 V** | Original build — 24 V 5 A PSU, DC jack, 24 V → 5 V buck |

### Documentation and printed parts (no firmware change)

| Date | Changes |
|---|---|
| **2026-12-29** | Controlpanel mount (display): screws and heat insert specified, M4×12 instead of M4×20, drill its hole to 4.5 mm; its insert now shown in manual step 3.1. Steps 3.6 and 6.7 renamed. Step 3.2 now shows the ball screw kit's assembly piece by piece, with the coupler (moved from 3.4) and an optional grease nipple; ball nut flange drawn the right way round |
| **2026-12-28** | Ready-made ZH 1.5 mm logic harness, 370/420 mm (**+24 V is now green, red is DIAG1**); wiring under the converters; screws and heat inserts specified; Buck bosses respaced; Buck B turned round, IN pads at Buck A's OUT end; new PSU lead clamp and case feeder parts (not test-fitted); manual steps 3.8, 3.9; FreeCAD scripts moved to `tools/` |

### Firmware

| Version | Changes |
|---|---|
| **v1.33** | Documentation release, no firmware behaviour changes. Build manual: realistic component and wiring drawings, multi-view steps; wiring, component and mechanical docs condensed; "Also needed" parts list added to the BOM |
| **v1.32** | Slow profile back to 15 kHz (Normal 30, Fast 40) |
| **v1.31** | "JAM DETECT LIMITED" warning for profiles where SG sits at the floor; visible feedback on Reset Count |
| **v1.30** | Profile speeds changed to 20/30/40 kHz; each trip saved with its speed and cleared at boot if the speed no longer matches |
| **v1.29** | Auto SG no longer aborts when SG sits at the floor (0/1) at speed, e.g. 24 V on Normal/Fast; floor readings logged |
| **v1.28** | Chopper timing: TBL=2, TOFF=5 |
| **v1.27** | Jam-detection lockout derived from the trips alone; reboot timing fix so OTA "OK" isn't cut off |
| **v1.26** | Auto SG fixes: exempt from lockout, STOP stays live, strokes don't count; all three trips required to unlock; run current stored with trips, re-run reminder on change |
| **v1.25** | SG trips default to 0; press locked until Auto SG has run (or trips set by hand) |
| **v1.24** | Hard-coded SG values removed from the web UI (they are machine-specific) |
| **v1.23** | Auto SG calibration |
| **v1.22** | Turning WiFi on now reboots — the web server did not reliably come back otherwise |
| **v1.21** | Default SG trips updated to confirmed values (later replaced by Auto SG) |
| **v1.20** | Stall polarity restored to `sg > trip` (v1.8 behaviour); SG filter off again; per-stroke max SG logged |
| **v1.19** | Per-stroke SG summary also printed on stop and jam |
| **v1.18** | Runtime SGT, calibration SGT and relative detector removed — back to one absolute trip per profile |
| **v1.16** | SG read and logged even with detection off; per-stroke minimum SG logged |
| **v1.15** | LVGL memory pool raised 48 → 80 KB (fixed silent black-screen hang); LVGL logging enabled |
| **v1.14** | WiFi on/off switch on touch screen and web; off by default on new installs |
| **v1.13** | Runtime-adjustable SGT and relative stall detection (both removed again in v1.18) |
| **v1.12** | Switching profile mid-run no longer causes a false jam — applied at the next direction change |
| **v1.11** | Settings saved to flash; WiFi supervision/reconnect; web handlers no longer touch motion from the network task; batch/calibration robustness fixes |
| **v1.9** | MicroPlyer interpolation enabled; chopper off-time 4 |
| **v1.8** | Firmware split into modular files (`config.h`, `motion.h`, `ui_touch.h`, `web_server.h`, `wifi_ota.h`) for maintainability — no functional changes from v1.7 |
| **v1.7** | WiFi Info moved to Configuration sub-menu; Reset WiFi button on WiFi info screen; speed profile buttons resized to fit display; WiFi info centered in card |
| **v1.6** | Adjustable motor current (1,000–4,500 mA) via web; multi-page web UI (Main, Configuration, Log, Firmware, WiFi); touch UI restructured (Settings → Configuration sub-menu); WiFi page shows SSID + IP; SG text inputs with auto-submit on blur; profiles retuned |
| **v1.5** | Speed profiles (Slow/Normal/Fast) replace speed slider; per-profile SG thresholds; profile API |
| **v1.4** | Captive portal WiFi; work zone SG blanking; RUN_DECEL 800k; median-of-5 SPI filter; sliding counter stall detection; redesigned web UI |
| **v1.3** | Batch run; jam screen with return-home; runtime StallGuard monitoring; web log viewer |
| **v1.2** | Web UI with SSE; OTA updates; endpoint tuning; WiFi AP/STA |
| **v1.1** | Sensorless calibration; basic touch UI |
| **v1.0** | Initial release |
