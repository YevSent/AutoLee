# Electrical risks

Ordered by how much damage they can do.

1. **Wrong Buck A.** It must be the LM2596HVS (53 V maximum input). A 35 V LM2596S is out of rating on 36 V ([power-conversion.md](components/power-conversion.md#input-rating-lm2596hvs-53-v-maximum)).
2. **Buck A fails.** Up to 36 V reaches the driver's 24V pin and the fan.
3. **PSU output is unverified.** Measure the no-load voltage before connecting anything. Leave its trim pot alone.
4. **More than 24 V on the driver's 24V pin can destroy it.** Feed it from Buck A only, never from 36 V, and set Buck A before connecting loads.
5. **Buck B set wrong** puts the wrong voltage on the ESP board. Trim it to 5.0 V with nothing on its output.
6. **Housing C one position off is a short.** Shifted left, a ground lands on 3V3; shifted right, on VBAT. Mark position 1 and check 3V3 to GND before power-on ([logic-harness.md](wiring/logic-harness.md#esp-end-housings)).
7. **E-stop contact.** Use the NC contact and check its **DC** rating.
8. **Noise on the SPI harness.** Keep it no longer than the route needs (about 370 mm, or 420 mm with the 300 mm screw; not tested at that length), bundle S2–S5 with the S9 ground wire, and keep it away from the motor leads; cross them at 90°.
9. **USB back-feed.** Plugging in USB with the machine powered may push 5 V into the PC or Buck B. Power off first.
10. **Hot-plugging.** Never connect or disconnect the motor or the driver with power on. Switch OFF before plugging in the XT60: a live plug-in can ring Buck A's input above 36 V. Reversed HVIN polarity destroys the driver.
11. **Ground loops.** Run each ground next to its positive wire.
12. **HVIN range.** BTT's manual says 8–60 V, its wiki 8–56 V. 36 V is inside both.
13. **Fan.** The FAN header has no published rating and no reverse protection: check the label (about 0.2 A or less) and the polarity. A seized fan is not detected ([fan.md](components/fan.md)).
14. **HVIN terminals** carry the motor current plus Buck A's feed. If one runs warm, move Buck A's feed to its own point.
15. **Converter pads** are held by solder only. Strain-relieve them: a lifted Buck A pad drops the 24 V supply. Their wires run under the boards, so a wire pinched on a post can short: check with the meter after screwing each board down.
16. **The ground path runs through both converters.** Check that IN− and OUT− are common on each.
17. **ESP current peaks** at about 0.4–0.5 A. Don't use a 0.5 A converter for Buck B.
18. **A miswired harness fails silently.** The firmware does not test the SPI link. Without it the motor never holds. With only SDO broken, calibration cannot detect the stops and the press drives into them. Beep the harness first, and keep a hand on the E-stop for the [first calibration](wiring/build-order.md#step-73-first-calibration).
19. **The driver's 12-pin plug holds by friction only.** Tie the harness down close to the driver.
20. **GPIO8 is a boot pin.** BOOT-button flashing may fail with housing B plugged in ([esp32-c6.md](components/esp32-c6.md#rules)).
21. **The Dupont crimper may not grip 26 AWG.** Tug every crimped lead.
22. **The web page has no login.** Anyone on the same network can start the press or upload firmware. While `AutoLee-Setup` is on, that means anyone nearby. Use only a network you trust, or keep WiFi off.

## Mechanical and mains safety

The machine can crush fingers; StallGuard only detects brass jams, not hands. The on-screen STOP first sends the ram back to the top; only the E-stop stops it at once. Never run it unattended. Mains wiring on the 36 V version is lethal if done wrongly. See the warnings in the main [README](../README.md).
