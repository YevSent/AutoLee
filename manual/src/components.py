"""Realistic components of the interactive manual: one drawing each, placed on the machine and on the bench.

Usage:  python3 -I manual/src/components.py <out.json>

manifest.json includes the output. A component is drawn once, at its own origin, and every use is a placement of it.
All sizes are in mm. Sources: driver and ESP board measured from the makers' CAD (no maker mesh is copied); fan,
motor and converters from BOM.md and docs/components; multimeter, crimps and XT60 are schematic.

Draw only what a builder looks for, connects or checks. Chip markings, unused pin names and small board parts are left out.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from drawings import (COPPER, FERRULE, GOLD, HILITE, INK, IVORY, SILK, SILVER, WIRE, Meter, Shapes, arrow, box, cyl,
                      dupont, ferrule, fork, jumper, outline, paint, part, save, slab_x, slab_y, slab_z, solder, strands,
                      text, tube, xt60_female, XT60_PIN, XT60_SHELL)

CHIP, PCB, HOLE, PLASTIC, FRAME = "#2a2e33", "#30363b", "#14171a", "#212528", "#ff7a2e"


def text_up(t: str, x: float, y: float, z: float, h: float, color: str = SILK) -> list:
    return text(t, x, y, z, h, color, (0, 1, 0), (-1, 0, 0))


# ---------- ESP32-C6-Touch-LCD-1.47: rear side up, USB end at +y ----------
ESP_NAME = "ESP32-C6-Touch-LCD-1.47"
# Printed names of the pins the build uses, by header position ("top" and "bottom" row of docs/wiring/logic-harness.md)
ESP_PINS = {"top": {1: "6", 2: "5", 3: "4", 4: "3", 5: "2", 6: "1", 10: "GND", 11: "VBUS"},
            "bottom": {1: "7", 2: "8", 8: "3V3", 9: "GND", 10: "GND"}}
ESP_ROW_X = {"top": -8.92, "bottom": 8.87}


def esp_pin_y(position: int) -> float:
    """y of a header position, counted from 1 as in docs/wiring/logic-harness.md."""
    return -15.75 + 2.54 * (position - 1)


def esp_board() -> Shapes:
    s = [paint("#24282c"), slab_z(-12.28, 12.28, -22.25, 22.25, -2.6, 2.15, 5.75),
         paint("#0c0e10"), slab_z(-11.03, 11.03, -21, 21, -2.85, -2.6, 4.6),
         paint(PCB), slab_z(-12.04, 12.04, -22, 22, 2.15, 3.35, 5.5),
         paint(SILVER), slab_y(-4.5, 4.5, 3.35, 6.6, 14.95, 22.48, 1.55), slab_z(-5.8, 5.6, 5.5, 11, 3.4, 5.2, .5),
         paint("#8d949a"), box(-4.6, 1.5, 10.2, 10.6, 5.2, 5.25),
         paint("#101214"), slab_y(-3.7, 3.7, 4.1, 5.85, 22.48, 22.5, .85),
         paint(CHIP), box(-3.5, 3.5, -16, -9, 3.35, 4.25)]
    for x in (-8.5, 8.5):
        for y in (-19.5, 19.5):
            hexagon = [[x + 2 * math.cos(math.radians(60 * i + 30)), y + 2 * math.sin(math.radians(60 * i + 30))] for i in range(6)]
            s += [paint("#cfa04a"), ["prism", "z", hexagon, 3.35, 7.4], paint("#5b4517"), cyl("z", [x, y, 0], 1.0, 7.4, 7.42, 20)]
    for side in (-1, 1):   # BOOT and RST
        def across(a: float, b: float) -> list:
            return sorted((side * a, side * b))
        s += [paint("#2b2f33"), box(*across(7.7, 10.6), 12.2, 16.8, 3.35, 6.4),
              paint(SILVER), box(*across(7.6, 10.7), 12.1, 12.5, 3.35, 6.0), box(*across(7.6, 10.7), 16.5, 16.9, 3.35, 6.0),
              paint("#e8e8e4"), box(*across(10.6, 11.7), 13.3, 15.7, 4.2, 5.7)]
    for row, x in (("top", -11.1), ("bottom", 11.1)):
        s += [text_up(name, x, esp_pin_y(i), 3.36, .8) for i, name in ESP_PINS[row].items()]
    return s + [text_up("BOOT", -6.3, 14.5, 3.36, 1.0), text_up("RST", 6.3, 14.5, 3.36, 1.0)]


def esp_headers() -> Shapes:
    s = []
    for x in ESP_ROW_X.values():
        s += [paint("#1f2326"), box(x - 1.27, x + 1.27, -17.02, 10.92, 3.35, 5.9), paint(GOLD)]
        s += [box(x - .32, x + .32, esp_pin_y(i) - .32, esp_pin_y(i) + .32, 5.9, 12.35) for i in range(1, 12)]
    return s


PX = 17.75 / 172   # mm per display pixel


def px(x: float) -> float:
    return (86 - x) * PX


def py(y: float) -> float:
    return (160 - y) * PX


def esp_screen(lit: bool) -> Shapes:
    """The 172 x 320 display; lit shows the main screen (layout: AutoLee/ui_touch.h), top at the USB end."""
    if not lit:
        return [paint("#0c0e10"), box(px(172), px(0), py(320), py(0), -2.95, -2.85)]

    def rect(x: float, y: float, w: float, h: float, r: float, color: str, z: float) -> Shapes:
        return [paint(color), slab_z(px(x + w), px(x), py(y + h), py(y), -z, -2.85, max(.01, r * PX))]

    def line(t: str, y: float, cap: float, color: str) -> list:
        return text(t, 0, py(y), -3.06, cap * PX, color, (-1, 0, 0), (0, 1, 0))

    return [*rect(0, 0, 172, 320, 0, "#050505", 2.95), *rect(6, 80, 160, 24, 11.4, "#3a2b12", 3.0),
            *rect(16, 168, 140, 36, 8, "#1f6feb", 3.0), *rect(16, 216, 140, 36, 8, "#3a3a3a", 3.0),
            *rect(0, 260, 172, 60, 0, "#0c0c0c", 2.98), *rect(16, 268, 140, 44, 8, "#00d800", 3.0),
            line("AutoLee", 25, 19, "#ffffff"), line("NOT CALIBRATED", 92, 8.8, "#ffd37c"),
            line("0", 134, 34, "#00ff00"), line("Batch Run", 186, 11.5, "#ffffff"),
            line("Settings", 234, 11.5, "#ffffff"), line("RUN", 290, 16, "#000000")]


# ---------- BTT TMC5160T Plus: component side +z, screw terminals at +y ----------
TMC_NAME = "BTT TMC5160T Plus"
TERMINAL_X = {name: 12.23 + 5 * i for i, name in enumerate(("B1", "B2", "A1", "A2", "GND", "8-60V"))}
FAN_PIN_Y = {"red": 18.11, "black": 15.57}   # + is the end nearer the LEDs
LED_Y = {"HV": 27.9, "VIO": 25.3, "24V": 22.8}


def tmc_board() -> Shapes:
    s = [paint(PCB), slab_z(-4, 54, 0, 50, -1.6, 0, 3.6)]
    for x, y in ((0, 4), (50, 4), (0, 46), (50, 46)):
        s += [paint(GOLD), cyl("z", [x, y, 0], 3.5, 0, .06), paint(HOLE), cyl("z", [x, y, 0], 1.78, .06, .1)]
    profile = [[39.62, 0], [50.12, 0], [50.12, 9.5], [48.6, 18], [41.2, 18], [40.4, 11], [39.62, 10]]
    for i in range(3):
        s += [paint("#2c3136"), ["prism", "x", profile, 9.45 + 10 * i, 19.42 + 10 * i]]
    for x in TERMINAL_X.values():
        s += [paint("#1a1d20"), cyl("z", [x, 44.75, 0], 2.15, 18, 18.05), paint(SILVER), cyl("z", [x, 44.75, 0], 1.85, 18.05, 18.3),
              paint("#565d63"), box(x - 1.6, x + 1.6, 44.5, 45, 18.3, 18.36)]
    for x in (2.43, 47.5):   # bulk capacitors
        s += [paint("#454b51"), tube([[x, 35.73, z] for z in (0, 1.6, 2.2, 2.8, 19.2, 19.8)], [6.25, 6.25, 5.9, 6.25, 6.25, 5.7], 40),
              paint(SILVER), cyl("z", [x, 35.73, 0], 5.5, 19.8, 20)]
    s += [paint(CHIP), box(20.96, 27.96, 10.29, 17.29, 0, 1.5)]
    s += [paint(IVORY), box(8.48, 27.98, 0, .7, 0, 6.3), box(8.48, 27.98, 3.1, 3.8, 0, 6.3), box(8.48, 9.3, .7, 3.1, 0, 6.3),
          box(27.16, 27.98, .7, 3.1, 0, 6.3), box(9.3, 27.16, .7, 3.1, 0, 1.2), paint(SILVER)]        # 12-pin connector
    s += [box(10.25 + 1.5 * k, 10.77 + 1.5 * k, 2, 2.55, 1.2, 5.5) for k in range(12)]
    s += [paint("#e03131"), cyl("z", [10.5, 5.3, 0], .6, 0, .1, 20), text("1", 12.4, 5.3, .02, 1.6)]    # position 1 of the 12-pin connector
    s += [paint(IVORY), box(29.9, 40.9, .2, 3.2, 0, 2), paint(CHIP), box(30.4, 40.4, 3.0, 4.7, .2, 2.6)]   # second connector, not used
    for name, y in LED_Y.items():
        s += [paint("#cfeccd"), box(50.7, 52.3, y - .4, y + .4, 0, .6), text(name, 48.6, y, .02, 1.0)]
    s += [text(t, x, 38.6, .02, 1.5, SILK, (-1, 0, 0), (0, -1, 0))   # printed upside down, as on the board
          for t, x in (("B1", 12.23), ("B2", 17.23), ("A1", 22.23), ("A2", 27.23), ("+HVIN−", 34.73))]
    return s + [text_up("FAN", 46.3, 16.8, .02, 1.2), text("+", 46.3, 19.4, .02, 1.3), text("−", 46.3, 14.2, .02, 1.3),
                text_up("Mode", 46.8, 10.3, .02, 1.0)]


MODE_BOX, CFG_BOX = (48.14, 53.22, 7.74, 12.82), (-3.79, 1.29, 8.47, 26.25)


def pin_header(bounds: tuple, xs: tuple, ys: list) -> Shapes:
    return [paint(PLASTIC), box(*bounds, 0, 2.54), paint(GOLD),
            *(box(x - .32, x + .32, y - .32, y + .32, 2.54, 8.54) for x in xs for y in ys)]


def tmc_mode() -> Shapes:
    return pin_header(MODE_BOX, (49.41, 51.95), [9.01, 11.55])


def tmc_cfg() -> Shapes:
    return pin_header(CFG_BOX, (-2.52, .02), [9.74 + 2.54 * i for i in range(7)])


def tmc_fan_header() -> Shapes:
    return [paint(PLASTIC), box(47.9, 53.9, 12.84, 20.84, 0, 1), box(47.9, 48.7, 12.84, 20.84, 1, 7), box(53.1, 53.9, 12.84, 15, 1, 7),
            box(53.1, 53.9, 18.7, 20.84, 1, 7), box(48.7, 53.1, 12.84, 13.6, 1, 7), box(48.7, 53.1, 20.1, 20.84, 1, 7),
            paint(SILVER), box(50.6, 51.2, 15.27, 15.87, 1, 5.5), box(50.6, 51.2, 17.81, 18.41, 1, 5.5)]


# ---------- NEMA 23 on its side, shaft towards -x (57 x 57 x 82, shaft d8) ----------
MOTOR_NAME = "NEMA 23 stepper motor"


def motor() -> Shapes:
    def block(x0: float, x1: float, half: float, chamfer: float) -> list:
        z, h, c = 28.5, half, chamfer
        return ["prism", "x", [[-h + c, z - h], [h - c, z - h], [h, z - h + c], [h, z + h - c], [h - c, z + h], [-h + c, z + h],
                               [-h, z + h - c], [-h, z - h + c]], x0, x1]

    s = [paint("#b4babf"), slab_x(-28.5, 28.5, 0, 57, -41, -36, 4), block(-36, -26, 27.6, 7), paint("#33383c"), block(-26, 28, 27.2, 7),
         paint("#b4babf"), block(28, 41, 27.6, 7), paint("#d3d8db"), cyl("x", [0, 0, 28.5], 19.05, -42.6, -41),
         paint("#e1e5e7"), cyl("x", [0, 0, 28.5], 4, -62, -42.6), paint("#9aa1a6"), box(-61, -49, -4.05, 4.05, 31.9, 32.2)]
    for y in (-23.57, 23.57):
        for z in (4.93, 52.07):
            s += [paint("#17191b"), cyl("x", [0, y, z], 2.5, -41.05, -41), cyl("x", [0, y, z], 2.2, 41, 41.4)]
    return s + [paint("#ded9cc"), slab_x(-9, 9, 2, 11, 41, 46, 1.5), paint("#e6e8e8"), slab_z(-18, 20, -13, 13, 55.7, 55.8, 1.5),
                text("NEMA 23", 1, 0, 55.82, 5.5, INK)]


# ---------- LM2596 module, 43 x 21, components up ----------
BUCK_A_NAME, BUCK_B_NAME = "Buck A · LM2596HVS (36 → 24 V)", "Buck B · LM2596S (24 → 5 V)"
BUCK_PAD = {"IN+": (2.2, 18.8), "IN-": (2.2, 2.2), "OUT+": (40.8, 18.8), "OUT-": (40.8, 2.2)}
BUCK_HOLES = ((6.07, 18.75), (36.07, 2.75))   # over the driver housing's two inserts


def pad(at: list, name: str, z: float = 1.7) -> list:
    """A pad of a module placed at `at`, in world coordinates."""
    return [at[0] + BUCK_PAD[name][0], at[1] + BUCK_PAD[name][1], z]


def under(at: list, name: str, leave: tuple, r: float) -> list:
    """First points of a wire at a pad: it comes up through the hole from below and is bent flat right under the board,
    in the direction `leave`, away from the mounting post."""
    x, y, _ = pad(at, name)
    return [[x + leave[0] * d, y + leave[1] * d, z] for d, z in ((0, -.1), (r, -.75 * r), (2.2 * r, -r - .2), (4 * r, -r - .3))]


def buck(chip: str) -> Shapes:
    def can(x: float, y: float, r: float, h: float) -> Shapes:
        return [paint("#30353b"), tube([[x, y, z] for z in (1.6, 2.6, 3.1, 3.6, h - .5, h)], [r, r, r - .3, r, r, r - .4], 36),
                paint(SILVER), cyl("z", [x, y, 0], r - .6, h, h + .15)]

    s = [paint("#2b59a8"), slab_z(0, 43, 0, 21, 0, 1.6, .8)]
    for name, (x, y) in BUCK_PAD.items():
        s += [paint(GOLD), box(x - 1.7, x + 1.7, y - 1.7, y + 1.7, 1.6, 1.68), paint(HOLE), cyl("z", [x, y, 0], .75, 1.68, 1.72, 18),
              text(name.replace("-", "−"), x + (.4 if name[0] == "I" else -.2), y + (-2.8 if y > 10 else 2.8), 1.62, 1.15),
              paint(GOLD), box(x - 1.7, x + 1.7, y - 1.7, y + 1.7, -.06, 0), paint(HOLE), cyl("z", [x, y, 0], .75, -.1, -.06, 18)]
    for x, y in BUCK_HOLES:
        s += [paint(HOLE), cyl("z", [x, y, 0], 1.55, 1.6, 1.64, 24)]
    s += can(10.3, 10.5, 3.9, 11.5) + can(33.4, 10.5, 3.9, 11.5)
    s += [paint(CHIP), box(15.4, 25.2, 9.6, 18.2, 1.9, 6), paint(SILVER), box(15.4, 25.2, 18.2, 19.4, 1.6, 2.9)]
    return s + [text(chip, 20.3, 14.2, 6.02, 1.45, SILK),
                paint("#3b4147"), slab_z(13.6, 20.8, .6, 6.6, 1.6, 5.4, 2.2),
                paint("#2b62c9"), box(25.8, 29.2, 9.8, 19.2, 1.6, 11.6), paint(GOLD), cyl("z", [27.5, 17.4, 0], 1.15, 11.6, 12.6, 24),
                paint("#6d5520"), box(26.5, 28.5, 17.2, 17.6, 12.6, 12.65)]


def pad_rings(at: list, *names: str) -> Shapes:
    s: Shapes = []
    for n in names:
        x, y, _ = pad(at, n)
        s += outline(x - 1.7, x + 1.7, y - 1.7, y + 1.7, 1.62, .7)
    return s


# ---------- Fan 40 x 40 x 20 ----------
FAN_NAME = "Fan 40 × 40 × 20 mm, 24 V"


def fan() -> Shapes:
    c = [20, 20, 0]

    def blade(k: int) -> list:
        out = []
        for start, sweep, order in ((0, 30, range(7)), (34, 36, range(6, -1, -1))):
            for i in order:
                r, a = 8 + i / 6 * 10, math.radians(360 / 7 * k + start + i / 6 * sweep)
                out.append([c[0] + r * math.cos(a), c[1] + r * math.sin(a)])
        return ["prism", "z", out, 18.2, 18.8]

    def strut(deg: float) -> list:
        a = math.radians(deg)
        u, n = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        return ["prism", "z", [[c[0] + u[0] * r + n[0] * w, c[1] + u[1] * r + n[1] * w] for r, w in ((8, -1), (19.4, -1), (19.4, 1), (8, 1))], 19, 19.8]

    s = [paint("#2a2e32"), slab_z(0, 40, 0, 40, 0, 4, 3)]
    s += [slab_z(x, x + 9, y, y + 9, 4, 16, 2.5) for x, y in ((0, 0), (31, 0), (0, 31), (31, 31))]
    s += [cyl("z", c, 19.6, 4, 16, 56), slab_z(0, 40, 0, 40, 16, 18, 3), paint("#0e1012"), cyl("z", c, 18.8, 18, 18.1, 64), paint("#4a5157")]
    s += [blade(k) for k in range(7)]
    # the side the air leaves on: struts over the blades hold the motor with the label
    s += [paint("#33393e"), cyl("z", c, 8.6, 18.1, 19.8, 48), *(strut(d) for d in (45, 135, 225, 315)), paint("#0e1012")]
    s += [cyl("z", [x, y, 0], 2.1, 18, 18.1) for x in (4, 36) for y in (4, 36)]
    return s + [paint("#eef0f0"), cyl("z", c, 7.4, 19.8, 19.85, 48), text("24 V", 20, 20, 19.87, 2.6, INK)]


# ==================== the components on the machine ====================
# Way round: the inserts allow the driver and the converters to be turned by 180 degrees and the docs do not say which
# way they go. Drawn with the screw terminals up, towards the motor leads. To turn one, change `turn` and `at` here.
FACING_BACK = [[0, 1, 1], 180]            # local x, y, z -> world -X, +Z, +Y (component side towards the lid)
SCREW_300_UP = 50                         # the 300 mm screw raises the motor and the display by this much


def up(at: list) -> list:
    return [at[0], at[1], at[2] + SCREW_300_UP]


part("tmc", TMC_NAME, "electronics", tmc_board() + tmc_mode() + tmc_cfg() + tmc_fan_header(), [25, 70.1, -64.5], FACING_BACK, loose=False)
part("buck-a", BUCK_A_NAME, "electronics", buck("LM2596HVS"), [21, 68.5, 2.25], FACING_BACK, loose=False)
# Buck B is turned half round on its two posts, so that its IN pads are at Buck A's OUT end
B_AT, B_FACING = [-21.14, 68.5, 45.5], [[1, 0, 0], -90]      # local x, y, z -> world +X, -Z, +Y
part("buck-b", BUCK_B_NAME, "electronics", buck("LM2596S"), B_AT, B_FACING, loose=False)
part("fan", FAN_NAME, "electronics", fan(), [-30, 73.5, -94.5], loose=False)

MOTOR_AT, SHAFT_DOWN = [.13, 40.31, 132], [[1, -1, 1], 120]    # face on the motor mount (Z 91), shaft on the screw axis
part("motor", MOTOR_NAME, "hardware", motor(), MOTOR_AT, SHAFT_DOWN, loose=False, when="screw=250")
part("motor@300", MOTOR_NAME, "hardware", motor(), up(MOTOR_AT), SHAFT_DOWN, loose=False, when="screw=300", variantOf="motor")

# The standoffs sit on the display mount's flange (17 x 39 hole pattern), the glass flush with its rim, facing front and up.
ESP_AT, ESP_TILT = [.01, -57.45, 46.92], [[0, .92388, .38268], 180]
ESP_ON_MACHINE = esp_board() + esp_headers() + esp_screen(lit=False)
part("esp", ESP_NAME, "electronics", ESP_ON_MACHINE, ESP_AT, ESP_TILT, loose=False, when="screw=250", parent="display-mount")
part("esp@300", ESP_NAME, "electronics", ESP_ON_MACHINE, up(ESP_AT), ESP_TILT, loose=False, when="screw=300", variantOf="esp", parent="display-mount@300")

# ==================== screws, nuts and washers on the machine (3.2 to 3.6, 5.4, 6.7) ====================
# Seats and hole centres are measured on the printed parts; lengths are the BOM's.
HEAD = {2: (3.8, 2), 2.5: (4.5, 2.5), 3: (5.5, 3), 4: (7, 4), 5: (8.5, 5)}                         # socket head: diameter, height
AXIS_DIR = {"x": [1, 0, 0], "y": [0, 1, 0], "z": [0, 0, 1]}


def hex_nut(at: list, seat: float, sgn: int, flats: float, h: float) -> Shapes:
    """Lock nut on z, seat against the part, growing towards sgn."""
    r = flats / math.sqrt(3)
    ring = [[round(at[0] + r * math.cos(math.radians(60 * k)), 3), round(at[1] + r * math.sin(math.radians(60 * k)), 3)] for k in range(6)]
    a, b, c = seat, seat + sgn * h * .72, seat + sgn * h
    return [["prism", "z", ring, *sorted((a, b))], cyl("z", [*at, 0], flats * .46, *sorted((b, c)), 28)]


def fasteners(pid: str, name: str, direction: list, shapes: list, raised: bool = False) -> None:
    """One part per screw or nut; `raised` ones sit on parts that the 300 mm screw lifts."""
    for i, shape in enumerate(shapes, 1):
        spec = {"loose": False, "approx": False, "dir": direction}
        part(f"{pid}-{i}", name, "bolt", shape, **spec, **({"when": "screw=250"} if raised else {}))
        if raised:
            part(f"{pid}-{i}@300", name, "bolt", shape, up([0, 0, 0]), **spec, when="screw=300", variantOf=f"{pid}-{i}")


def screws(pid: str, d: int, length: int, axis: str, seat: float, sgn: int, holes: tuple, raised: bool = False) -> None:
    """Socket head screws; a hole is (x, y, z) with the coordinate along the axis ignored."""
    fasteners(pid, f"M{d} × {length} bolt", [sgn * v for v in AXIS_DIR[axis]],
              [[["bolt", axis, list(c), seat, sgn, d, length, *HEAD[d]]] for c in holes], raised)


SUPPORT = tuple((x, y, 0) for x in (-22.75, 23) for y in (-5.75, 12.5))           # BK12 and BF12: Frame-Top's and Frame-Bottom's inserts
screws("bolt-bk12", 5, 40, "z", 13.8, -1, SUPPORT, raised=True)
screws("bolt-bf12", 5, 40, "z", -167.5, 1, SUPPORT)
screws("bolt-sled-low", 5, 25, "y", -23.6, -1, ((-19.75, 0, -130.25), (20.25, 0, -130.25)))
screws("bolt-sled-high", 5, 25, "y", -20.1, -1, ((-19.75, 0, -106.25), (20.25, 0, -106.25)))
CLAMP = ((0, -24, 0), (-36.75, -40, 0), (37.25, -40, 0))
screws("bolt-clamp", 5, 40, "z", -115.35, 1, CLAMP)
fasteners("nut-clamp", "M5 lock nut", [0, 0, -1], [hex_nut(list(c[:2]), -149.15, -1, 8, 5) for c in CLAMP])

# Ball nut flange: six 5.5 mm holes on a 38 mm circle, no holes on the side of its flats (designer's photos).
# Drawn only through the 10 mm flange: their length depends on the bracket
BALLNUT_AXIS = (.13, 11.81)
fasteners("bolt-ballnut", "M5 screw, ball nut flange", [0, 0, 1], [
    [["bolt", "z", [BALLNUT_AXIS[0] + 19 * math.cos(a), BALLNUT_AXIS[1] + 19 * math.sin(a), 0], -88.35, 1, 5, 10, *HEAD[5]]] for a in map(math.radians, (45, 90, 135, 225, 270, 315))])

# Frame-Bottom to the press's base, through the two 8 mm holes in its front corners; the screw's real size is not known
for i, x in enumerate((-19.4, 19), 1):
    part(f"bolt-base-{i}", "Screw, Frame-Bottom to the press's base", "bolt", [
        ["bolt", "z", [x, -25, 0], -195.5, 1, 6.5, 20, 11, 5]], loose=False, dir=[0, 0, 1])

MOUNT = ((-20.25, -22.5, 0), (20.25, -22.5, 0), (.75, 46.5, 0))                   # 6.5 mm holes: an M4 head needs a washer
fasteners("washer-mount", "M4 washer, 12 mm wide", [0, 0, 1], [[cyl("z", list(c), 6, 64, 65)] for c in MOUNT], raised=True)
screws("bolt-mount", 4, 16, "z", 65, 1, MOUNT, raised=True)
screws("bolt-motor", 4, 16, "z", 96, 1, tuple((x, y, 0) for x in (-23.44, 23.7) for y in (-11.76, 35.38)), raised=True)

# Driver housing to the backplane, from inside, in the countersunk holes (90 degrees) of its 3 mm back wall. The two M4
# go through the backplane into Frame-Top's lower pair of inserts, in place of two of the backplane's own screws
def housing_screw(pid: str, d: int, length: int, x: float, z: float, head_y: float) -> None:
    path = [[x, head_y - t, z] for t in (0, .1, .1 + d / 2, length)]
    part(pid, f"M{d} × {length} countersunk screw", "bolt", [
        tube(path, [d, d, d / 2, d / 2], 24), paint("#5c6469"), cyl("y", [x, 0, z], d * .36, head_y, head_y + .05, 6)],
         loose=False, approx=False, dir=[0, 1, 0])


housing_screw("bolt-housing", 3, 8, 0, -70.5, 62.4)
housing_screw("bolt-housing-m4-1", 4, 20, -20.25, 34, 63.4)
housing_screw("bolt-housing-m4-2", 4, 20, 20.25, 34, 63.4)
screws("bolt-tmc", 3, 5, "y", 70.1, 1, tuple((x, 0, z) for x in (-25, 25) for z in (-60.5, -18.5)))
FAN_HOLES = tuple((x, y, 0) for x in (-26, 6) for y in (77.5, 109.5))
screws("bolt-fan", 3, 30, "z", -98.5, -1, FAN_HOLES)
fasteners("nut-fan", "M3 lock nut", [0, 0, 1], [hex_nut(list(c[:2]), -74.5, 1, 5.5, 4) for c in FAN_HOLES])
screws("bolt-buck-a", 3, 6, "y", 70.1, 1, ((14.93, 0, 21), (-15.07, 0, 5)))
screws("bolt-buck-b", 3, 6, "y", 70.1, 1, ((14.93, 0, 42.75), (-15.07, 0, 26.75)))
screws("bolt-panel", 4, 12, "y", -54.7, -1, ((.5, 0, 12.75),), raised=True)

# The press's own fixings on its guide posts, seen in the designer's photos through the opening in Frame-Top
for i, x in enumerate((-11, 11), 1):
    part(f"post-nut-{i}", "Hex fixing on the guide post, from the press", "bolt", [
        cyl("z", [x, -39.5, 0], 7, -56, -54.8), *hex_nut([x, -39.5], -54.8, 1, 10, 7)], loose=False, dir=[0, 0, 1])

# ==================== XT60, ON/OFF switch and E-stop (3.6) ====================
# XT60E1-M, from Amass's drawing: nose 3, flange 4 (27.1 x 8.2, its rim 12.1), body 4.7, cups 5; M2.5 nuts in the ears, 20.5 apart.
# It sits inside the housing: the flange on the 4 mm end wall, the nose in the keyed slot, the screws from outside.
def xt60_panel() -> Shapes:
    """Mating side towards -z, flange at z -1.7 to 2.3, solder cups up to z 12."""
    rim = [[-10.3, -4.1], [-8.4, -6.05], [8.4, -6.05], [10.3, -4.1], [10.3, 4.1], [8.4, 6.05], [-8.4, 6.05], [-10.3, 4.1]]
    nose = [[x * .97, y] for x, y in XT60_SHELL]
    s = [paint("#e6b422"), slab_z(-13.55, 13.55, -4.1, 4.1, -1.7, 2.3, 1.5), ["prism", "z", rim, -1.7, -.6],
         ["prism", "z", nose, -4.7, -1.7], ["prism", "z", nose, 2.3, 7],
         paint("#5b460c"), ["prism", "z", [[x * .86, y * .78] for x, y in XT60_SHELL], -4.75, -4.7]]
    for x in (-10.25, 10.25):
        s += [paint(SILVER), ["prism", "z", [[x + 2.85 * math.cos(math.radians(60 * k)), 2.85 * math.sin(math.radians(60 * k))] for k in range(6)], 2.3, 2.36],
              paint("#33290a"), cyl("z", [x, 0, 0], 1.05, 2.36, 2.4), cyl("z", [x, 0, 0], 1.5, -1.75, -1.7)]
    for x in XT60_PIN.values():
        s += [paint(GOLD), cyl("z", [x, 0, 0], 1.75, -4.9, -4.7), cyl("z", [x, 0, 0], 2.4, 7, 12)]
    return s


XT60_IN = [14.5, 68.5, -92.8]
part("xt60-m", "XT60 panel connector, male", "electronics", xt60_panel(), XT60_IN, loose=False)
screws("bolt-xt60", 2.5, 8, "z", -98.5, -1, ((4.35, 68.5, 0), (24.65, 68.5, 0)))

# Screw terminals: a brass plate with its screw 1.2 mm above the plate's middle, room for the fork under the head.
def screw_terminal(axis: str, x: float, y: float, z: float, z0: float, z1: float, sgn: int = 1) -> Shapes:
    """Plate from z0 to z1 with a screw at x, y, z; `axis` ("x" or "y") is the screw's axis, `sgn` the side of its head."""
    def across(a: float, b: float) -> list:
        return sorted((sgn * a, sgn * b))

    def slab(half: float, a: float, b: float, c: float, d: float) -> list:
        n0, n1 = across(a, b)
        return box(x + n0, x + n1, y - half, y + half, c, d) if axis == "x" else box(x - half, x + half, y + n0, y + n1, c, d)

    n0, n1 = across(1.2, 2.8)
    base = x if axis == "x" else y
    return [paint(GOLD), slab(3.2, -.4, .4, z0, z1), paint(SILVER), cyl(axis, [x, y, z], 2.7, base + n0, base + n1, 28),
            paint("#5c6469"), slab(2.1, 2.8, 2.85, z - .35, z + .35), slab(.35, 2.8, 2.85, z - 2.1, z + 2.1)]


