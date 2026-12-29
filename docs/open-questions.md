# Open questions and unverified items

## Wire lengths

The lengths in [cable-schedule.md](wiring/cable-schedule.md) are estimates. Measure these on a built machine ([Step 3.7](wiring/build-order.md#step-37-route-and-measure-the-cable-paths)):

- motor connector to driver
- driver housing to display: about 330 mm by the CAD, 380 mm with the 300 mm screw
- ON/OFF switch to E-stop
- E-stop to driver
- fan to driver

## Screw lengths to check

Measured on the 3MF's parts, these screws from the designer's list are longer than their holes and would bottom out before they clamp. Not tried on a built machine.

| Joint | Designer's screw | Room | Length that fits |
|---|---|---|---|
| BF12 (20 mm thick) to Frame-Bottom | M5×40 | 30.5 mm | M5×30 |
| BK12 (25 mm thick) to Frame-Top | M5×40 | 39.2 mm | M5×40 with a 1 mm washer |
| Driver housing to backplane, countersunk | M3×10 | 8.9 mm | M3×8, already changed in the [BOM](../BOM.md#bolts--screws) |
| Controlpanel mount (display) to Frame-Top | M4×20 | 14.7 mm | M4×12, already changed in the [BOM](../BOM.md#bolts--screws) |

The other screws fit: M4×16 (backplane, motor mount, motor), M5×25 (sled mount), M5×40 (sled clamp), M3×5 (driver), M3×6 (Buck A and Buck B), M3×30 (fan) and M3×10 (housing lid).

## Power and wiring

| Item | Status |
|---|---|
| PSU output voltage | Not measured |
| PSU terminal order and voltage selector | Drawn as on similar supplies. Go by the marks on your unit |
| PSU size | Drawn at the casing's inside, 113 × 50 mm. Measure yours before printing the casing |
| Converter modules | Pad names, mounting holes and Buck A's size not confirmed |
| Wires under the converters | Both boards fit the posts on the test plate, Buck A with its four wires on. Not tried yet: P8 and S11 together at Buck B's IN+, and all wires in the real housing |
| Harness, P2 and P3 behind the converters | Routes from the CAD, not yet test-fitted. Each strip beside the posts is about 8 mm wide |
| SPI over a 370–420 mm harness | Not tested at 4 MHz. Fallback: 2 MHz ([logic-harness.md](wiring/logic-harness.md#length)) |
| Converter pad holes | Size not confirmed. P5 and G3 (18 AWG) must fit through, and so must P8 and S11 together at Buck B IN+ |
| Buck A inside the driver housing | Inferred from the housing's bosses |
| Redesigned driver housing for Buck B | Posts checked on a test plate, with [Buck B turned round](components/power-conversion.md#buck-b-is-turned-round); the whole housing is not yet printed or test-fitted. By the CAD the lid clears Buck B by about 0.9 mm |
| ESP board's 5 V current | Estimated 0.4–0.5 A worst case |
| Switch terminals | Screw terminals according to the BOM switch's listing; not checked on the part |
| E-stop | Solder tabs, seen on the real part. Its DC rating isn't confirmed: it needs at least 40 V DC and 10 A |
| FAN header | Rating and connector type not published |
| Fan current | Not known for BOM item 8; read the label |
| CFG header empty in SPI mode | Inferred from the shared pins |
| BOOT-button flashing with housing B plugged in | May fail; not tested |

## Mechanical

| Item | Status |
|---|---|
| Frame-Bottom to the press | Three 8 mm holes: two in its front corners, 38.4 mm apart, and one at the back in the middle. No screws are listed, and whether the back one is used isn't stated |
| Guide-post fixings | The designer's photos show a hex fixing on each post, on top of the post clamp. Assumed to be the press's own |
| XT60 screws | Not on the designer's list. By Amass's XT60E1-M drawing (holes 20.5 mm apart, 4 mm flange with M2.5-size nuts) and the housing's 4 mm wall with two Ø3 mm holes: 2 × M2.5×8 from outside, connector inside. Not tried. Its 12.1 mm wide rim overlaps the fan by about 1 mm, the 1 mm of wall in front of its nose may keep the plug from seating fully, and a screw head wider than 4.5 mm may touch the plug |
| Controlpanel mount's M4 insert | Its hole in Frame-Top is Ø6.1 mm, in both the stock part and v2, so a 6 mm insert is loose there: glue it in ([Step 3.1](wiring/build-order.md#step-31-fit-the-heat-inserts)). Not tried |
| Ball screw kit's parts | Drawn from the kit drawing, Sorotec's BK12 datasheet and sellers' photos, not from the kit itself. The BK12's cover plate faces the thread in the designer's photos. The optional grease nipple clears the backplane by the CAD. Not tried |
| Heat inserts in the linked kits | Outside diameters not confirmed. Sizes to buy: [BOM: Heat Inserts](../BOM.md#heat-inserts) |
| Driver housing's two M4 screws | Not on the designer's list, which has only the M3 at the bottom. By the CAD, the two countersunk Ø4.4 mm holes in its back wall line up with Frame-Top's lower two inserts for the backplane. 2 × M4×20 countersunk go 7 mm into them, M4×16 only 3 mm. Not tried; the holes could also be meant only for a hex key |
| Driver housing lid screws | 2 × M3×10 through the lid's Ø3.7 mm holes into Ø4.1 mm holes in the housing's side blocks. M3 can't grip there without an insert. The designer's list has none, so the [BOM](../BOM.md#heat-inserts) adds two |
| Controlpanel mount's holes | The screw hole is Ø3.4 mm in the 3MF, too small for the M4 screw on the designer's list: drill it to 4.5 mm. The four Ø2.0 mm holes for the display are 17.6 mm apart, but the board's M2 threads are 17.0 mm apart ([Waveshare's drawing](https://www.waveshare.com/w/upload/2/28/ESP32-C6-Touch-LCD-1.47-details-size.jpg)): open them to 2.5 mm if a screw binds. Not tried |
| C14 inlet screws | The lid's two holes are 42 mm apart. Many C14 inlets have 40 mm: measure yours before you press the inserts in. The holes are 10 mm deep, so M3×10 fits; not tried |
| PSU casing lid screws | Not on the designer's list. By the CAD: 2 × M3×8 countersunk through the casing's 2 mm walls into M3 inserts in the lid's 7 mm side tabs. Not tried |
| Clamp for the 36 V lead | The lid has two Ø4.3 mm insert holes beside the lead's slot, but the 3MF has no part for them. [Our clamp](mechanical/3d-model-parts.md) fits the CAD and grips wires 1.8–2.8 mm thick. Not printed or tried |
| E-STOP housing | Its inside is 56.2 mm square, and a NEMA 23 is nominally 57 mm: measure your motor. How the housing is held is not stated |
