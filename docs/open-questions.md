# Open questions and unverified items

## Wire lengths

The supplied 3MF holds print parts, not an assembly, so lengths in [wiring/cable-schedule.md](wiring/cable-schedule.md) are estimates. Any one of these resolves it:

1. The assembled STEP (`AutoLeeConcept-v1.7.1.step` or the full assembly). STEP geometry can be parsed and routes measured between mounting points.
2. Five measurements from the built machine, in mm: motor connector to driver terminals; driver housing to display; driver housing to power inlet or XT60; E-stop to driver; fan to driver (whether the fan's leads reach the driver's FAN header).
3. An assembled render from MakerWorld, using the 270 mm backplane as the scale.

## Power chain

| Item | Status |
|---|---|
| PSU no-load output voltage | Not measured; generic "36V 10A 360W" supply |
| LM2596 module pad names and output-trim range | Standard IN+/IN−/OUT+/OUT− assumed; confirm silkscreen and that 5.0 V is reachable |
| LM2596 board size and mounting | Not known; bigger than the small regulators and no mounting holes known |
| Buck A and Buck B inside the driver housing | Buck A likely (36 V housing is 160 mm long with extra bosses; README gives 2 × M3 inserts for it). Buck B goes on the back plate directly above Buck A with 2 × M3 inserts. The 3MF's housing has no bosses for them; [`AutoLee-DriverHousing-BuckB.FCStd`](../model/freecad/AutoLee-DriverHousing-BuckB.FCStd) adds two (Buck A's copied 22.75 mm higher, clear of the access holes for the backplane screws). Not yet printed or test-fitted |
| Actual ESP board 5 V current | Estimated 0.4–0.5 A worst case from the chip datasheet plus an assumed 50–100 mA for the rest; measure with a USB power meter |
| Twin (dual-wire) ferrules | Needed for the HVIN terminals (two 18 AWG wires each); not stated as included in the [BOM](../BOM.md#wiring-supplies) ferrule kit |
| Module pads: how many wires fit, and IN−/OUT− common on the board | Assumed at most two wires per pad and common grounds; confirm on the boards |
| Switch and E-stop terminal types | Assumed screw terminals from photos; confirm (fork vs spade vs solder) |
| Driver 12-pin connector pitch | 1.5 mm, measured from BTT's dimension drawing (housing 19.51 mm wide); BTT does not name the connector. Confirm with calipers before buying the housing: outer pin centres 16.5 mm apart |
| Logic-harness housing and pre-crimped leads | Not in the [BOM](../BOM.md): 12-way 1.5 mm housing (JST ZHR-12 or compatible) and 12 pre-crimped 26 AWG leads, 300 mm |
| Dupont crimper die for 26 AWG | README item 11's crimper is listed as 0.25–1.5 mm²; 26 AWG is about 0.13 mm². Test-crimp a spare lead and tug it |
| Solder, flux and heat-shrink | Needed for XT60 cups and module pads; not in the [BOM](../BOM.md) |

## Other component facts not confirmed

| Item | Status |
|---|---|
| Driver FAN header current rating | Not published; the BTT wiki suggests a 30 × 30 × 10 fan. About 0.2 A taken as the comfortable limit |
| Fan current (BOM item 8) | Not known for the exact model; read the label. Much above about 0.2 A → solder to Buck A instead |
| Driver terminal pitch and max wire size | Not stated in the manual text |
| Driver VIO range | Not stated in the manual text |
| ESP32-C6 board dimensions | Only in Waveshare's image (the wiki refuses automated fetches); the non-touch sibling is 36.37 × 20.32 mm. 172 × 320 is the display resolution, not the outline |
| DriverHousingLid 36v screws | BOM lists 2 × M3×10 for the lid. They go through the two holes in the lid's side walls (near the backplane end) into the housing's two side blocks, which have Ø3.7 mm holes in the model and no inserts. Whether M3 bites in those holes as printed is not stated |
| "XT60 mount" (BOM fasteners) | No printed part has this name. Step 3.6 fits the XT60 into the E-STOP housing. Is the "XT60 mount" the E-STOP housing's opening, or a part missing from the 3MF? |
| Purpose of the three square holes in the E-stop housing | Not determinable from the 3MF preview |
| E-STOP housing on the motor | It slides over the motor and sits on the motor mount. Its sleeve is 56.2 mm square inside; NEMA 23 is nominally 57 mm, so measure your motor body. How the housing is held there is not stated |
| Whether the "Controlpanel mount" is the display mount | Assumed |
| PSU → XT60 lead length | External; depends on where the PSU enclosure is placed |
| Which cables use which housing opening | Not defined in the 3MF |
| CFG microstep header must be empty in SPI mode | Inferred from shared pins, not stated in the manual |
| GPIO8 (TMC CS) vs BOOT-button flashing | Inferred from the ESP32-C6 boot straps and the driver's CFG pull-downs; not tested. If BOOT-button flashing fails, unplug Dupont housing B ([components/esp32-c6.md](components/esp32-c6.md)) |

## Suggested README additions

The main `README.md` 36 V section does not currently document:
- the SPI jumper settings (MODE header empty);
- the 36→24 V buck converter's input rating (the build uses an LM2596HVS module, 53 V maximum input; a standard LM2596S at 35 V is not safe on 36 V);
- the 24→5 V stage, where it names the Pololu #5267 while the build uses an LM2596S module set to 5.0 V;
- the logic harness: the driver's supplied cable does not fit the ESP32-C6, and the BOM lacks the 12-way 1.5 mm housing and pre-crimped 26 AWG leads ([wiring/logic-harness.md](wiring/logic-harness.md)).