# Toggle switch: 12 mm bushing in the round hole beside the fan, lever as in the designer's photos
r_nut = [[round(8.1 * math.cos(math.radians(60 * k)), 3), round(8.1 * math.sin(math.radians(60 * k)), 3)] for k in range(6)]
SWITCH = [
    paint("#24282c"), slab_z(-7.5, 7.5, -13, 13, 4, 19, 1.2), paint(SILVER), slab_z(-8, 8, -13.4, 13.4, 3.9, 5, 1),
    cyl("z", [0, 0, 0], 5.9, -7.5, 4), ["prism", "z", r_nut, -2.4, 0], tube([[0, 0, -7], [0, 2, -14], [0, 4.6, -23], [0, 5, -24.3]], [2, 2.3, 3.1, 2.4], 24),
    *screw_terminal("x", 0, -8, 25, 19, 28.5, -1), *screw_terminal("x", 0, 8, 25, 19, 28.5, -1)]
SW_AT = [20, 97.5, -98.5]
part("switch", "ON/OFF switch", "electronics", SWITCH, SW_AT, loose=False)

# E-stop: 16 mm neck in the hole of the housing's angled face
ESTOP_AT, ESTOP_TILT = [-.1, -3.95, 221.07], [[1, 0, 0], 54.46]
ESTOP_TAB = {"P2": -5.2, "P3": 0}      # x of the tabs the wires are drawn on; which pair is the NC contact is found with the meter
ESTOP = [paint(SILVER), cyl("z", [0, 0, 0], 10.5, 0, 2.2), paint("#1b1e21"), cyl("z", [0, 0, 0], 7.8, -27, 6), paint("#c62828"),
         tube([[0, 0, z] for z in (5, 7, 9, 14, 16.5, 17.5)], [9.5, 13, 14.5, 14.5, 13, 10], 48), paint("#33383c"), cyl("z", [0, 0, 0], 9.9, -13, -3, 24),
         paint("#1d86d1"), cyl("z", [0, 0, 0], 6.9, -28.5, -27)]
