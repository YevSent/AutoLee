# Open questions and unverified items

## Wire lengths

The lengths in [cable-schedule.md](wiring/cable-schedule.md) are estimates. Measure these on a built machine ([Step 3.7](wiring/build-order.md#step-37-route-and-measure-the-cable-paths)):

- motor connector to driver
- driver housing to display
- ON/OFF switch to E-stop
- E-stop to driver
- fan to driver

## Screw lengths to check

Measured on the 3MF's parts, these [BOM](../BOM.md#hardware-fasteners--inserts) screws are longer than their holes and would bottom out before they clamp. Not tried on a built machine.

| Joint | BOM screw | Room | Length that fits |
|---|---|---|---|
| BF12 (20 mm thick) to Frame-Bottom | M5×40 | 30.5 mm | M5×30 |
| BK12 (25 mm thick) to Frame-Top | M5×40 | 39.2 mm | M5×40 with a 1 mm washer |
| Driver housing to backplane | M3×10 | about 8 mm | M3×8 |
| Buck A and Buck B (1.6 mm board) to driver housing | M3×8 | 6.6 mm | M3×6 |
| Display mount to Frame-Top | M4×20 | 14.8 mm | M4×12 |

The other screws fit: M4×16 (backplane, motor mount, motor), M5×25 (sled mount), M5×40 (sled clamp), M3×5 (driver), M3×30 (fan) and M3×10 (housing lid).

## Power and wiring

| Item | Status |
|---|---|
| PSU output voltage | Not measured |
| PSU terminal order and voltage selector | Drawn as on similar supplies. Go by the marks on your unit |
| PSU size | Drawn at the casing's inside, 113 × 50 mm. Measure yours before printing the casing |
| Converter modules | Pad names, mounting holes and Buck A's size not confirmed |
| Buck A inside the driver housing | Inferred from the housing's bosses |
| Redesigned driver housing for Buck B | Not yet printed or test-fitted |
| ESP board's 5 V current | Estimated 0.4–0.5 A worst case |
| Switch and E-stop terminals | Assumed screw terminals; could be spade or solder |
| Driver's 12-pin connector | 1.5 mm pitch measured from BTT's drawing. Check with calipers before buying the housing |
| FAN header | Rating and connector type not published |
| Fan current | Not known for BOM item 8; read the label |
| CFG header empty in SPI mode | Inferred from the shared pins |
| BOOT-button flashing with housing B plugged in | May fail; not tested |

## Mechanical

| Item | Status |
|---|---|
| Frame-Bottom to the press | Two 8 mm holes in its front corners, 38.5 mm apart. No screws are listed |
| Guide-post fixings | The designer's photos show a hex fixing on each post, on top of the post clamp. Assumed to be the press's own |
| XT60 screws | Two 3 mm holes, 20.5 mm apart. No screws are listed |
| Driver housing lid screws | 2 × M3×10 into Ø3.7 mm holes without inserts. Whether M3 bites there is not stated |
| PSU casing lid screws | Length not stated. The holes suit M3 screws and M3 inserts |
| E-STOP housing | Its inside is 56.2 mm square, and a NEMA 23 is nominally 57 mm: measure your motor. How the housing is held is not stated |
