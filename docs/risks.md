# Electrical risks and considerations

Ordered by how much damage they can do.

1. **Buck A input rating.** Buck A must be the LM2596HVS (53 V maximum input). A standard LM2596S (35 V maximum) is out of rating on the 36 V supply. See [components/power-conversion.md](components/power-conversion.md).
2. **Buck A failure passes 36 V to the 24 V rail.** That rail feeds the TMC 24V pin, which BTT says must never exceed 24 V, and through it the fan. Treat risk 1 as protecting the driver.
3. **PSU output is unverified.** It is a generic "36V 10A 360W" supply. Measure the no-load voltage before connecting anything, and leave its trim pot at the factory setting.
4. **TMC 24V pin from the 24 V rail only, never from 36 V.** BTT: the 24V pin must not exceed 24 V whatever the motor supply. A buck set to the wrong voltage before loads are connected can destroy the driver (`README.md:298`, `README.md:304`). The driver's 24V net also has an SMF24A surge diode (V2), which typically starts conducting at about 26.7 V; a rail set well above 24.0 V heats it ([components/tmc5160t-plus.md](components/tmc5160t-plus.md)).
5. **Buck B must be set to 5.0 V before the ESP is connected.** It is an adjustable LM2596S; a mis-set board puts the wrong voltage on a 5 V board. Set it with a multimeter and nothing on the output.
6. **Dupont housing C plugged one position off.** Housing C (VIO, G, G) sits on ESP bottom-row positions 8–10, between SCL and VBAT. Shifted one position left, a driver ground lands on 3V3 and shorts the ESP's 3.3 V regulator; shifted right, a ground lands on VBAT. Mark the position-1 end of every housing and check 3V3 to GND before power-on ([wiring/logic-harness.md](wiring/logic-harness.md#esp-end-housings)).
7. **E-stop contact type and rating.** Use the NC contact and check its **DC** rating; AC-rated contacts break far less current on DC.
8. **SPI harness noise.** 4 MHz SPI shared with the LCD. Keep the harness ≤ 300 mm, bundle SCK/SDI/SDO/CS with the ground wire, route away from the motor leads (3.5 A chopped at 36 V) and cross them at 90° if they meet.
9. **USB-C back-feed.** VBUS on the ESP board is the USB 5 V line. Flashing over USB with the machine powered may push 5 V back into the PC or into Buck B's output. Power off before plugging in USB, or confirm a diode first.
10. **Hot-plugging.** Never connect or disconnect the motor or driver power while powered (BTT). Reversed polarity on HVIN destroys the driver. The XT60 is keyed, so the risk is at the solder joints and ferrules. Plugging the XT60 in live can also ring Buck A's input above 36 V.
11. **Ground loops.** The diagram routes ground in a large loop over the top. Run each ground next to its positive wire.
12. **HVIN range discrepancy.** BTT's manual says 8–60 V, its wiki table 8–56 V. 36 V is inside both.
13. **Fan on the driver's FAN header.** BTT's schematic shows the header is fed from the 24V pin (S11), not HVIN, so it carries 24 V in this build. BTT publishes no current rating for the header: read the fan's label and keep it at about 0.2 A or less, otherwise solder the fan to Buck A. Plug it in with + toward the LEDs; the board does not protect a reversed fan. A seized fan is not detected. See [components/fan.md](components/fan.md).
14. **Shared terminals carry a lot.** The HVIN terminals now carry the motor current plus Buck A's feed through twin ferrules (P3 + P5, G1 + G3). The driver terminal's current rating is not stated in the manual text. If a twin ferrule or the terminal runs warm, split Buck A's feed onto its own point.
15. **Solder joints on the converter pads are the only terminations there.** They need strain relief; a lifted pad on Buck A OUT+ or OUT− drops the 24 V net, including the TMC 24V pin and the fan fed from it. Losing S11 stops the fan and the driver chip together, so the motor cannot run uncooled.
16. **Ground path runs through the converter modules.** It assumes IN− and OUT− are common on each board; check continuity before first power-on.
17. **ESP current peaks.** Worst case about 0.4–0.5 A with WiFi transmitting. Buck B's 3 A rating covers this easily; the small 0.5 A alternatives would not.
18. **A miswired logic harness fails silently.** The firmware does not test the SPI link at boot (`AutoLee/AutoLee.ino:546-571`). Without working SPI writes the driver keeps its output stage off and the motor never holds. With only SDO (MISO) broken, StallGuard readings stay flat and calibration cannot detect the stops, so the press drives into them. Beep the harness before power-on and keep a hand on the E-stop for the first calibration ([wiring/build-order.md, Step 7.3](wiring/build-order.md#step-73-first-calibration)).
19. **The 1.5 mm housing at the driver holds by friction only.** Vibration or a pulled harness can walk it partly out, which drops signals one at a time. Tie the harness down close to the driver.
20. **GPIO8 is a boot-mode pin.** It carries the TMC chip select, and the driver pulls its CFG pins low on-board. BOOT-button flashing may fail with Dupont housing B plugged in; unplug it if so (inference, not tested; see [components/esp32-c6.md](components/esp32-c6.md)).
21. **The Dupont crimper may not grip 26 AWG.** README item 11's crimper is listed for 0.25–1.5 mm²; 26 AWG is about 0.13 mm². A loose crimp on a harness lead gives an intermittent signal. Test-crimp a spare lead and tug it first ([wiring/terminations.md](wiring/terminations.md)).

## Mechanical/operational safety

The machine can crush fingers; StallGuard only detects brass jams, not hands. Never run it unattended. Mains wiring on the 36 V version is lethal if done wrongly. See the warnings in the main `README.md`.