for x in (-5.2, 0, 5.2):     # three flat tabs with a hole, from a photo of the BOM's button
    ESTOP += [paint(GOLD), box(x - 1.5, x + 1.5, -.25, .25, -37, -28.5), paint("#17191b"), box(x - .5, x + .5, -.3, .3, -35.5, -33)]
part("estop", "E-stop", "electronics", ESTOP, ESTOP_AT, ESTOP_TILT, loose=False, when="screw=250", parent="estop-housing")
part("estop@300", "E-stop", "electronics", ESTOP, up(ESTOP_AT), ESTOP_TILT, loose=False, when="screw=300", variantOf="estop", parent="estop-housing@300")

# ==================== bench: ESP board (2.1, 6.3, 6.5, 7.1) ====================
part("esp-bench", ESP_NAME, "electronics", esp_board())
part("esp-pins", "Pin headers", "hardware", esp_headers())
part("esp-off", "1.47-inch touch display", "screen", esp_screen(lit=False))
part("esp-ui", "Main screen", "screen", esp_screen(lit=True))
part("usb-plug", "USB-C cable", "cable", [
    paint(SILVER), slab_y(-4.12, 4.12, 3.75, 6.2, 22.6, 29, 1.2), paint("#e9e9e6"), slab_y(-5.9, 5.9, 1.9, 8.1, 29, 31, 2.6),
    slab_y(-6.1, 6.1, 1.7, 8.3, 31, 46, 2.8), tube([[0, 46, 5], [0, 53, 5]], [2.9, 2.1]),
    tube([[0, 52, 5], [2, 58, 4.6], [9, 63, 3.6], [20, 65, 3], [34, 63, 3]], 1.9)])

# ==================== bench: driver (2.2, 2.4, 5.3, 6.1, 6.3, 6.4, 7.1) ====================
part("tmc-bench", TMC_NAME, "electronics", tmc_board())
part("tmc-mode", "MODE header, 2×2", "electronics", tmc_mode())
part("tmc-cfg", "CFG microstep header, 2×7", "electronics", tmc_cfg())
part("tmc-fan", "FAN header", "electronics", tmc_fan_header())
part("mark-mode", "Check here", "target", outline(*MODE_BOX, .05, color=FRAME))
part("mark-cfg", "Check here", "target", outline(*CFG_BOX, .05, color=FRAME))


part("jumper-mode", "Jumper cap", "cap", jumper(50.68, 9.01) + jumper(50.68, 11.55))
part("jumper-cfg", "Jumper cap", "cap", jumper(-1.25, 14.82) + jumper(-1.25, 19.9))


def twin_ferrule(x: float, color: str, ends: tuple) -> Shapes:
    """Two wires in one twin ferrule, pushed into the screw terminal at x."""
    return [*ferrule([x, 45, 4.6], twin=True), paint(color)] + [tube([[x, 61, z], [x + (e - x) * .25, 70, z], [x + (e - x) * .9, 88, 4.6], [e, 110, 4.6]], 1.55) for e, z in zip(ends, (6.3, 2.9))]


part("hv-minus", "G1 + G3 in one twin ferrule", "w-black", twin_ferrule(TERMINAL_X["GND"], WIRE["black"], (27, 32)))
part("hv-plus", "P3 + P5 in one twin ferrule", "w-red", twin_ferrule(TERMINAL_X["8-60V"], WIRE["red"], (38, 43)))
for i, (terminal, c) in enumerate((("B1", "green"), ("B2", "black"), ("A1", "red"), ("A2", "blue"))):
    x, end = TERMINAL_X[terminal], 6 * i
    part(f"motor-m{i + 1}", f"M{i + 1}, {c}", "w-" + c, [
        *ferrule([x, 45, 4.6]), paint(WIRE[c]), tube([[x, 60, 4.6], [x + (end - x) * .2, 70, 4.6], [x + (end - x) * .9, 90, 4.6], [end, 110, 4.6]], 1.5)])
for name, y in LED_Y.items():
    part("led-" + name.lower(), f"{name} LED, lit", "target", [
        paint("#a9f5b5"), cyl("z", [51.5, y, 0], 1.15, .02, .05, 28), paint("#19e04a"), box(50.65, 52.35, y - .45, y + .45, .05, .75)])

# Logic harness, ids and colours from docs/wiring/logic-harness.md: wire -> (driver position, ESP row, ESP position)
HARNESS_COLOR = {"S1": "#d3302a", "S2": "#26292c", "S3": "#f2d024", "S4": "#2447b2", "S5": "#f1f2ef", "S6": "#0f8a6d",
                 "S7": "#26292c", "S8": "#f2d024", "S9": "#2447b2", "S10": "#f1f2ef", "S11": "#0f8a6d", "S12": "#26292c"}
S11_TAPE = "#d3302a"      # S11 carries 24 V and is as green as S6: the builder marks it with red tape
HOUSINGS = {"a": ("top", 1, ("S8", "S7", "S6", "S5", "S4", "S3")), "b": ("bottom", 1, ("S1", "S2")), "c": ("bottom", 8, ("S10", "S9", "S12"))}


def esp_housing(key: str) -> Shapes:
    """Housing A, B or C on the ESP's pins, position 1 marked."""
    row, first, wires = HOUSINGS[key]
    x = ESP_ROW_X[row]
    side = math.copysign(1, x)
    return dupont(x, esp_pin_y(first), len(wires)) + [
        paint("#e03131"), cyl("x", [0, esp_pin_y(first), 17.5], .75, *sorted((x + side * 1.25, x + side * 1.3)), 20),
        text(key.upper(), x + side * 1.27, esp_pin_y(first) + 2.54 * (len(wires) - 1) / 2, 12, 2.4, SILK, (0, side, 0), (0, 0, 1))]


def esp_wire_starts() -> dict:
    """wire -> (housing, its points from the ESP pin to where it leaves the board)"""
    out, lane = {}, {"top": 0, "bottom": 0}
    for key, (row, first, wires) in HOUSINGS.items():
        x = ESP_ROW_X[row]
        for i, w in enumerate(wires):
            y, n = esp_pin_y(first + i), lane[row]
            lane[row] += 1
            tx, z = x + (n - 2.5 if row == "top" else n - 2) * 1.75, 25 + 1.7 * n
            out[w] = (key, [[x, y, 19.8], [x, y, z - 2.5], [x + (tx - x) * .4, y - 4, z], [tx, -30, z - 2]])
    return out


ESP_WIRES = esp_wire_starts()
for key, (_, _, wires) in HOUSINGS.items():
    shapes = esp_housing(key)
    for w in wires:
        points = ESP_WIRES[w][1]
        shapes += [paint(HARNESS_COLOR[w]), tube([*points, [points[-1][0], -56, 14]], .72, 12)]
    part("harness-" + key, f"Housing {key.upper()}: {' '.join(wires)}", "w-black", shapes)

DRIVER_HOUSING = [paint(IVORY), box(9.4, 27.06, .8, 3.0, 1.3, 7), box(8.7, 27.76, .1, 3.7, 6.35, 10),
                  paint("#e03131"), cyl("y", [10.5, 0, 8.2], .6, .05, .1, 20)]
plug = list(DRIVER_HOUSING)
for i, (w, color) in enumerate(HARNESS_COLOR.items()):
    x = 10.5 + 1.5 * i
    tx = 18.75 + (x - 18.75) * 1.25
    plug += [paint(color), tube([[x, 1.9, 9.9], [x, 1.4, 14], [x + (tx - x) * .5, -7, 16.5], [tx, -20, 11], [tx, -42, 6]], .62, 12)]
    if w == "S11":
        plug += [paint(S11_TAPE), tube([[tx, -28, 9.18], [tx, -35, 7.59]], .95, 16)]
part("harness-driver", "ZH 1.5 mm 12-pin plug", "w-black", plug)

# The harness before it goes in: every lead with its number and the place it goes to, housing letter and position (3.8)
card = [*DRIVER_HOUSING, paint("#f4f1e8"), slab_z(-47.5, 85, -102, -84, -.3, 0, 1.5)]     # the numbers on a paper strip
goes_to = {w: f"{key.upper()}{i}" for key, (_, _, wires) in HOUSINGS.items() for i, w in enumerate(wires, 1)}
for i, (w, color) in enumerate(HARNESS_COLOR.items()):
    x, tx = 10.5 + 1.5 * i, 18.75 + (i - 5.5) * 11
    card += [paint(color), tube([[x, 1.9, 9.9], [x, 1.2, 14], [x + (tx - x) * .15, -9, 12], [x + (tx - x) * .8, -34, 3], [tx, -46, 2], [tx, -68, 2]], .9, 12)]
    if w == "S11":
        card += [paint(S11_TAPE), tube([[tx, -52, 2], [tx, -61, 2]], 1.25, 16)]
    card += [paint("#d2b26a"), box(tx - 1.2, tx + 1.2, -82, -69, .8, 3.2), box(tx - .9, tx + .9, -69, -65, .9, 3.1)] if w in goes_to else [
        paint(COPPER), tube([[tx, -67, 2], [tx, -76, 2]], .6)]
    card += [text(w, tx, -88.5, .1, 4.6, INK), text(goes_to.get(w, "bare"), tx, -97, .1, 4.6 if w in goes_to else 3.4, HILITE)]
part("harness-card", "Logic harness", "w-black", card)

# The display as it is mounted, last of all (6.3, 6.5, 6.7): its screws come from behind, so its wires pass through the mount first
P9_END, G7_END = ("top", 11, ("P9",)), ("top", 10, ("G7",))


def through_mount(*ends: tuple) -> Shapes:
    out: Shapes = []
    for row, first, wires in ends:
        x = ESP_ROW_X[row]
        out += dupont(x, esp_pin_y(first), len(wires))
        for i, w in enumerate(wires):
            y = esp_pin_y(first + i)
            out += [paint({"P9": WIRE["orange"], "G7": WIRE["black"]}.get(w) or HARNESS_COLOR[w]),
                    tube([[x, y, 19.8], [x, y, 27], [x * .75, y * .8, 40], [x * .45, y * .55, 62], [x * .45, y * .55, 84]], .72, 12)]
    return out


for suffix, at, extra in (("", ESP_AT, {"when": "screw=250"}), ("@300", up(ESP_AT), {"when": "screw=300"})):
    def fitted(pid: str, name: str, kind: str, shapes: Shapes, loose: bool, out: float = 0) -> None:
        family = {"variantOf": pid} if suffix else {}
        part(pid + suffix, name, kind, shapes, [at[0], at[1] - out, at[2] + out], ESP_TILT, loose=loose, parent="display-mount" + suffix, **extra, **family)

    for i, (sx, sy) in enumerate(((-8.5, -19.5), (-8.5, 19.5), (8.5, -19.5), (8.5, 19.5)), 1):
        fitted(f"bolt-display-{i}", "M2 × 5 screw", "bolt", [["bolt", "z", [sx, sy, 0], 9.4, 1, 2, 5, 3.8, 2]], False)
    fitted("esp-wires", "Wires to the display", "w-black", through_mount(*HOUSINGS.values(), P9_END, G7_END), True)
    fitted("harness-out", "Housings A, B and C", "w-black", through_mount(*HOUSINGS.values()), True, out=30)
    fitted("esp-out", ESP_NAME, "electronics", ESP_ON_MACHINE, True, out=30)      # in front of the mount, before 6.7
    fitted("p9-out", "P9", "w-orange", through_mount(P9_END), True, out=30)
    fitted("g7-out", "G7", "w-black", through_mount(G7_END), True, out=30)

# ==================== the two wire routes on the machine (3.7, 3.9) ====================
# Measured on the printed parts: the harness goes through the notch at the top of the backplane and along the groove in
# Frame-Top's top face (8 mm wide, 5.6 mm deep, closed by the motor mount). The E-STOP housing's duct ends over the opening
# in the driver housing's lid.
GROOVE = [[-8.3, 54, 56], [-8.3, 44, 56.2], [-10.5, 38, 56.2], [-16, 32, 56.2], [-21, 25, 56.2], [-26, 19, 56.2], [-28, 12, 56.2],
          [-25.5, 6, 56.2], [-21, 0, 56.2], [-15, -5, 56.2], [-8, -11, 56.2], [-4, -17, 56.2], [-2, -23, 56.2]]
# In the housing the harness starts at the driver's 12-pin connector, goes over the driver's front and up the strip beside
# the boards' OUT pads, flat on the back wall. By these centre lines its longest lead (S1) is about 330 mm, or 380 mm with the
# 300 mm screw, without slack: cut 370 or 420 mm.
IN_HOUSING = [[6.7, 80, -62.6], [6.7, 87, -60], [-4, 92, -50], [-17, 93.5, -40], [-22.5, 93, -30], [-25, 90, -18], [-25.8, 80, -9], [-26, 68, -3.5],
              [-26, 65, 4], [-26, 65, 16], [-26, 65, 32], [-25.8, 65, 43], [-20.5, 65.2, 50], [-13, 65.4, 54.5], [-8.6, 63, 56]]
AT_DISPLAY = [[-2, -30, 52], [-2, -38, 44], [-2, -46, 40]]
V2_COLUMN = [[-8.3, 56.5, 56], [-8.3, 56.5, 62], [-8.3, 56.5, 98], [-8.3, 54, 104]]     # Frame-Top v2's vertical channel
DUCT = [[8, 84, -14], [6, 89, 8], [4, 86, 26], [2, 74, 50], [1, 68, 62], [1, 69, 92], [1, 68, 102], [1, 50, 122], [1, 46, 178]]


def route(pid: str, name: str, points: list, r: float, raised: list) -> None:
    part(pid, name, "target", [tube(points, r)], when="screw=250")
    part(pid + "@300", name, "target", [tube(raised, r)], when="screw=300", variantOf=pid)


route("route-display", "Route to the display", IN_HOUSING + GROOVE + AT_DISPLAY, 1.8,
      IN_HOUSING + V2_COLUMN + [up(p) for p in GROOVE[1:] + AT_DISPLAY])
route("route-duct", "Route through the E-STOP housing's duct", DUCT, 2.4, DUCT[:5] + [up(p) for p in DUCT[5:]])

# ----- the power entry's wires on the machine (3.6) -----
XT_AT = {name: [XT60_IN[0] + dx, XT60_IN[1], XT60_IN[2] + 12] for name, dx in XT60_PIN.items()}


def switch_fork(y: float) -> Shapes:
    """Fork under the switch's screw at local y; its wire leaves upwards, 20 mm above the screw."""
    x, y, z = SW_AT[0] - 1.2, SW_AT[1] + y, SW_AT[2] + 25
    return [paint(FERRULE), box(x, x + .8, y - 3.2, y + 3.2, z - 3.4, z + 8), paint("#b3261f"),
            tube([[x, y, z + 7], [x, y, z + 9], [x, y, z + 20]], [2.2, 3, 2.7], 22)]


def machine_wire(pid: str, name: str, color: str, shapes: Shapes, points: list, raised: list | None = None) -> None:
    """A wire that only the views naming it show; `raised` is its route with the 300 mm screw."""
    for suffix, route_points in (("", points), ("@300", raised)) if raised else (("", points),):
        extra = {"when": f"screw={suffix[1:] or 250}", **({"variantOf": pid} if suffix else {})} if raised else {}
        part(pid + suffix, name, "w-" + color, [*shapes, paint(WIRE[color]), tube(route_points, 1.55)], **extra)


machine_wire("in-p1", "P1", "red", switch_fork(-8), [
    XT_AT["+"], [18.2, 68.7, -75], [21.5, 75, -68], [25.5, 88, -62], [25.5, 91, -46], [21.5, 89.5, -44], [18.8, 89.5, -49], [18.8, 89.5, -55]])
BARE = [paint(COPPER), tube([[-7.2, 76, 4], [-7.2, 75, -5]], .95)]
machine_wire("in-g1", "G1", "black", BARE, [
    XT_AT["-"], [11, 69, -75], [13.5, 80, -68], [15, 95, -62], [13, 98, -30], [2, 94, 2], [-6, 82, 12], [-7.2, 77, 8], [-7.2, 76, 3]])
# Up the strip beside the boards' IN pads, flat on the housing's back wall and lower than the boards: laid before those go in (3.9)
BARE_P3 = [paint(COPPER), tube([[-12.2, 76, 4], [-12.2, 75, -5]], .95)]
P2_LOW = [[-1.8, 69, 78], [-1.6, 68.5, 64], [4, 68.2, 60], [13, 66.2, 55], [21.5, 64.9, 49], [26.4, 64.8, 41], [26.6, 64.8, 30], [26.6, 64.8, 12], [26.3, 66, 0],
          [25, 78, -10], [23.5, 94, -20], [21, 103, -34], [18.8, 105.8, -45], [18.8, 105.5, -55]]
P3_LOW = [[1.8, 69, 78], [1.8, 67.5, 63], [5, 65.8, 57], [12, 65, 51.5], [19.5, 64.8, 46.5], [23.9, 64.8, 39], [24.1, 64.8, 30], [24.1, 64.8, 12], [23, 64.8, 2],
          [17, 65, -3.5], [4, 66, -5], [-8, 69, -5], [-12.2, 73, -2], [-12.2, 76, 3]]
for pid, name, low, ends in (("in-p2", "P2", P2_LOW, switch_fork(8)),
                                ("in-p3", "P3", P3_LOW, BARE_P3)):
    x, lane = ESTOP_TAB[name] - .1, 1.8 if pid == "in-p3" else -1.8       # side by side in the duct
    high = [[x, 28.6, 197.8], [x, 33.5, 194.3], [x * .8, 42, 187], [lane, 50, 174], [lane, 50, 122], [lane, 68, 102], [lane, 69, 90]]
    machine_wire(pid, name, "red", ends, high + low, [up(p) for p in high] + low)
SLEEVES = [paint("#1b1e21"), *(tube([[x, 0, -29], [x, 0, -38], [x, 0, -46]], [2.3, 2.3, 1.9], 20) for x in ESTOP_TAB.values()),
           tube([[5.2, 0, -29], [5.2, 0, -37], [5.2, 0, -40]], [2.3, 2.3, .6], 20)]      # the third tab: a sleeve without a wire
part("in-estop-sleeves", "Heat-shrink on the E-stop's tabs", "w-black", SLEEVES, ESTOP_AT, ESTOP_TILT, when="screw=250")
part("in-estop-sleeves@300", "Heat-shrink on the E-stop's tabs", "w-black", SLEEVES, up(ESTOP_AT), ESTOP_TILT, when="screw=300", variantOf="in-estop-sleeves")

# How the finished frame goes onto the press (3.3): in from behind, then down onto the guide posts
part("fan-air-in", "Air in", "target", arrow([-10, 93.5, -146], [0, 0, 1], 36, 3.5, 10))
part("fan-air-up", "Air to the driver", "target", arrow([-10, 93.5, -72], [0, 0, 1], 44, 3.5, 10))
part("frame-in", "In from behind", "target", arrow([0, 130, -60], [0, -1, 0], 60, 5, 14), when="screw=250")
part("frame-in@300", "In from behind", "target", arrow([0, 130, -60], [0, -1, 0], 60, 5, 14), when="screw=300", variantOf="frame-in")
part("frame-down", "Down onto the posts", "target", arrow([0, -20, 125], [0, 0, -1], 55, 5, 14), when="screw=250")
part("frame-down@300", "Down onto the posts", "target", arrow([0, -20, 175], [0, 0, -1], 55, 5, 14), when="screw=300", variantOf="frame-down")

# How the sled moves (7.3-7.5), and the wood block of the jam test (7.5)
part("sled-up", "Up", "target", arrow([62, -30, -148], [0, 0, 1], 50, 4, 11))
part("sled-down", "Down", "target", arrow([62, -30, -98], [0, 0, -1], 50, 4, 11))
part("sled-stroke", "Up and down", "target", arrow([62, -30, -123], [0, 0, 1], 38, 4, 11, .35) + arrow([62, -30, -123], [0, 0, -1], 38, 4, 11, .35))
part("jam-block", "Soft wood block", "target", [paint("#d9b382"), slab_z(-9, 9, -48.5, -30.5, -215, -149.4, 1)])

# ==================== bench: motor coils (2.3) ====================
part("motor-bench", MOTOR_NAME, "hardware", motor())
LEAD_Y = {"green": 28, "black": 17, "red": -17, "blue": -28}
for c, y in LEAD_Y.items():
    y0 = {"green": 6, "black": 2, "red": -2, "blue": -6}[c]
    part("lead-" + c, f"Motor lead, {c}", "w-" + c, [
        paint(WIRE[c]), tube([[45, y0, 6.5], [62, y0 * 1.5, 5], [88, y * .9, 2], [112, y, 2], [126, y, 2]], 1.5), *strands(126, 136, y, 2, 1.0)])
for n, (y0, y1) in enumerate(((14.8, 30.2), (-30.2, -14.8)), 1):
    part(f"tape-{n}", "Tape", "tape", [paint("#e4c65a"), slab_x(y0, y1, -.2, 4.2, 103, 112, 2.1), slab_x(y0 - .15, y1 + .15, -.3, 4.35, 103, 104.4, 2.2)])

# ==================== bench: multimeter ====================
METER = Meter(202, 0)
METER.add_parts({
    "ohm-open": ("OL", "Ω"), "ohm-ok": ("not 0", "Ω"), "ohm-coil": ("0.9", "Ω"),
    "beep-open": ("OL", "Ω", "•)))"), "beep-on": ("0.0", "Ω", "•)))"),
    "volt-0": ("0.0", "V⎓"), "volt-36": ("36.0", "V⎓"), "volt-24": ("24.0", "V⎓"), "volt-5": ("5.0", "V⎓")})
probe = METER.probe
for n, (r, b) in enumerate((("green", "black"), ("red", "blue"), ("green", "red")), 1):
    probe(f"coil{n}-r", "red", [133, LEAD_Y[r], 3], (14, 16))
    probe(f"coil{n}-b", "black", [133, LEAD_Y[b], 3], (28, 2))

# ==================== bench: converters (2.5, 5.1, 5.4, 5.5, 5.6) ====================
BUCK_AT = [128, -6, 0]
part("bench-buck-a", BUCK_A_NAME, "electronics", buck("LM2596HVS"), BUCK_AT)
part("bench-buck-b", BUCK_B_NAME, "electronics", buck("LM2596S"), BUCK_AT)
for key in "ab":
    part(f"mark-buck-{key}", "IN− and OUT− pads", "target", pad_rings(BUCK_AT, "IN-", "OUT-"))
    probe(f"beep-{key}-r", "red", pad(BUCK_AT, "OUT-"), (16, 12))
    probe(f"beep-{key}-b", "black", pad(BUCK_AT, "IN-"), (-20, 8))
part("mark-out", "OUT+ and OUT− pads", "target", pad_rings(BUCK_AT, "OUT+", "OUT-"))
part("mark-in", "IN+ and IN− pads", "target", pad_rings(BUCK_AT, "IN+", "IN-"))
probe("volt-out-r", "red", pad(BUCK_AT, "OUT+"), (14, 16))
probe("volt-out-b", "black", pad(BUCK_AT, "OUT-"), (8, -18))
probe("volt-in-r", "red", pad(BUCK_AT, "IN+", 3.2), (-8, 22))
probe("volt-in-b", "black", pad(BUCK_AT, "IN-", 3.2), (-22, -12))
for c, name, dy in (("red", "IN+", 1), ("black", "IN-", -1)):
    x, y, _ = pad(BUCK_AT, name)
    part("feed-" + c, f"Feed to {name.replace('-', '−')}", "w-" + c, [
        paint(WIRE[c]), tube([*under(BUCK_AT, name, (-1, 0), 1.5), [x - 14, y - dy, -1], [x - 26, y - dy * 3, 1], [x - 62, y - dy * 4, 2.5]], 1.5), *solder(x, y)])

# What limits the wires under a converter: the housing's two posts and the chip; and the surface a loose converter lies on
part("bench-posts", "Mounting posts, 5 mm high", "print", [paint("#c9cdd0"), *(cyl("z", [x, y, 0], 4, -5, -.02, 40) for x, y in BUCK_HOLES)], BUCK_AT)
part("bench-keepout", "Under the chip: no wires", "target", outline(15.4, 25.2, 9.6, 19.4, -.55, .5), BUCK_AT)
part("bench-mat", "Insulating surface", "target", [paint("#d8cfb8"), slab_z(-17, 60, -20, 41, -5, -3.6, 3)], BUCK_AT)
x, y, _ = pad(BUCK_AT, "IN+")
part("bench-s11", "S11", "w-black", [paint(HARNESS_COLOR["S11"]), tube(
    [*under(BUCK_AT, "IN+", (-.6, .8), .8), [x - 6, y + 10, 0], [x - 18, y + 17, 2], [x - 50, y + 20, 2.5]], .8, 12),
    paint(S11_TAPE), tube([[x - 26, y + 18.2, 2.2], [x - 34, y + 19.2, 2.35]], 1.15, 16)])

# P5 and G3 joined to P3 and G1 with insulated clip leads (5.2)
for c, name, dy, mine, other in (("red", "IN+", 1, "P5", "P3"), ("black", "IN-", -1, "G3", "G1")):
    x, y, _ = pad(BUCK_AT, name)
    ye, boot = y + dy * 12, {"red": "#b3261f", "black": "#1d2023"}[c]
    part("clip-own-" + c, mine, "w-" + c, [
        paint(WIRE[c]), tube([*under(BUCK_AT, name, (-1, 0), 1.5), [x - 14, y + dy, -.5], [x - 24, y + dy * 6, 2], [x - 46, ye, 3]], 1.5), *solder(x, y),
        paint(COPPER), tube([[x - 46, ye, 3], [x - 54, ye, 3]], 1)])
    part("clip-lead-" + c, "Insulated clip lead", "w-" + c, [
        paint(SILVER), tube([[x - 49, ye, 3], [x - 58, ye, 3]], [1.5, 2]), tube([[x - 131, ye, 3], [x - 122, ye, 3]], [1.5, 2]),
        paint(boot), tube([[x - 55, ye, 3], [x - 60, ye, 3], [x - 74, ye, 3], [x - 80, ye, 3]], [2.4, 3.4, 3, 1.4]),
        tube([[x - 125, ye, 3], [x - 120, ye, 3], [x - 106, ye, 3], [x - 100, ye, 3]], [2.4, 3.4, 3, 1.4]),
        paint(WIRE[c]), tube([[x - 79, ye, 3], [x - 85, ye + dy * 3, 3], [x - 95, ye + dy * 3, 3], [x - 101, ye, 3]], 1.1)])
    part("clip-far-" + c, other, "w-" + c, [
        paint(COPPER), tube([[x - 126, ye, 3], [x - 134, ye, 3]], 1),
        paint(WIRE[c]), tube([[x - 134, ye, 3], [x - 150, ye, 3], [x - 172, ye - dy * 3, 3]], 1.5)])

NET_BUCK_AT, NET_FAN_AT = [204, -6, 0], [198, 30, 0]     # 24 V net: Buck A at BUCK_AT, Buck B beside it
part("net-buck-b", BUCK_B_NAME, "electronics", buck("LM2596S"), NET_BUCK_AT)
for wid, c, out, into in (("p8", "red", "OUT+", "IN+"), ("g6", "black", "OUT-", "IN-")):
    a, b = pad(BUCK_AT, out), pad(NET_BUCK_AT, into)
    part("net-" + wid, wid.upper(), "w-" + c, [
        *solder(*a[:2]), *solder(*b[:2]), paint(WIRE[c]),
        tube([*under(BUCK_AT, out, (1, 0), 1.5), [(a[0] + b[0]) / 2, a[1], -1.2], *reversed(under(NET_BUCK_AT, into, (-1, 0), 1.5))], 1.5)])
part("net-fan", FAN_NAME, "hardware", fan(), NET_FAN_AT, when="fan=bucka")
for c, name, dy, z in (("red", "OUT+", 1.3, 9), ("black", "OUT-", -1.3, 13)):
    x, y, _ = pad(BUCK_AT, name)
    part("net-fan-" + c, "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [*under(BUCK_AT, name, (.6, dy / 1.625), .8), [x + 6, y + dy * 5, 0 if dy > 0 else 1.5], [x + 14, 24 + dy * 2, z], [NET_FAN_AT[0] + 1, NET_FAN_AT[1] + 6 + dy, 8]], .8)], when="fan=bucka")

# ==================== bench: fan route (2.4, 6.4) ====================
FAN_AT, FAN_BUCK_AT = [98, -36, 0], [82, 34, 0]
part("fan-bench", FAN_NAME, "hardware", fan(), FAN_AT)
part("fan-label", "Fan label: read its current", "target", [
    paint(HILITE), cyl("z", [20, 20, 0], 8.3, 19.8, 20.3, 48), paint("#eef0f0"), cyl("z", [20, 20, 0], 7.4, 20.3, 20.6, 48),
    text("24 V", 20, 22.6, 20.63, 2.2, INK), text("? A", 20, 17.8, 20.63, 3.2, HILITE)], FAN_AT)
part("fan-buck", BUCK_A_NAME, "electronics", buck("LM2596HVS"), FAN_BUCK_AT)
part("fan-buck-used", BUCK_A_NAME, "electronics", buck("LM2596HVS"), FAN_BUCK_AT, when="fan=bucka")
part("fan-buck-t", "OUT+ and OUT− pads", "target", pad_rings(FAN_BUCK_AT, "OUT+", "OUT-"), when="fan=bucka")
FAN_PLUG = [
    paint(IVORY), slab_z(48.8, 53, 13.7, 20, 2, 13.4, .5), box(53, 53.9, 15.2, 18.5, 2, 11),
    paint("#b9b4a5"), box(49.6, 52.2, 14.8, 16.2, 13.4, 13.45), box(49.6, 52.2, 17.4, 18.8, 13.4, 13.45)]
part("fanplug", "Fan plug", "tape", FAN_PLUG, when="fan=header")
for c, name, dy in (("red", "OUT+", 1.3), ("black", "OUT-", -1.3)):
    y = FAN_PIN_Y[c]
    part("fanplug-" + c, "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [[FAN_AT[0] + 1, FAN_AT[1] + 34 + dy, 8], [84, FAN_AT[1] + 36 + dy * 1.6, 9], [68, 8 + dy * 1.6, 21], [54, y, 25], [50.9, y, 20], [50.9, y, 14]], .8)], when="fan=header")
    x, y, _ = pad(FAN_BUCK_AT, name)
    part("fansolder-" + c, "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [[FAN_AT[0] + 39, FAN_AT[1] + 32 + dy, 8], [FAN_AT[0] + 52, FAN_AT[1] + 38 + dy, 9], [FAN_AT[0] + 50, y - 8 + dy * 2, 12], [x + 12, y + dy * 5, 3], *reversed(under(FAN_BUCK_AT, name, (.6, dy / 1.625), .8))], .8),
        *solder(x, y)], when="fan=bucka")

# ----- the same connection inside the driver housing -----
part("fanplug-in", "Fan plug", "tape", FAN_PLUG, [25, 70.1, -64.5], FACING_BACK, when="fan=header")
for c, name, dx in (("red", "OUT+", -1.2), ("black", "OUT-", 1.2)):
    z = -64.5 + FAN_PIN_Y[c]
    part(f"fanplug-in-{c}", "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [[-27 + dx, 100, -76], [-28 + dx, 101, -68], [-27.5 + dx / 2, 98, z - 6], [-25.9, 92, z], [-25.9, 83.5, z]], .8)], when="fan=header")
    x, z = 21 - BUCK_PAD[name][0], 2.25 + BUCK_PAD[name][1]
    part(f"fansolder-in-{c}", "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [[-27 + dx, 100, -76], [-28.4 + dx, 102, -60], [-28.4 + dx, 98, -25], [-27 + dx, 80, z - 14], [-26 + dx, 68, z - 6], [-23.5, 65.6, z - 1.2], [x - 1.2, 66.2, z - .6], [x, 68.3, z - .4]], .8)], when="fan=bucka")

# ----- the wires under the converters, on the machine: 5 mm between the housing's back wall (y 63.5) and the boards (3.9, 5.4, 6.5) -----
# Checked against the housing's mesh: clear of the back wall, the ribs and both chips. The posts, ribs and chips leave no lane
# through the middle, so the harness and P2, P3 run in the strips beside the posts, x 19 to 30, where the lid leaves room. At IN+
# the post reaches under the edge of the pad's hole, so there the insulation overlaps the post by up to 1.3 mm. The boards, with
# Buck A's wires on, fit the posts of the printed test plate; the whole housing is not test-fitted.
part("under-boards", "Where Buck A sits", "target", outline(0, 43, 0, 21, .8, .5), [21, 68.5, 2.25], FACING_BACK)
part("under-boards-b", "Where Buck B sits", "target", outline(0, 43, 0, 21, .8, .5), B_AT, B_FACING)
IN_HOUSING = (("a", [21, 68.5, 2.25], FACING_BACK), ("b", B_AT, B_FACING))
for n, at, facing in IN_HOUSING:
    part("under-chip-" + n, "Under the chip: no wires", "target", outline(15.4, 25.2, 9.6, 19.4, -4.9, .5), at, facing)
for name, kind, color, r, points in (
        ("P5", "w-red", WIRE["red"], 1.15, [
            [-12.2, 76, 1], [-12.2, 82, 3], [-2, 86, 3], [14, 84, 3], [25, 79, 8], [27, 73, 15], [25, 68.8, 20], [22.6, 67.4, 21], [21, 66.9, 21.05],
            [19.3, 68.3, 21.05]]),
        ("G3", "w-black", WIRE["black"], 1.15, [
            [-7.2, 76, -5], [-7, 79, -1], [2, 74, -.5], [12, 69, -1], [17.5, 67, .6], [18.8, 66.6, 3], [18.8, 68.3, 4.45]]),
        ("P8", "w-red", WIRE["red"], 0.8, [
            [-19.8, 68.3, 21.05], [-20.3, 66.5, 21.4], [-20.9, 66.1, 23], [-20.9, 66.1, 24.8], [-20.3, 66.5, 26.4],
            [-18.94, 68.3, 26.7]]),
        ("G6", "w-black", WIRE["black"], 0.8, [
            [-19.8, 68.3, 4.45], [-20.3, 66.2, 5], [-21.3, 64.9, 8.5], [-21.4, 64.5, 14], [-21.4, 64.4, 24], [-21.4, 64.5, 34],
            [-21.2, 65, 39.5], [-20.2, 66.4, 43], [-18.94, 68.3, 43.3]]),
        ("S11", "w-black", HARNESS_COLOR["S11"], 0.68, [
            [-0.5, 80, -62.6], [-0.5, 87, -62], [-6, 95.5, -54], [-14, 98.4, -42], [-21.5, 97.6, -30], [-24.6, 94.6, -17.5],
            [-26, 84, -7], [-26.4, 73, 1.5], [-26.2, 68.6, 9], [-25.4, 67.6, 17], [-23.6, 67.2, 23.5], [-21, 66.9, 27.3],
            [-18.94, 68.3, 27.3]]),
        ("P9", "w-orange", WIRE["orange"], 0.8, [
            [19.66, 68.3, 26.7], [20.3, 66.3, 27.2], [20.7, 65, 30.5], [20.7, 65.3, 36], [21.5, 67, 42], [20.8, 67.8, 46.5],
            [16, 68.4, 50], [6, 68.4, 53], [-2, 67.4, 55.8], [-5.2, 64.5, 57.2], [-5.3, 62, 57.5], [-5.3, 57, 57.6]]),
        ("G7", "w-black", WIRE["black"], 0.8, [
            [19.66, 68.3, 43.3], [19.5, 66.7, 44.4], [17.8, 66.9, 47], [13, 67.4, 48.6], [4, 67.6, 50.6], [-4, 67.4, 53.6],
            [-7.4, 65.8, 56.6], [-7.6, 62, 58.4], [-7.6, 57, 58.4]])):
    part("under-" + name.lower(), name, kind, [paint(color), tube(points, r)])

# The harness in the housing: two layers, first with the plug still off the driver (3.9, 5.4), then plugged in (6.2 on)
HARNESS_LANE = [   # centre, across, from the back wall outwards
    ([-22, 93.8, -30], [1, 0, 0], [0, 1, 0]), ([-24.5, 91, -18], [1, 0, 0], [0, .8, .6]), ([-25.6, 80, -9], [1, 0, 0], [0, .3, .95]),
    ([-25.9, 68.2, -3.5], [1, 0, 0], [0, .6, .8]), ([-25.9, 64.85, 4], [1, 0, 0], [0, 1, 0]), ([-25.9, 64.85, 16], [1, 0, 0], [0, 1, 0]),
    ([-25.9, 64.85, 32], [1, 0, 0], [0, 1, 0]), ([-25.8, 64.85, 41], [1, 0, 0], [0, 1, 0]), ([-24, 64.9, 47.5], [.75, 0, -.6], [0, 1, 0]),
    ([-14, 65.2, 53.8], [.4, 0, -.9], [0, 1, 0]), ([-8.8, 63, 55.6], [.9, 0, -.2], [0, .5, 1]), ([-8.3, 57, 55.8], [.8, 0, 0], [0, 0, 1])]
OFF_DRIVER = 24      # the loose plug lies this far in front of its connector


def harness_in_housing(lift: float) -> Shapes:
    out: Shapes = []
    for n, w in enumerate(("S1", "S2", "S3", "S9", "S4", "S5", "S6", "S7", "S8", "S10", "S12")):      # S9, ground, among S2-S5
        color = HARNESS_COLOR[w]
        x = 14.5 - 1.5 * (int(w[1:]) - 1)
        across, layer = (2.5 - n // 2) * 1.22, (n % 2 - .5) * 1.12
        lane = [[c[k] + across * a[k] + layer * o[k] for k in range(3)] for c, a, o in HARNESS_LANE]
        out += [paint(color), tube([[x, 80 + lift, -62.6], [x, 85 + lift, -61.5], [x - 6, 91 + lift * .8, -54], [(x - 28) / 2, 95 + lift * .4, -42], *lane], .6, 10)]
    return out


part("lay-harness", "Logic harness", "w-black", harness_in_housing(OFF_DRIVER) + [
    paint(HARNESS_COLOR["S11"]), tube([[-.5, 80 + OFF_DRIVER, -62.6], [-.5, 87 + OFF_DRIVER, -61], [6, 116, -50], [13, 117, -36], [15, 116, -20]], .68, 10),
    paint(S11_TAPE), tube([[14.4, 116.5, -29], [15, 116, -20], [15, 115.8, -17]], 1.2, 16)])
part("lay-plug", "ZH 1.5 mm 12-pin plug", "w-black", DRIVER_HOUSING, [25, 70.1 + OFF_DRIVER, -64.5], FACING_BACK)
# P2 and P3 in the driver housing only: P3 bare in 3.9, in its ferrule later on
TOP = 1      # their first point is up in the cable duct
part("lay-p2", "P2", "w-red", [paint(WIRE["red"]), tube(P2_LOW[TOP:], 1.15)])
part("lay-p3", "P3", "w-red", [paint(WIRE["red"]), tube(P3_LOW[TOP:], 1.15)])
part("lay-p3-end", "P3, bare end", "w-red", BARE_P3)
part("in-harness", "Logic harness", "w-black", harness_in_housing(0))
part("in-plug", "ZH 1.5 mm 12-pin plug", "w-black", DRIVER_HOUSING, [25, 70.1, -64.5], FACING_BACK)
for n, at, facing in IN_HOUSING:
    part("joints-" + n, "Solder joints", "metal", [shape for q in BUCK_PAD.values() for shape in solder(*q)], at, facing)

# ==================== bench: the whole circuit (6.5, 6.6) ====================
# Driver, motor leads, fan and Buck A are the drawings above; Buck B, the ESP and the power entry join them here.
CKT_B_AT, CKT_ESP_AT = [152, 30, 0], [174, -20, 2.95]
CKT_XT, CKT_SW, CKT_ES = [34, 122, 9.7], [82, 134, 8], [124, 140, 14.5]
part("ckt-buck-b", BUCK_B_NAME, "electronics", buck("LM2596S"), CKT_B_AT)
part("ckt-esp", ESP_NAME, "electronics", esp_board() + esp_headers(), CKT_ESP_AT)
part("ckt-xt60", "XT60 panel connector, male", "electronics", xt60_panel(), CKT_XT)
part("ckt-switch", "ON/OFF switch", "electronics", SWITCH, CKT_SW, [[1, 1, -1], 120])          # terminals towards the viewer
part("ckt-estop", "E-stop", "electronics", ESTOP, CKT_ES, [[1, 0, 0], -90])


def esp_point(p: list) -> list:
    return [p[k] + CKT_ESP_AT[k] for k in range(3)]


XT_MINUS, XT_PLUS = ([CKT_XT[0] + dx, CKT_XT[1], CKT_XT[2] + 12] for dx in (-3.6, 3.6))
SW_A, SW_B = ([CKT_SW[0] + dx, CKT_SW[1] - 25, CKT_SW[2] + 1.2] for dx in (-8, 8))
ES_1, ES_2 = ([CKT_ES[0] + dx, CKT_ES[1] - 36, CKT_ES[2]] for dx in ESTOP_TAB.values())
HV_MINUS, HV_PLUS = TERMINAL_X["GND"], TERMINAL_X["8-60V"]
FORK_RED = "#b3261f"


def tab_wire(p: list) -> list:
    """The wire soldered to an E-stop tab whose end is at p, up to where it leaves its heat-shrink."""
    return [p, [p[0], p[1] - 12, p[2]]]


def tab_sleeve(p: list) -> Shapes:
    return [paint("#1b1e21"), tube([[p[0], p[1] + 7, p[2]], [p[0], p[1] - 2, p[2]], [p[0], p[1] - 10, p[2]]], [2.3, 2.3, 1.9], 20)]


def fork_wire(p: list) -> list:
    return [[p[0], p[1] - 19, p[2] + .6], [p[0], p[1] - 25, p[2] + .3]]


a_plus, a_minus = pad(FAN_BUCK_AT, "IN+"), pad(FAN_BUCK_AT, "IN-")


# Approximate lengths, printed beside the wires: the start cuts of docs/wiring/cable-schedule.md
def length(wires: str, mm: int | str, x: float, y: float, color: str = INK) -> list:
    return text(f"{wires} ≈ {mm} mm", x, y, .1, 3.6, color)


part("ckt-g1", "G1", "w-black", [paint(WIRE["black"]), tube(
    [XT_MINUS, [XT_MINUS[0], 121, 27], [28, 108, 24], [30, 86, 9], [HV_MINUS, 70, 6.3], [HV_MINUS, 61, 6.3]], 1.55), length("G1", 250, 49, 90)])
part("ckt-p1", "P1", "w-red", [*fork(SW_A, FORK_RED), paint(WIRE["red"]), tube(
    [XT_PLUS, [XT_PLUS[0] + 1, 121, 27], [50, 112, 22], [64, 92, 11], *fork_wire(SW_A)[::-1]], 1.55), length("P1", 120, 55, 141)])
ES_3 = [CKT_ES[0] + 5.2, *ES_1[1:]]      # no wire here, only a sleeve
part("ckt-p2", "P2", "w-red", [*fork(SW_B, FORK_RED), *tab_sleeve(ES_1), tube([[ES_3[0], ES_3[1] + y, ES_3[2]] for y in (7, -1, -4)], [2.3, 2.3, .6], 20), paint(WIRE["red"]), tube(
    [*fork_wire(SW_B), [98, 84, 12], [112, 83, 17], *tab_wire(ES_1)[::-1]], 1.55), length("P2", 450, 147, 92)])
part("ckt-p3", "P3", "w-red", [*ferrule([HV_PLUS, 45, 4.6], twin=True), *tab_sleeve(ES_2), paint(WIRE["red"]), tube(
    [*tab_wire(ES_2), [122, 74, 14], [108, 65, 7], [70, 72, 6], [44, 76, 6], [HV_PLUS, 68, 3.4], [HV_PLUS, 61, 2.9]], 1.55), length("P3", 400, 147, 76)])
part("ckt-p5", "P5", "w-red", [*solder(*a_plus[:2]), paint(WIRE["red"]), tube(
    [[HV_PLUS, 61, 6.3], [HV_PLUS + 1, 66, 8], [52, 66, 11], [68, 58, 6], [75, a_plus[1] + 1, 0], *reversed(under(FAN_BUCK_AT, "IN+", (-1, 0), 1.55))], 1.55)])
part("ckt-g3", "G3", "w-black", [*ferrule([HV_MINUS, 45, 4.6], twin=True), *solder(*a_minus[:2]), paint(WIRE["black"]), tube(
    [[HV_MINUS, 61, 2.9], [HV_MINUS + 1, 67, 1.6], [48, 67, 1.6], [62, 52, 1.6], [73, a_minus[1] + 2, -.6], *reversed(under(FAN_BUCK_AT, "IN-", (-1, 0), 1.55))], 1.55), length("P5, G3", 120, 87, 25.5)])
for wid, c, out, into in (("p8", "red", "OUT+", "IN+"), ("g6", "black", "OUT-", "IN-")):
    a, b = pad(FAN_BUCK_AT, out), pad(CKT_B_AT, into)
    part("ckt-" + wid, wid.upper(), "w-" + c, [*solder(*a[:2]), *solder(*b[:2]), paint(WIRE[c]), tube(
        [*under(FAN_BUCK_AT, out, (1, 0), 1.1), *reversed(under(CKT_B_AT, into, (-1, 0), 1.1))], 1.1), *([length("P8, G6", 90, 134, 62)] if wid == "p8" else [])])
for wid, color, name, position in (("p9", "orange", "OUT+", 11), ("g7", "black", "OUT-", 10)):
    a, q = pad(CKT_B_AT, name), esp_point([ESP_ROW_X["top"], esp_pin_y(position), 19.8])
    leave = (1, 0) if wid == "p9" else (.5, -.87)      # OUT−: away from the post
    bends = [[200, a[1] - 2, 1], [201, 36, 8], [199, 22, 16], [185, 6, 30], [q[0] + 4, q[1] + 6, 34]] if wid == "p9" else [
        [a[0] + .5, 23, 3], [186, 18, 9], [172, 16, 15], [156, 8, 28], [q[0] - 3, q[1] + 3, 32]]
    part("ckt-" + wid, wid.upper(), "w-" + color, [*solder(*a[:2]), paint(WIRE[color]), tube(
        [*under(CKT_B_AT, name, leave, 1.1), *bends, [q[0], q[1], 29], q], 1.1), *([length("P9, G7", 300, 179, 62)] if wid == "p9" else [])])
    part(f"ckt-{wid}-end", wid.upper() + " contact", "w-black", dupont(ESP_ROW_X["top"], esp_pin_y(position)), CKT_ESP_AT)

# The same wires before the driver is connected: G1 and P3 still bare (3.6, 5.1), then on clip leads to Buck A (5.2).
# The black pair runs around the outside of the red pair, so no black wire crosses a red one.
G1_END, P3_END, G3_END, P5_END = [6, 92, 3], [56, 76, 3], [6, 37, 3], [56, 56, 3]


def bare_end(p: list, wire: str, *route: list) -> Shapes:
    """A wire along `route` whose last 8 mm, towards -x, are bare copper ending at p."""
    return [paint(COPPER), tube([[p[0] + 9, *p[1:]], p], .95), paint(WIRE[wire]), tube([*route, [p[0] + 14, *p[1:]], [p[0] + 8, *p[1:]]], 1.55)]


def clip(p: list, boot: str) -> Shapes:
    """Jaws of an insulated clip on the bare end at p; its lead leaves at x - 24."""
    x, y, z = p
    return [paint(SILVER), tube([[x + 5, y, z], [x - 4, y, z]], [1.6, 2.1]), paint(boot), tube([[x - 2, y, z], [x - 7, y, z], [x - 18, y, z], [x - 24, y, z]], [2.6, 3.6, 3.1, 1.4])]


part("entry-g1", "G1", "w-black", bare_end(G1_END, "black", XT_MINUS, [XT_MINUS[0], 121, 27], [31, 105, 18], [28, 94, 5]) + [length("G1", 250, 6, 102)])
part("entry-p3", "P3", "w-red", [*tab_sleeve(ES_2), *bare_end(P3_END, "red", *tab_wire(ES_2), [122, 76, 12], [108, 71, 5], [84, 75, 3]), length("P3", 400, 147, 76)])
part("entry-g3", "G3", "w-black", [*solder(*a_minus[:2]), *bare_end(G3_END, "black", *under(FAN_BUCK_AT, "IN-", (-1, 0), 1.55), [70, a_minus[1], 0], [58, 37, 2], [36, 37, 3]), length("P5, G3", 120, 62, 27)])
part("entry-p5", "P5", "w-red", [*solder(*a_plus[:2]), *bare_end(P5_END, "red", *under(FAN_BUCK_AT, "IN+", (-1, 0), 1.55), [75, a_plus[1] + .5, 0])])
for c, boot, a, b in (("red", "#b3261f", P3_END, P5_END), ("black", "#1d2023", G1_END, G3_END)):
    x = a[0] - 24
    part("entry-clip-" + c, "Insulated clip lead", "w-" + c, [*clip(a, boot), *clip(b, boot), paint(WIRE[c]), tube(
        [[x + 1, a[1], 3], [x - 4, a[1], 3], [x - 8, (a[1] + b[1]) / 2, 3], [x - 4, b[1], 3], [x + 1, b[1], 3]], 1.1)])
probe("entry-r", "red", [XT_PLUS[0], XT_PLUS[1] - 1.6, XT_PLUS[2]], (3, 16))
probe("entry-b", "black", [P3_END[0] + 3, P3_END[1], P3_END[2] + 1], (2, -20))

for key in HOUSINGS:
    part("ckt-housing-" + key, "Housing " + key.upper(), "w-black", esp_housing(key), CKT_ESP_AT)
part("ckt-housing-driver", "ZH 1.5 mm 12-pin plug", "w-black", DRIVER_HOUSING)

# The harness as one tied bundle: two layers of wires along a centre line, fanned out at both ends
BUNDLE = [([22, -34], [1, .15]), ([34, -56], [.75, .66]), ([62, -66], [.1, 1]), ([100, -67], [0, 1]), ([136, -66], [-.1, 1])]
BUNDLE_SLOT = {w: i for i, w in enumerate(("S1", "S2", "S12", "S9", "S10", "S3", "S4", "S5", "S6", "S7", "S8"))}
for i, (w, color) in enumerate(HARNESS_COLOR.items()):
    dx = 10.5 + 1.5 * i
    start = [[dx, 1.9, 9.9], [dx, 1.2, 13.5], [dx, -7, 14]]
    if w == "S11":
        route = [*start[:2], [dx + 1, -5, 13], [44, -11, 5], [76, -10, 3], [96, 14, 3], [136, 20, 3], [146, 38, 1], *reversed(under(CKT_B_AT, "IN+", (-.6, -.8), .68))]
    else:
        n = BUNDLE_SLOT[w]
        across, z = (n // 2 - 2.5) * 1.5, 3 + 1.5 * (n % 2)
        route = [*start, *([c[0] + across * v[0], c[1] + across * v[1], z] for c, v in BUNDLE), *(esp_point(p) for p in reversed(ESP_WIRES[w][1]))]
    note = {"S9": [length("S1–S10, S12", "370–420", 71, -51)], "S11": [paint(S11_TAPE), tube([[106, 15.5, 3], [116, 17, 3]], 1.05, 16), length("S11", 150, 73, -20)]}.get(w, [])
    part("ckt-" + w.lower(), w, "w-black", [paint(color), tube(route, .68, 10), *note])

MOTOR_TIE = [paint("#f4f5f3"), box(-1.7, 20.4, 100, 101.8, 2.7, 6.5)]
part("ckt-motor-length", "Cable tie", "tape", [*MOTOR_TIE, length("M1–M4", 350, -5, 119)], when="screw=250")
part("ckt-motor-length@300", "Cable tie", "tape", [*MOTOR_TIE, length("M1–M4", 400, -5, 119)], when="screw=300", variantOf="ckt-motor-length")

ties = [paint("#f4f5f3")]
for x, y, along in ((21.5, -33, "y"), (100, -67, "x")):
    ties.append(box(x - 5.4, x + 5.4, y - .9, y + .9, 1.9, 5.5) if along == "y" else box(x - .9, x + .9, y - 5.4, y + 5.4, 1.9, 5.5))
part("ckt-ties", "Cable ties", "tape", ties)

# Where to look and to touch, check by check
SCREW_TOP, PIN_1 = 18.4, 10.5


def at_esp(row: str, position: int) -> list:
    return esp_point([ESP_ROW_X[row], esp_pin_y(position), 20])


def at_driver(position: int) -> list:
    return [PIN_1 + 1.5 * (position - 1), 1.9, 10.1]


def ring(p: list, half: float) -> Shapes:
    return outline(p[0] - half, p[0] + half, p[1] - half, p[1] + half, p[2], .8)


B_IN_PLUS, B_IN_MINUS = pad(CKT_B_AT, "IN+", 3.2), pad(CKT_B_AT, "IN-", 3.2)
CHECKS = {   # check -> ((red tip, lean), (black tip, lean))
    1: (([HV_PLUS, 44.75, SCREW_TOP], (22, 8)), ([HV_MINUS, 44.75, SCREW_TOP], (-14, 10))),
    2: ((B_IN_PLUS, (-4, 22)), (B_IN_MINUS, (-18, -14))),
    3: ((at_esp("top", 11), (4, 24)), (at_esp("top", 10), (-24, 4))),
    4: ((at_esp("bottom", 8), (-16, 14)), (at_esp("bottom", 9), (2, 22))),
    5: ((at_driver(1), (-14, 4)), (at_esp("bottom", 1), (3, -14))),
    6: ((at_esp("top", 1), (-14, -14)), (at_esp("top", 2), (-20, 10))),
    7: ((at_driver(11), (10, 8)), (B_IN_PLUS, (-4, 22))),
    8: (([XT_MINUS[0], XT_MINUS[1] - 2.4, XT_MINUS[2] - 2], (-16, -8)), (at_esp("top", 10), (-24, 4))),
}
for n, ((red_tip, red_lean), (black_tip, black_lean)) in CHECKS.items():
    probe(f"check{n}-r", "red", red_tip, red_lean)
    probe(f"check{n}-b", "black", black_tip, black_lean)
part("check1-mark", "HVIN screws", "target", ring([HV_PLUS, 44.75, 18.05], 2.3) + ring([HV_MINUS, 44.75, 18.05], 2.3))
part("check2-mark", "IN+ and IN− pads", "target", pad_rings(CKT_B_AT, "IN+", "IN-"))
part("check7-mark", "IN+ pad", "target", pad_rings(CKT_B_AT, "IN+"))
part("check8-mark", "Ground path", "target", pad_rings(FAN_BUCK_AT, "IN-", "OUT-") + pad_rings(CKT_B_AT, "IN-", "OUT-") + ring([HV_MINUS, 44.75, 18.05], 2.3))
part("check9-mark", "Empty pins", "target", [
    paint(HILITE), *(box(ESP_ROW_X["bottom"] - .6, ESP_ROW_X["bottom"] + .6, esp_pin_y(i) - .6, esp_pin_y(i) + .6, 5.95, 12.6) for i in (3, 11))], CKT_ESP_AT)


pulls: Shapes = []
for x in (TERMINAL_X["B1"], TERMINAL_X["B2"], TERMINAL_X["A1"], TERMINAL_X["A2"], HV_MINUS, HV_PLUS):
    pulls += arrow([x, 66, 14], [0, 1, 0], 15)
for module in (FAN_BUCK_AT, CKT_B_AT):
    for name in BUCK_PAD:
        end = -1 if name[0] == "I" else 1          # the wires come out from under the board's ends
        p = pad(module, name, -1)
        pulls += arrow([p[0] + end * 4, p[1], p[2]], [end, 0, .35], 14)
for p in (XT_MINUS, XT_PLUS):
    pulls += arrow([p[0], p[1], p[2] + 12], [0, 0, 1], 16)
part("check11-pull", "Tug here", "tug", pulls)

# ==================== 36 V power supply and its mains inlet (4.1 to 4.4) ====================
# Terminal order and pitch as on 350/360 W supplies of this type (Mean Well LRS-350, S-360-36). The size is the casing's
# inside. The inlet's cut-out and the slot for the 36 V lead are in the casing's lid.
PSU_NAME, C14_NAME = "36 V power supply", "IEC C14 mains inlet"
PSU_W, PSU_L, PSU_H = 113, 215, 50
PSU_SCREW = {n: 98 - 9.5 * i for i, n in enumerate(("L", "N", "E", "V-3", "V-2", "V-1", "V+3", "V+2", "V+1"))}
SCREW_Y, SCREW_Z = 11, 12.6
MAINS = {"E": ("#2f9e44", "Ground wire, green/yellow", "w-green"), "N": (WIRE["blue"], "Neutral wire, blue", "w-blue"),
         "L": ("#7a4a21", "Live wire, brown", "w-brown")}
C14_TAB = {"L": (-7, -2), "N": (7, -2), "E": (0, 4)}      # seen from the front, ground up: live on the left
SLEEVE = "#e6eaec"


def ground_sign(x: float, y: float, z: float, h: float, color: str, flip: int = 1) -> Shapes:
    """The protective-ground symbol, lying at height z; flip=-1 raises it downwards."""
    a, b = sorted((z, z + flip * .05))
    bar = [box(x - w, x + w, y - d - .06 * h, y - d + .06 * h, a, b) for w, d in ((.45 * h, 0), (.29 * h, .22 * h), (.13 * h, .44 * h))]
    return [paint(color), box(x - .06 * h, x + .06 * h, y, y + .5 * h, a, b), *bar]


def psu() -> Shapes:
    """Terminals at y = 0, cover up. Seen from the terminal end, + is on the left and the mains is on the right."""
    side = [[0, 0], [PSU_L, 0], [PSU_L, PSU_H], [26, PSU_H], [6, 30], [0, 28]]
    s = [paint("#c3c9cd"), box(1, PSU_W - 1, 26, PSU_L, 1, PSU_H), box(0, PSU_W, 0, PSU_L, 0, 1),
         ["prism", "x", side, 0, 1], ["prism", "x", side, PSU_W - 1, PSU_W]]
    s += [paint("#22272b"), *(slab_z(x + 5 * i, x + 5 * i + 2, 58, 82, PSU_H, PSU_H + .05, .9) for x in (18, 66) for i in range(6)),
          cyl("z", [38, 168, 0], 27, PSU_H, PSU_H + .05, 56), paint("#c3c9cd")]
    s += [["tube", [[38 + r * math.cos(math.radians(a)), 168 + r * math.sin(math.radians(a)), PSU_H + .3] for a in range(0, 361, 12)], .9, 8] for r in (9, 15, 21)]
    s += [box(37, 39, 141, 195, PSU_H, PSU_H + .8), box(11, 65, 167, 169, PSU_H, PSU_H + .8)]
    s += [paint("#1d2124"), box(17, 103, 3, 25, 1, 9), box(17, 103, 18, 25, 9, 16)]
    s += [box(x - .7, x + .7, 3, 18, 9, 18) for x in [PSU_SCREW["L"] + 4.75 - 9.5 * i for i in range(10)]]
    for x in PSU_SCREW.values():
        s += [paint(SILVER), box(x - 3.8, x + 3.8, 5, 17.5, 9, SCREW_Z - .8), cyl("z", [x, SCREW_Y, 0], 3, SCREW_Z, SCREW_Z + 2, 28),
              paint("#5c6469"), box(x - 2.4, x + 2.4, SCREW_Y - .35, SCREW_Y + .35, SCREW_Z + 2, SCREW_Z + 2.05),
              box(x - .35, x + .35, SCREW_Y - 2.4, SCREW_Y + 2.4, SCREW_Z + 2, SCREW_Z + 2.05)]
    s += [paint("#f4f5f3"), box(15, 105, 28, 40, PSU_H, PSU_H + .06)]
    for n, x in PSU_SCREW.items():
        s += ground_sign(x, 34.2, PSU_H + .06, 7, INK) if n == "E" else [text(n[:2].replace("-", "−"), x, 34, PSU_H + .12, 4.6, INK)]
    return s


def psu_selector() -> Shapes:
    x = PSU_W
    return [paint("#1d2124"), slab_x(62, 92, 16, 32, x, x + .4, 1.5), paint("#c92a2a"), slab_x(65, 89, 19, 29, x + .4, x + 1, 1),
            text("230V", x + 1.05, 77, 24, 6, "#ffffff", (0, 1, 0), (0, 0, 1))]


def c14() -> Shapes:
    """Panel surface at z = 0, pins facing +z, ground towards +y."""
    def face(w: float, h: float, c: float) -> list:
        return [[-w, -h], [w, -h], [w, h - c], [w - c, h], [-w + c, h], [-w, h - c]]

    s = [paint("#25292d"), ["prism", "z", [[-26, -4], [-15, -11], [15, -11], [26, -4], [26, 4], [15, 11], [-15, 11], [-26, 4]], 0, 3],
         ["prism", "z", face(13.6, 9.6, 5), -15, 0], ["prism", "z", face(13.6, 9.6, 5), 3, 4.5],
         paint("#0b0d0e"), ["prism", "z", face(12, 8, 4.4), 4.5, 4.55]]
    for x in (-21, 21):
        s += [paint(SILVER), cyl("z", [x, 0, 0], 2.7, 3, 4.6, 24), paint("#5c6469"), box(x - 2, x + 2, -.3, .3, 4.6, 4.65)]
    for n, (x, y) in C14_TAB.items():
        s += [paint(SILVER), box(x - 1, x + 1, y - 2, y + 2, 4.55, 5.2), box(x - .4, x + .4, y - 3.15, y + 3.15, -23, -15)]
        s += ground_sign(4.6, 4.6, -15.02, 4, SILK, -1) if n == "E" else [text(n, x * 1.55, -6.6, -15.05, 3.2, SILK, (-1, 0, 0), (0, 1, 0))]
    return s


# ----- on the machine: the casing stands upright, terminals up -----
C14_AT = [-211.2, -147.8, 173]
LID_SEAT = [0, -3, -25]     # the CAD parks the lid above the casing; this puts its screw holes on the casing's
part("c14", C14_NAME, "electronics", c14(), [C14_AT[i] + LID_SEAT[i] for i in range(3)], loose=False, parent="psu-lid")
part("psu-in", PSU_NAME, "electronics", psu() + psu_selector(), [-133.5, -117.6, 122], [[0, 1, -1], 180])

# ----- the lids' M3 heat inserts and the casing's lid screws (3.1, 4.4), measured on the printed parts -----
def lid_insert(pid: str, axis: str, at: list, mouth: float, sgn: int, parent: str) -> None:
    """An insert flush with the hole's outer end `mouth`; `sgn` is the direction it was pressed in from."""
    a0, a1 = sorted((mouth, mouth - sgn * 5))
    mid = (a0 + a1) / 2
    part(pid, "M3 heat insert", "insert", [cyl(axis, at, 2.35, a0, a1, 20), cyl(axis, at, 2.5, mid - .6, mid + .6, 20)],
         loose=False, approx=False, parent=parent, dir=[sgn * v for v in AXIS_DIR[axis]])


CASE_HOLE, CASE_X = [0, -143, 127.5], (-248.75, -131.25)       # countersunk, 90 degrees, in the casing's 2 mm side walls
for side, sgn, face in (("l", -1, CASE_X[0]), ("r", 1, CASE_X[1])):
    lid_insert(f"insert-psu-lid-side-{side}", "x", CASE_HOLE, face - sgn * 2.4, sgn, "psu-lid")
    lid_insert(f"insert-driver-housing-lid-{side}", "x", [0, 66.8, -71], sgn * 30, sgn, "driver-housing")
    y, z = CASE_HOLE[1:]
    cone = [[face - sgn * d, y, z] for d in (0, .3, 1.75, 8)]
    part(f"bolt-psu-lid-{side}", "M3 × 8 countersunk screw", "bolt", [
        tube(cone, [2.9, 2.9, 1.5, 1.5], 24), paint("#5c6469"), cyl("x", [0, y, z], 1.1, *sorted((face, face + sgn * .05)), 6)],
         loose=False, approx=False, parent="psu-enclosure", dir=[sgn, 0, 0])
for n, x in enumerate((-230.8, -188.8), 1):
    lid_insert(f"insert-psu-lid-c14-{n}", "z", [x, -150.6, 0], 148, 1, "psu-lid")
for n, y in enumerate((-159.87, -143.37), 1):
    lid_insert(f"insert-psu-lid-clamp-{n}", "x", [0, y, 141], -156.25, -1, "psu-lid")

# ----- on the bench: the lid lies open in front of the terminals -----
PSU_AT = [80, 60, 0]
LID_X, LID_Y, LID_Z = PSU_AT[0] - 133.25, PSU_AT[1] + 74.25, 8      # inside up; C14 and slot face their own terminals
OPEN_C14 = [LID_X - C14_AT[0], LID_Y + C14_AT[1], LID_Z]
SLOT = [LID_X + 152.7, LID_Y - 148.25]
part("psu-unit", PSU_NAME, "electronics", psu(), PSU_AT)
part("psu-switch", "Input voltage selector", "electronics", psu_selector(), PSU_AT)
part("psu-lid-open", "36v PSU Enclosure Lid", "printed", [], [LID_X, LID_Y, 173 + LID_Z], [[0, 1, 0], 180], **{
    "from": [{"doc": "boxes", "label": "PSU enclosure lid"}]})
part("c14-open", C14_NAME, "electronics", c14(), OPEN_C14, [[0, 1, 0], 180])

# For the check the lid is turned over: outside up, pins reachable
CHECK_Z = 42
CHECK_C14 = [LID_X - C14_AT[0], PSU_AT[1] - 45, CHECK_Z]
part("psu-lid-check", "36v PSU Enclosure Lid", "printed", [], [LID_X, CHECK_C14[1] + C14_AT[1], CHECK_Z - 173], [[0, 0, 1], 180], **{
    "from": [{"doc": "boxes", "label": "PSU enclosure lid"}]})
part("c14-check", C14_NAME, "electronics", c14(), CHECK_C14, [[0, 0, 1], 180])


def psu_screw(name: str) -> list:
    return [PSU_AT[0] + PSU_SCREW[name], PSU_AT[1] + SCREW_Y, SCREW_Z]


def psu_fork(name: str, color: str) -> Shapes:
    """Insulated fork terminal under a screw of the supply, its wire leaving towards -y."""
    return fork(psu_screw(name), color)


def striped(points: list, r: float, color: str, stripe: bool) -> Shapes:
    out = [paint(color), tube(points, r)]
    return out + [paint("#f2d024"), tube([[x + r * .3, y, z + r * .55] for x, y, z in points], r * .62)] if stripe else out


for n, (color, name, kind) in MAINS.items():
    sx, sy, sz = psu_screw(n)
    lead_in = [[sx, sy - 27, sz + 4], [sx, sy - 19, sz + .6]]
    tx, ty = OPEN_C14[0] - C14_TAB[n][0], OPEN_C14[1] + C14_TAB[n][1]
    top = LID_Z + 15
    lift = {"E": 0, "N": 7, "L": 3}[n]
    part("mains-" + n.lower(), name, kind, [
        paint(SLEEVE), slab_z(tx - 2, tx + 2, ty - 4.2, ty + 4.2, top + 1, top + 17, 1.2),
        *striped([[tx, ty, top + 16], [tx, ty, top + 24 + lift], [tx + (sx - tx) * .4, ty + 16, top + 28 + lift], [sx, sy - 42, 30 + lift / 2], *lead_in], 1.45, color, n == "E"),
        *psu_fork(n, SLEEVE)])
    cx, cy = CHECK_C14[0] - C14_TAB[n][0], CHECK_C14[1] - C14_TAB[n][1]
    part("mains-check-" + n.lower(), name, kind, [
        *striped([[cx, cy, CHECK_Z - 20], [cx, cy, CHECK_Z - 28], [cx, cy + 14, 9], [sx, sy - 36, 9], *lead_in], 1.45, color, n == "E"), *psu_fork(n, SLEEVE)])

for c, screw, dx, dy in (("red", "V+2", -1.7, -1.55), ("black", "V-1", 1.7, 1.55)):       # side by side in the lid's channel
    sx, sy, sz = psu_screw(screw)
    x, y = SLOT[0], SLOT[1] + dy
    part("dc-" + c, f"36 V lead, {c}", "w-" + c, [
        paint(WIRE[c]), tube([[sx, sy - 19, sz + .6], [sx, sy - 27, sz + 4], [sx, sy - 42, 31], [sx + (x - sx) * .6, sy - 58, 42], [x, y + 3, 40], [x, y, 28], [x, y, 9], [x + dx, y - 5, 3.5], [x + dx, y - 34, 3], [x + dx, y - 62, 3]], 1.5),
        *psu_fork(screw, "#b3261f" if c == "red" else "#1d2023")])

# The printed clamp on the lead (tools/build_psu_lead_clamp.py), tightened on the wires as drawn; plate, rib and its two M3 x 10
CLAMP_X, CLAMP_Y, CLAMP_Z = LID_X + 156.25 + 1.4, LID_Y - 148.62, 173 + LID_Z - 166
part("lead-clamp", "PSU lead clamp", "printed", [
    slab_x(CLAMP_Y - 12.3, CLAMP_Y + 12.3, CLAMP_Z - 4.8, CLAMP_Z + 4.8, CLAMP_X, CLAMP_X + 3, 2),
    slab_y(CLAMP_X - 3.45, CLAMP_X + 1, CLAMP_Z - 4.8, CLAMP_Z + 4.8, CLAMP_Y - 3.3, CLAMP_Y + 3.3, 1.4)], approx=False)
for n, dy in enumerate((-8.25, 8.25), 1):
    part(f"bolt-lead-clamp-{n}", "M3 × 10 bolt", "bolt", [["bolt", "x", [0, CLAMP_Y + dy, CLAMP_Z], CLAMP_X + 3, 1, 3, 10, *HEAD[3]]], approx=False)

probe("ground-r", "red", [CHECK_C14[0], CHECK_C14[1] - 4, CHECK_Z + 5.2], (20, -8))
CASE_SCREW = [PSU_AT[0] + 107, PSU_AT[1] + 46, PSU_H]      # one of the metal case's own screws; their places differ per PSU
part("case-screw", "Screw of the PSU's metal case", "electronics", [
    paint(SILVER), cyl("z", CASE_SCREW, 3.4, PSU_H, PSU_H + 1.4, 28), paint("#5c6469"),
    *(box(CASE_SCREW[0] - w, CASE_SCREW[0] + w, CASE_SCREW[1] - d, CASE_SCREW[1] + d, PSU_H + 1.4, PSU_H + 1.45) for w, d in ((2.6, .4), (.4, 2.6)))])
probe("ground-b", "black", [CASE_SCREW[0], CASE_SCREW[1], PSU_H + 1.4], (16, -6))

# ==================== bench: female XT60 on the PSU lead (4.3, 4.4) ====================
XT60_AT = [140, -6, 0]
part("xt60-f", "Female XT60 on the PSU lead", "electronics", xt60_female(24), XT60_AT)
for c, dx in (("red", 3.6), ("black", -3.6)):
    part("psu-lead-" + c, f"PSU lead, {c}", "w-" + c, [
        paint(WIRE[c]), tube([[dx, 0, 24.5], [dx, 0, 17], [dx - 9, 3 - dx * .3, 7], [-34, 6 - dx * .7, 3], [-78, 8 - dx * .7, 3]], 1.7),
        paint("#1d2023" if c == "black" else "#b3261f"), tube([[dx, 0, 24], [dx, 0, 16.5]], 2.5, 24)], XT60_AT)
# The finished lead at the open lid, for the check in 4.3: + on the left, like the wires in the slot
LEAD_XT = [SLOT[0], SLOT[1] - 88, 0]
part("dc-xt60", "Female XT60 on the PSU lead", "electronics", xt60_female(24), LEAD_XT, [[0, 0, 1], 180])
for c, side in (("red", -1), ("black", 1)):
    x, y = LEAD_XT[:2]
    part("dc-end-" + c, f"36 V lead, {c}", "w-" + c, [
        paint(WIRE[c]), tube([[SLOT[0] + side * 1.7, y + 28, 3], [SLOT[0] + side * 1.9, y + 16, 3], [x + side * 3.2, y + 5, 6], [x + side * 3.6, y, 17], [x + side * 3.6, y, 24.5]], 1.5),
        paint("#1d2023" if c == "black" else "#b3261f"), tube([[x + side * 3.6, y, 24], [x + side * 3.6, y, 16.5]], 2.5, 24)])
probe("lead-r", "red", [LEAD_XT[0] - 3.6, LEAD_XT[1], 38], (-14, -8))
probe("lead-b", "black", [psu_screw("V+2")[0], psu_screw("V+2")[1], SCREW_Z + 2], (-16, -6))
probe("volt-xt-r", "red", [XT60_AT[0] + 3.6, XT60_AT[1], 38], (16, 6))
probe("volt-xt-b", "black", [XT60_AT[0] - 3.6, XT60_AT[1], 38], (-18, 6))

if __name__ == "__main__":
    save(sys.argv[1])
