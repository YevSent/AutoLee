"""Realistic components of the interactive manual: one drawing each, placed on the machine and on the bench.

Usage:  python3 -I manual/src/components.py <out.json>

manifest.json includes the output. A component is drawn once, at its own origin, and every use is a placement of it.
All sizes are in mm. Sources: driver and ESP board measured from the makers' CAD (no maker mesh is copied); fan,
motor and converters from BOM.md and docs/components; multimeter, crimps and XT60 are schematic.

Draw only what a builder looks for, connects or checks. Chip markings, unused pin names and small board parts are left out.
"""
import json
import math
import sys

Shapes = list
PARTS: list = []

SILVER, GOLD, CHIP, PCB, IVORY = "#c4cacf", "#d9b04c", "#2a2e33", "#30363b", "#ece8dc"
SILK, HOLE, PLASTIC, FRAME, HILITE = "#f2f4f4", "#14171a", "#212528", "#ff7a2e", "#e8590c"
SOLDER, FERRULE, COLLAR, COPPER, PAPER_INK = "#cfd4d8", "#d5dadd", "#e9e6dd", "#c98b4a", "#202428"
WIRE = {"green": "#2f9e44", "black": "#26292c", "red": "#d3302a", "blue": "#2563eb", "orange": "#ff8c00"}


# ---------- shape helpers (primitives of build_model.py) ----------
def part(pid: str, name: str, kind: str, shapes: Shapes, at: list | None = None, turn: list | None = None, **extra) -> None:
    """Add a part. Bench parts are the default; machine parts pass loose=False. `turn` is [axis, degrees], then `at`."""
    p = {"id": pid, "name": name, "kind": kind, "approx": True, "loose": True, "shapes": shapes, **extra}
    if not p["loose"]:
        del p["loose"]
    if turn:
        p["rotate"] = turn
    if at:
        p["translate"] = at
    PARTS.append(p)


def paint(color: str) -> list:
    return ["color", color]


def box(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> list:
    return ["box", x0, x1, y0, y1, z0, z1]


def cyl(axis: str, centre: list, r: float, a0: float, a1: float, seg: int = 40) -> list:
    return ["cyl", axis, centre, r, a0, a1, seg]


def tube(points: list, r: float | list, seg: int = 18) -> list:
    return ["tube", points, r, seg]


def rounded(x0: float, x1: float, y0: float, y1: float, r: float, n: int = 6) -> list:
    """Outline of a rectangle with rounded corners."""
    out = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        out += [[round(cx + r * math.cos(math.radians(a + 90 * i / n)), 3),
                 round(cy + r * math.sin(math.radians(a + 90 * i / n)), 3)] for i in range(n + 1)]
    return out


def slab_x(y0: float, y1: float, z0: float, z1: float, x0: float, x1: float, r: float) -> list:
    return ["prism", "x", rounded(y0, y1, z0, z1, r), x0, x1]


def slab_y(x0: float, x1: float, z0: float, z1: float, y0: float, y1: float, r: float) -> list:
    return ["prism", "y", rounded(x0, x1, z0, z1, r), y0, y1]


def slab_z(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float, r: float) -> list:
    return ["prism", "z", rounded(x0, x1, y0, y1, r), z0, z1]


def text(t: str, x: float, y: float, z: float, h: float, color: str = SILK, right: tuple = (1, 0, 0), up: tuple = (0, 1, 0)) -> list:
    return ["label", t, [x, y, z], h, color, list(right), list(up)]


def text_up(t: str, x: float, y: float, z: float, h: float, color: str = SILK) -> list:
    return text(t, x, y, z, h, color, (0, 1, 0), (-1, 0, 0))


def solder(x: float, y: float) -> Shapes:
    return [paint(SOLDER), tube([[x, y, 1.7], [x, y, 2.4], [x, y, 3.4]], [1.6, 1.3, .5], 20)]


def strands(x0: float, x1: float, y: float, z: float, r: float) -> Shapes:
    """Bare stranded copper along x."""
    out = [paint(COPPER)]
    for k in range(7):
        a, d = math.radians(60 * k), 0 if k == 6 else r * .62
        out.append(tube([[x0, y + d * math.cos(a), z + d * math.sin(a)],
                         [x1, y + d * math.cos(a + .5), z + d * math.sin(a + .5)]], r * .42, 10))
    return out


def outline(x0: float, x1: float, y0: float, y1: float, z: float, w: float = .9, color: str = FRAME) -> Shapes:
    """Highlight frame lying on a surface."""
    return [paint(color), box(x0 - w, x1 + w, y0 - w, y0, z, z + .5), box(x0 - w, x1 + w, y1, y1 + w, z, z + .5),
            box(x0 - w, x0, y0, y1, z, z + .5), box(x1, x1 + w, y0, y1, z, z + .5)]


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
                text("NEMA 23", 1, 0, 55.82, 5.5, PAPER_INK)]


# ---------- LM2596 module, 43 x 21, components up ----------
BUCK_A_NAME, BUCK_B_NAME = "Buck A · LM2596HVS (36 → 24 V)", "Buck B · LM2596S (24 → 5 V)"
BUCK_PAD = {"IN+": (2.2, 18.8), "IN-": (2.2, 2.2), "OUT+": (40.8, 18.8), "OUT-": (40.8, 2.2)}
BUCK_HOLES = ((7.0, 18.25), (36.0, 2.75))   # over the driver housing's two inserts


def pad(at: list, name: str, z: float = 1.7) -> list:
    """A pad of a module placed at `at`, in world coordinates."""
    return [at[0] + BUCK_PAD[name][0], at[1] + BUCK_PAD[name][1], z]


def buck(chip: str) -> Shapes:
    def can(x: float, y: float, r: float, h: float) -> Shapes:
        return [paint("#30353b"), tube([[x, y, z] for z in (1.6, 2.6, 3.1, 3.6, h - .5, h)], [r, r, r - .3, r, r, r - .4], 36),
                paint(SILVER), cyl("z", [x, y, 0], r - .6, h, h + .15)]

    s = [paint("#2b59a8"), slab_z(0, 43, 0, 21, 0, 1.6, .8)]
    for name, (x, y) in BUCK_PAD.items():
        s += [paint(GOLD), box(x - 1.7, x + 1.7, y - 1.7, y + 1.7, 1.6, 1.68), paint(HOLE), cyl("z", [x, y, 0], .75, 1.68, 1.72, 18),
              text(name.replace("-", "−"), x + (.4 if name[0] == "I" else -.2), y + (-2.8 if y > 10 else 2.8), 1.62, 1.15)]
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
        s += outline(x - 1.7, x + 1.7, y - 1.7, y + 1.7, 1.62, .7, HILITE)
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
        return ["prism", "z", out, 18.4, 19.2]

    s = [paint("#2a2e32"), slab_z(0, 40, 0, 40, 0, 4, 3)]
    s += [slab_z(x, x + 9, y, y + 9, 4, 16, 2.5) for x, y in ((0, 0), (31, 0), (0, 31), (31, 31))]
    s += [cyl("z", c, 19.6, 4, 16, 56), slab_z(0, 40, 0, 40, 16, 18, 3), paint("#0e1012"), cyl("z", c, 18.8, 18, 18.1, 64), paint("#4a5157")]
    s += [blade(k) for k in range(7)]
    s += [paint("#33393e"), cyl("z", c, 8.6, 18.1, 19.8, 48), paint("#0e1012")]
    s += [cyl("z", [x, y, 0], 2.1, 18, 18.1) for x in (4, 36) for y in (4, 36)]
    return s + [paint("#eef0f0"), cyl("z", c, 7.4, 19.8, 19.85, 48), text("24 V", 20, 20, 19.87, 2.6, PAPER_INK)]


# ==================== the components on the machine ====================
# Way round: the inserts allow the driver and the converters to be turned by 180 degrees and the docs do not say which
# way they go. Drawn with the screw terminals up, towards the motor leads. To turn one, change `turn` and `at` here.
FACING_BACK = [[0, 1, 1], 180]            # local x, y, z -> world -X, +Z, +Y (component side towards the lid)
SCREW_300_UP = 50                         # the 300 mm screw raises the motor and the display by this much


def up(at: list) -> list:
    return [at[0], at[1], at[2] + SCREW_300_UP]


part("tmc", TMC_NAME, "electronics", tmc_board() + tmc_mode() + tmc_cfg() + tmc_fan_header(), [25, 70.1, -64.5], FACING_BACK, loose=False)
part("buck-a", BUCK_A_NAME, "electronics", buck("LM2596HVS"), [21, 68.5, 2.25], FACING_BACK, loose=False)
part("buck-b", BUCK_B_NAME, "electronics", buck("LM2596S"), [21, 68.5, 25.0], FACING_BACK, loose=False)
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
HEAD = {2: (3.8, 2), 3: (5.5, 3), 4: (7, 4), 5: (8.5, 5)}                         # socket head: diameter, height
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

MOUNT = ((-20.25, -22.5, 0), (20.25, -22.5, 0), (.75, 46.5, 0))                   # 6.5 mm holes: an M4 head needs a washer
fasteners("washer-mount", "M4 washer, 12 mm wide", [0, 0, 1], [[cyl("z", list(c), 6, 64, 65)] for c in MOUNT], raised=True)
screws("bolt-mount", 4, 16, "z", 65, 1, MOUNT, raised=True)
screws("bolt-motor", 4, 16, "z", 96, 1, tuple((x, y, 0) for x in (-23.44, 23.7) for y in (-11.76, 35.38)), raised=True)

screws("bolt-tmc", 3, 5, "y", 70.1, 1, tuple((x, 0, z) for x in (-25, 25) for z in (-60.5, -18.5)))
FAN_HOLES = tuple((x, y, 0) for x in (-26, 6) for y in (77.5, 109.5))
screws("bolt-fan", 3, 30, "z", -98.5, -1, FAN_HOLES)
fasteners("nut-fan", "M3 lock nut", [0, 0, 1], [hex_nut(list(c[:2]), -74.5, 1, 5.5, 4) for c in FAN_HOLES])
screws("bolt-buck-a", 3, 8, "y", 70.1, 1, ((14, 0, 20.5), (-15, 0, 5)))
screws("bolt-buck-b", 3, 8, "y", 70.1, 1, ((14, 0, 43.25), (-15, 0, 27.75)))
screws("bolt-panel", 4, 20, "y", -54.7, -1, ((.5, 0, 12.75),), raised=True)

# The press's own fixings on its guide posts, seen in the designer's photos through the opening in Frame-Top
for i, x in enumerate((-11, 11), 1):
    part(f"post-nut-{i}", "Hex fixing on the guide post, from the press", "bolt", [
        cyl("z", [x, -39.5, 0], 7, -56, -54.8), *hex_nut([x, -39.5], -54.8, 1, 10, 7)], loose=False, dir=[0, 0, 1])

# ==================== XT60, ON/OFF switch and E-stop (3.6) ====================
# XT60: 27.1 x 9.1 x 16.7 mm (seller's figures) on the driver housing's keyed slot; its holes are 20.5 mm apart in the print.
XT60_SHELL = [[-8, -1.6], [-5.4, -4.1], [8, -4.1], [8, 4.1], [-5.4, 4.1], [-8, 1.6]]
xt60_male = [paint("#e6b422"), slab_z(-13.5, 13.5, -4.55, 4.55, -2.5, 0, 4.4), ["prism", "z", XT60_SHELL, -9.5, -2.5], ["prism", "z", XT60_SHELL, 0, 7.2],
             paint("#5b460c"), ["prism", "z", [[x * .86, y * .78] for x, y in XT60_SHELL], -9.55, -9.5]]
for x in (-10.25, 10.25):
    xt60_male += [paint("#33290a"), cyl("z", [x, 0, 0], 1.5, -2.55, -2.5)]
for x in (-3.6, 3.6):
    xt60_male += [paint(GOLD), cyl("z", [x, 0, 0], 1.75, -9.7, -9.5), cyl("z", [x, 0, 0], 2.4, 7.2, 12)]
part("xt60-m", "XT60 panel connector, male", "electronics", xt60_male, [14.5, 68.5, -98.5], loose=False)

# Toggle switch: 12 mm bushing in the round hole beside the fan, lever as in the designer's photos
r_nut = [[round(8.1 * math.cos(math.radians(60 * k)), 3), round(8.1 * math.sin(math.radians(60 * k)), 3)] for k in range(6)]
part("switch", "ON/OFF switch", "electronics", [
    paint("#24282c"), slab_z(-7.5, 7.5, -13, 13, 4, 19, 1.2), paint(SILVER), slab_z(-8, 8, -13.4, 13.4, 3.9, 5, 1),
    cyl("z", [0, 0, 0], 5.9, -7.5, 4), ["prism", "z", r_nut, -2.4, 0], tube([[0, 0, -7], [0, 2, -14], [0, 4.6, -23], [0, 5, -24.3]], [2, 2.3, 3.1, 2.4], 24),
    paint(GOLD), box(-3, 3, -8.4, -7.6, 19, 26), box(-3, 3, 7.6, 8.4, 19, 26)], [20, 97.5, -98.5], loose=False)

# E-stop: 16 mm neck in the hole of the housing's angled face
ESTOP_AT, ESTOP_TILT = [-.1, -3.95, 221.07], [[1, 0, 0], 54.46]
ESTOP = [paint("#1b1e21"), cyl("z", [0, 0, 0], 10.5, 0, 2.2), cyl("z", [0, 0, 0], 7.8, -13, 6), paint("#c62828"),
         tube([[0, 0, z] for z in (5, 7, 9, 14, 16.5, 17.5)], [9.5, 13, 14.5, 14.5, 13, 10], 48), paint("#8e9498"), cyl("z", [0, 0, 0], 10, -5.6, -2.6, 6),
         paint("#24282c"), slab_z(-9, 9, -9, 9, -30, -13, 1.5), paint(GOLD)] + [box(x - .4, x + .4, y - 1.6, y + 1.6, -36, -30) for x in (-5, 5) for y in (-5, 5)]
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
part("mark-mode", "Check here", "target", outline(*MODE_BOX, .05))
part("mark-cfg", "Check here", "target", outline(*CFG_BOX, .05))


def jumper(x: float, y: float, z: float = 26) -> Shapes:
    return [paint("#d23a2e"), box(x - 2.5, x + 2.5, y - 1.2, y + 1.2, z, z + 5.2), box(x - 1.4, x + 1.4, y - .9, y + .9, z + 5.2, z + 6.2),
            paint("#5b1712"), box(x - 1.75, x - .8, y - .45, y + .45, z - .02, z + .02), box(x + .8, x + 1.75, y - .45, y + .45, z - .02, z + .02)]


part("jumper-mode", "Jumper cap", "cap", jumper(50.68, 9.01) + jumper(50.68, 11.55))
part("jumper-cfg", "Jumper cap", "cap", jumper(-1.25, 14.82) + jumper(-1.25, 19.9))


def twin_ferrule(x: float, color: str, ends: tuple) -> Shapes:
    """Two wires in one twin ferrule, pushed into the screw terminal at x."""
    s = [paint(FERRULE), tube([[x, 45, 4.6], [x, 55, 4.6]], 1.05), paint(COLLAR), slab_y(x - 2.2, x + 2.2, .9, 8.3, 53.5, 62, 2.1), paint(color)]
    return s + [tube([[x, 61, z], [x + (e - x) * .25, 70, z], [x + (e - x) * .9, 88, 4.6], [e, 110, 4.6]], 1.55) for e, z in zip(ends, (6.3, 2.9))]


part("hv-minus", "G1 + G3 in one twin ferrule", "w-black", twin_ferrule(TERMINAL_X["GND"], WIRE["black"], (27, 32)))
part("hv-plus", "P3 + P5 in one twin ferrule", "w-red", twin_ferrule(TERMINAL_X["8-60V"], WIRE["red"], (38, 43)))
for i, (terminal, c) in enumerate((("B1", "green"), ("B2", "black"), ("A1", "red"), ("A2", "blue"))):
    x, end = TERMINAL_X[terminal], 6 * i
    part(f"motor-m{i + 1}", f"M{i + 1}, {c}", "w-" + c, [
        paint(FERRULE), tube([[x, 45, 4.6], [x, 55, 4.6]], .95), paint(COLLAR), tube([[x, 53.5, 4.6], [x, 55, 4.6], [x, 61, 4.6]], [1.5, 2.1, 2.2], 24),
        paint(WIRE[c]), tube([[x, 60, 4.6], [x + (end - x) * .2, 70, 4.6], [x + (end - x) * .9, 90, 4.6], [end, 110, 4.6]], 1.5)])
for name, y in LED_Y.items():
    part("led-" + name.lower(), f"{name} LED, lit", "target", [
        paint("#a9f5b5"), cyl("z", [51.5, y, 0], 1.15, .02, .05, 28), paint("#19e04a"), box(50.65, 52.35, y - .45, y + .45, .05, .75)])

# Logic harness, ids and colours from docs/wiring/logic-harness.md: wire -> (driver position, ESP row, ESP position)
HARNESS_COLOR = {"S1": "#8b4513", "S2": "#2d6a2d", "S3": "#d63af9", "S4": "#1e5bff", "S5": "#00bcd4", "S6": "#7ed957",
                 "S7": "#ff8c00", "S8": "#6a1b9a", "S9": "#26292c", "S10": "#f2d024", "S11": "#d3302a", "S12": "#26292c"}
HOUSINGS = {"a": ("top", 1, ("S8", "S7", "S6", "S5", "S4", "S3")), "b": ("bottom", 1, ("S1", "S2")), "c": ("bottom", 8, ("S10", "S9", "S12"))}


def dupont(x: float, first: int, count: int) -> Shapes:
    y0, y1 = esp_pin_y(first) - 1.25, esp_pin_y(first + count - 1) + 1.25
    return [paint("#1b1e21"), box(x - 1.25, x + 1.25, y0, y1, 5.95, 19.95)]


lane = {"top": 0, "bottom": 0}
for key, (row, first, wires) in HOUSINGS.items():
    x = ESP_ROW_X[row]
    side = math.copysign(1, x)
    shapes = dupont(x, first, len(wires)) + [paint("#e03131"), cyl("x", [0, esp_pin_y(first), 17.5], .75, *sorted((x + side * 1.25, x + side * 1.3)), 20)]
    shapes.append(text(key.upper(), x + side * 1.27, esp_pin_y(first) + 2.54 * (len(wires) - 1) / 2, 12, 2.4, SILK, (0, side, 0), (0, 0, 1)))
    for i, w in enumerate(wires):
        y, n = esp_pin_y(first + i), lane[row]
        lane[row] += 1
        tx, z = x + (n - 2.5 if row == "top" else n - 2) * 1.75, 25 + 1.7 * n
        shapes += [paint(HARNESS_COLOR[w]), tube([[x, y, 19.8], [x, y, z - 2.5], [x + (tx - x) * .4, y - 4, z], [tx, -30, z - 2], [tx, -56, 14]], .72, 12)]
    part("harness-" + key, f"Housing {key.upper()}: {' '.join(wires)}", "w-black", shapes)

plug = [paint(IVORY), box(9.4, 27.06, .8, 3.0, 1.3, 7), box(8.7, 27.76, .1, 3.7, 6.35, 10), paint("#e03131"), cyl("y", [10.5, 0, 8.2], .6, .05, .1, 20)]
for i, (w, color) in enumerate(HARNESS_COLOR.items()):
    x = 10.5 + 1.5 * i
    tx = 18.75 + (x - 18.75) * 1.25
    plug += [paint(color), tube([[x, 1.9, 9.9], [x, 1.4, 14], [x + (tx - x) * .5, -7, 16.5], [tx, -20, 11], [tx, -42, 6]], .62, 12)]
part("harness-driver", "12-way 1.5 mm housing", "w-black", plug)

# The display as it is mounted, last of all (6.3, 6.7): its screws come from behind, so its wires pass through the mount first
def through_mount(power: bool) -> Shapes:
    out: Shapes = []
    for row, first, wires in (*HOUSINGS.values(), *((("top", 11, ("P9",)), ("top", 10, ("G7",))) if power else ())):
        x = ESP_ROW_X[row]
        out += dupont(x, first, len(wires))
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
    fitted("esp-wires", "Wires to the display", "w-black", through_mount(True), True)
    fitted("harness-out", "Housings A, B and C", "w-black", through_mount(False), True, out=30)

ESP_BUCK_AT = [-92, -8, 0]
part("esp-buck", BUCK_B_NAME, "electronics", buck("LM2596S"), ESP_BUCK_AT)
for wid, color, kind, name, position in (("p9", "orange", "w-orange", "OUT+", 11), ("g7", "black", "w-black", "OUT-", 10)):
    a, x, y = pad(ESP_BUCK_AT, name), ESP_ROW_X["top"], esp_pin_y(position)
    part("esp-" + wid, wid.upper(), kind, [
        *solder(a[0], a[1]), *dupont(x, position, 1), paint(WIRE[color]),
        tube([[a[0], a[1], 3], [a[0] + 8, a[1], 9], [a[0] + 20, (a[1] + y) / 2, 24], [x - 4, y, 28], [x, y, 25], [x, y, 19.8]], 1.1)])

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
# Generic meter: dial OFF, V~, V DC, ohm, continuity; jacks 10A, COM, V-ohm. Knob, dial marker and display are parts of
# their own, so a step picks the exact setting by naming them.
MX, MY, MZ = 202, 0, 20
DIAL = [MX + 40, MY - 4]
DIAL_ANGLE = {"OFF": 158, "V~": 118, "V⎓": 78, "Ω": 38, "•)))": -2}
JACK_X, JACK_Y, PLUG_TOP = {"10A": MX + 12, "COM": MX + 34, "VΩ": MX + 56}, MY - 47, MZ + 16
LEAD = {"red": "VΩ", "black": "COM"}


def dial_at(mode: str, r: float) -> tuple:
    a = math.radians(DIAL_ANGLE[mode])
    return DIAL[0] + r * math.cos(a), DIAL[1] + r * math.sin(a)


meter = [paint("#e8a81c"), slab_z(MX, MX + 80, MY - 70, MY + 70, 0, MZ - 2.5, 11), paint("#30353a"), slab_z(MX + 4, MX + 76, MY - 66, MY + 66, MZ - 2.5, MZ, 8),
         paint("#15181a"), slab_z(MX + 9, MX + 71, MY + 31, MY + 61, MZ, MZ + .5, 3), paint("#454c52"), cyl("z", [*DIAL, 0], 17.5, MZ, MZ + .6, 56)]
for mode in DIAL_ANGLE:
    x, y = dial_at(mode, 18.6)
    meter += [paint("#dfe3e5"), cyl("z", [x, y, 0], .65, MZ, MZ + .3, 12)]
    x, y = dial_at(mode, 25.2)
    meter.append(text(mode, x, y, MZ + .6, 4.4))
for name, x in JACK_X.items():
    meter += [paint("#8b9297" if name == "COM" else WIRE["red"]), cyl("z", [x, JACK_Y, 0], 5.6, MZ, MZ + 1),
              paint("#0d0f10"), cyl("z", [x, JACK_Y, 0], 3.6, MZ + 1, MZ + 1.1), text(name, x + 11.4, JACK_Y, MZ + .1, 3.5)]
part("meter", "Multimeter", "meter", meter)

for key, mode in (("ohm", "Ω"), ("beep", "•)))"), ("volt", "V⎓")):
    a = math.radians(DIAL_ANGLE[mode])

    def turned(u: float, v: float) -> list:
        return [DIAL[0] + u * math.cos(a) - v * math.sin(a), DIAL[1] + u * math.sin(a) + v * math.cos(a)]

    part("knob-" + key, "Dial", "meter", [
        paint("#23272b"), cyl("z", [*DIAL, 0], 14, MZ + .6, MZ + 3, 48),
        paint("#565e65"), ["prism", "z", [turned(-13, -3.6), turned(9, -3.6), turned(14.5, 0), turned(9, 3.6), turned(-13, 3.6)], MZ + 3, MZ + 9],
        paint("#ffffff"), ["prism", "z", [turned(4, -.8), turned(12.6, -.8), turned(12.6, .8), turned(4, .8)], MZ + 9, MZ + 9.2]])
    x, y = dial_at(mode, 25.2)
    part("mark-" + key, "Dial position", "target", [paint(HILITE), slab_z(x - 6.2, x + 6.2, y - 4.2, y + 4.2, MZ, MZ + .5, 2)])

for key, (reading, unit, symbol) in {
        "ohm-open": ("OL", "Ω", ""), "ohm-coil": ("0.9", "Ω", ""),
        "beep-open": ("OL", "Ω", "•)))"), "beep-on": ("0.0", "Ω", "•)))"),
        "volt-0": ("0.0", "V⎓", ""), "volt-36": ("36.0", "V⎓", ""), "volt-24": ("24.0", "V⎓", ""), "volt-5": ("5.0", "V⎓", "")}.items():
    z, ink = MZ + .85, "#15210f"
    lcd = [paint("#b9c9a6"), slab_z(MX + 11, MX + 69, MY + 33, MY + 59, MZ + .5, MZ + .8, 2), text(reading, MX + 35, MY + 44, z, 13, ink), text(unit, MX + 61, MY + 41, z, 6, ink)]
    part("lcd-" + key, "Meter display", "meter", lcd + ([text(symbol, MX + 60, MY + 54, z, 3.6, ink)] if symbol else []))

for c, jack in LEAD.items():
    x = JACK_X[jack]
    part("plug-" + c, f"Meter plug, {c}", "p-" + c, [paint(WIRE[c]), tube([[x, JACK_Y, z] for z in (MZ + 1.1, MZ + 2, MZ + 10, PLUG_TOP)], [4.4, 4.7, 4.2, 2.2], 28)])
    part("tail-" + c, f"Meter lead, {c}", "p-" + c, [paint(WIRE[c]), tube(
        [[x, JACK_Y, PLUG_TOP - 1], [x - 1, JACK_Y - 6, PLUG_TOP + 4], [x - 5, JACK_Y - 20, PLUG_TOP - 6], [x - 9, JACK_Y - 34, 6], [x - 12, JACK_Y - 46, 3]], 1.5)])


def probe(pid: str, c: str, tip: list, lean: tuple) -> None:
    """A test probe touching `tip`, leaning by `lean` per 34 mm of height, with its lead back to the meter's jack."""
    red, jx = c == "red", JACK_X[LEAD[c]]
    v = [lean[0], lean[1], 34]
    n = math.sqrt(sum(q * q for q in v))

    def along(d: float) -> list:
        return [round(tip[k] + v[k] / n * d, 3) for k in range(3)]

    end = along(56)
    part(pid, "Meter probe, " + c, "p-" + c, [
        paint(FERRULE), tube([along(d) for d in (0, 1.6, 13)], [.15, .8, .8], 14),
        paint(WIRE[c]), tube([along(d) for d in (12, 14, 17, 17.2, 19, 19.2, 48, 56)], [1.7, 2.5, 2.9, 4.6, 4.6, 3.0, 3.5, 1.9], 24),
        tube([along(55), along(62), [end[0] + (3 if red else -3), -52, 16], [(end[0] + jx) / 2, -94 if red else -88, 4],
              [jx - 9, -88 if red else -84, 10], [jx - 2.5, JACK_Y - 13, PLUG_TOP - 3], [jx - .6, JACK_Y - 4, PLUG_TOP + 3], [jx, JACK_Y, PLUG_TOP - 1]], 1.5)])


for n, (r, b) in enumerate((("green", "black"), ("red", "blue"), ("green", "red")), 1):
    probe(f"coil{n}-r", "red", [133, LEAD_Y[r], 3], (14, 16))
    probe(f"coil{n}-b", "black", [133, LEAD_Y[b], 3], (28, 2))

# ==================== bench: converters (2.6, 5.1, 5.4, 5.5, 5.6) ====================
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
        paint(WIRE[c]), tube([[x - 1.5, y, 3], [x - 8, y, 5], [x - 26, y - dy * 3, 3], [x - 62, y - dy * 4, 2.5]], 1.5), *solder(x, y)])

NET_BUCK_AT, NET_FAN_AT = [204, -6, 0], [198, 30, 0]     # 24 V net: Buck A at BUCK_AT, Buck B beside it
part("net-buck-b", BUCK_B_NAME, "electronics", buck("LM2596S"), NET_BUCK_AT)
for wid, c, out, into in (("p8", "red", "OUT+", "IN+"), ("g6", "black", "OUT-", "IN-")):
    a, b = pad(BUCK_AT, out), pad(NET_BUCK_AT, into)
    part("net-" + wid, wid.upper(), "w-" + c, [
        *solder(*a[:2]), *solder(*b[:2]), paint(WIRE[c]),
        tube([[a[0], a[1], 3], [a[0] + 6, a[1], 6], [(a[0] + b[0]) / 2, a[1] - 2, 5], [b[0] - 6, b[1], 6], [b[0], b[1], 3]], 1.5)])
part("net-fan", FAN_NAME, "hardware", fan(), NET_FAN_AT, when="fan=bucka")
for c, name, dy, z in (("red", "OUT+", 1.3, 9), ("black", "OUT-", -1.3, 13)):
    x, y, _ = pad(BUCK_AT, name)
    part("net-fan-" + c, "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [[x, y, 3], [x + 3, y + 4, z], [x + 14, 24 + dy * 2, z], [NET_FAN_AT[0] + 1, NET_FAN_AT[1] + 6 + dy, 8]], .8)], when="fan=bucka")

# ==================== bench: fan route (2.4, 6.4) ====================
FAN_AT, FAN_BUCK_AT = [98, -36, 0], [82, 34, 0]
part("fan-bench", FAN_NAME, "hardware", fan(), FAN_AT)
part("fan-label", "Fan label: read its current", "target", [
    paint(HILITE), cyl("z", [20, 20, 0], 8.3, 19.8, 20.3, 48), paint("#eef0f0"), cyl("z", [20, 20, 0], 7.4, 20.3, 20.6, 48),
    text("24 V", 20, 22.6, 20.63, 2.2, PAPER_INK), text("? A", 20, 17.8, 20.63, 3.2, HILITE)], FAN_AT)
part("fan-buck", BUCK_A_NAME, "electronics", buck("LM2596HVS"), FAN_BUCK_AT)
part("fan-buck-used", BUCK_A_NAME, "electronics", buck("LM2596HVS"), FAN_BUCK_AT, when="fan=bucka")
part("fan-buck-t", "OUT+ and OUT− pads", "target", pad_rings(FAN_BUCK_AT, "OUT+", "OUT-"), when="fan=bucka")
part("fanplug", "Fan plug", "tape", [
    paint(IVORY), slab_z(48.8, 53, 13.7, 20, 2, 13.4, .5), box(53, 53.9, 15.2, 18.5, 2, 11),
    paint("#b9b4a5"), box(49.6, 52.2, 14.8, 16.2, 13.4, 13.45), box(49.6, 52.2, 17.4, 18.8, 13.4, 13.45)], when="fan=header")
for c, name, dy in (("red", "OUT+", 1.3), ("black", "OUT-", -1.3)):
    y = FAN_PIN_Y[c]
    part("fanplug-" + c, "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [[FAN_AT[0] + 1, FAN_AT[1] + 34 + dy, 8], [84, FAN_AT[1] + 36 + dy * 1.6, 9], [68, 8 + dy * 1.6, 21], [54, y, 25], [50.9, y, 20], [50.9, y, 14]], .8)], when="fan=header")
    x, y, _ = pad(FAN_BUCK_AT, name)
    part("fansolder-" + c, "Fan lead", "w-" + c, [paint(WIRE[c]), tube(
        [[FAN_AT[0] + 39, FAN_AT[1] + 32 + dy, 8], [FAN_AT[0] + 52, FAN_AT[1] + 38 + dy, 9], [FAN_AT[0] + 50, y - 8 + dy * 2, 14], [x + 7, y, 8], [x + 1.2, y, 3]], .8),
        *solder(x, y)], when="fan=bucka")

# ==================== bench: test crimps, enlarged (2.5) ====================


def tug(pid: str, x: float, y: float, z: float) -> None:
    part(pid, "Tug here", "tug", [paint(HILITE), tube([[x, y, z], [x + 20, y, z], [x + 20, y, z], [x + 31, y, z]], [1.7, 1.7, 5, .05], 28)])


def crimp_wing(x0: float, x1: float, w: float, h: float, t: float) -> list:
    return ["prism", "x", [[-w, .4], [w, .4], [w, h * .62], [w * .62, h], [.25, h * .8], [.25, h * .8 - t], [w * .55, h - t * 1.3], [w - t, h * .58], [w - t, .4 + t],
                           [-w + t, .4 + t], [-w + t, h * .58], [-w * .55, h - t * 1.3], [-.25, h * .8 - t], [-.25, h * .8], [-w * .62, h], [-w, h * .62]], x0, x1]


def big_ferrule(r: float) -> Shapes:
    xs = (-28, -27.6, -20, -19.4, -18.2, -17.6, -13, -12.4, -11.2, -10.6, 2)
    return [paint(FERRULE), tube([[x, 0, 5] for x in xs], [r - .2, r, r, r - .45, r - .45, r, r, r - .45, r - .45, r, r], 36)]


part("dup-lead", "26 AWG harness lead", "w-orange", [
    paint("#f08a1c"), tube([[x, 0, 4.2] for x in (9, 30, 60, 90)], 2.3, 24), *strands(-7, 9, 0, 4.2, 1.35), *strands(88, 96, 0, 4.2, 1.35)])
part("dup-contact", "Dupont contact", "metal", [
    paint("#d2b26a"), slab_x(-3.4, 3.4, .4, 7.4, -42, -14, .8), paint("#1b1d1f"), slab_x(-2.2, 2.2, 1.6, 6.2, -42.05, -42, .5),
    paint("#b8984f"), ["prism", "z", [[-34, -1.2], [-24, -1.2], [-22, 0], [-24, 1.2], [-34, 1.2]], 7.4, 8.2],
    paint("#d2b26a"), box(-14, 18, -1.6, 1.6, .4, 1.1), crimp_wing(-5, 5, 2.3, 6.0, .55), crimp_wing(10, 17, 3.0, 7.4, .6)])
tug("dup-tug", 50, 0, 18)
for n, side in ((1, 1), (2, -1)):   # same colour: a red and a black wire in one ferrule would be a short
    part(f"tw-lead-{n}", "18 AWG silicone wire", "w-red", [
        paint(WIRE["red"]), tube([[12, side * 4.1, 5], [40, side * 4.6, 5], [66, side * 8.4, 5], [92, side * 9, 5]], 4, 24),
        *strands(-24, 12, side * 1.75, 5, 1.75), *strands(91, 97, side * 9, 5, 1.9)])
part("tw-ferrule", "Twin ferrule, 2 × 18 AWG", "metal", big_ferrule(4))
part("tw-collar", "Ferrule collar", "tape", [paint(COLLAR), slab_x(-6.2, 6.2, .2, 9.8, 0, 4, 4.7), slab_x(-9.2, 9.2, -.2, 10.2, 4, 20, 5)])
tug("tw-tug", 58, 0, 25)
part("sg-lead", "Motor lead", "w-green", [
    paint(WIRE["green"]), tube([[x, 0, 5] for x in (12, 40, 66, 92)], 3.2, 24), *strands(-24, 12, 0, 5, 1.8), *strands(91, 97, 0, 5, 1.8)])
part("sg-ferrule", "Single ferrule", "metal", big_ferrule(2.7))
part("sg-collar", "Ferrule collar", "tape", [paint(COLLAR), tube([[0, 0, 5], [4, 0, 5], [20, 0, 5]], [3.4, 4.6, 5.1], 36)])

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
        s += ground_sign(x, 34.2, PSU_H + .06, 7, PAPER_INK) if n == "E" else [text(n[:2].replace("-", "−"), x, 34, PSU_H + .12, 4.6, PAPER_INK)]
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

# ----- on the bench: the lid lies open in front of the terminals -----
PSU_AT = [80, 60, 0]
LID_X, LID_Y, LID_Z = PSU_AT[0] - 133.25, PSU_AT[1] + 74.25, 8      # inside up; C14 and slot face their own terminals
OPEN_C14 = [LID_X - C14_AT[0], LID_Y + C14_AT[1], LID_Z]
SLOT = [LID_X + 155.7, LID_Y - 148.4]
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


def fork(name: str, color: str) -> Shapes:
    """Insulated fork terminal under a screw of the supply, its wire leaving towards -y."""
    x, y, z = psu_screw(name)
    return [paint(FERRULE), box(x - 3.2, x + 3.2, y - 8, y + 3.4, z - .8, z), paint(color), tube([[x, y - 7, z + .6], [x, y - 9, z + .6], [x, y - 20, z + .6]], [2.2, 3, 2.7], 22)]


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
        *fork(n, SLEEVE)])
    cx, cy = CHECK_C14[0] - C14_TAB[n][0], CHECK_C14[1] - C14_TAB[n][1]
    part("mains-check-" + n.lower(), name, kind, [
        *striped([[cx, cy, CHECK_Z - 20], [cx, cy, CHECK_Z - 28], [cx, cy + 14, 9], [sx, sy - 36, 9], *lead_in], 1.45, color, n == "E"), *fork(n, SLEEVE)])

for c, screw, dx in (("red", "V+2", -1.7), ("black", "V-1", 1.7)):
    sx, sy, sz = psu_screw(screw)
    x, y = SLOT[0] + dx, SLOT[1]
    part("dc-" + c, f"36 V lead, {c}", "w-" + c, [
        paint(WIRE[c]), tube([[sx, sy - 19, sz + .6], [sx, sy - 27, sz + 4], [sx, sy - 42, 31], [sx + (x - sx) * .6, sy - 58, 42], [x, y + 3, 40], [x, y, 28], [x, y, 9], [x, y - 5, 3.5], [x, y - 34, 3], [x, y - 62, 3]], 1.5),
        *fork(screw, "#b3261f" if c == "red" else "#1d2023")])

probe("ground-r", "red", [CHECK_C14[0], CHECK_C14[1] - 4, CHECK_Z + 5.2], (20, -8))
probe("ground-b", "black", [PSU_AT[0] + 108, PSU_AT[1] + 46, PSU_H], (16, -6))

# ==================== bench: female XT60 on the PSU lead (4.3, 4.4) ====================
XT60_AT = [140, -6, 0]
xt60 = [paint("#e6b422"), ["prism", "z", [[-8, -1.6], [-5.4, -4.1], [8, -4.1], [8, 4.1], [-5.4, 4.1], [-8, 1.6]], 24, 40]]
for x in (-3.6, 3.6):
    xt60 += [paint("#8a6a12"), cyl("z", [x, 0, 0], 2.9, 40, 40.05), paint(GOLD), cyl("z", [x, 0, 0], 2.5, 40.05, 40.1),
             paint("#17191b"), cyl("z", [x, 0, 0], 1.7, 40.1, 40.15)]
part("xt60-f", "Female XT60 on the PSU lead", "electronics", xt60 + [
    text("−", -3.6, -4.12, 33, 5, PAPER_INK, (1, 0, 0), (0, 0, 1)), text("+", 3.6, -4.12, 33, 5, PAPER_INK, (1, 0, 0), (0, 0, 1))], XT60_AT)
for c, dx in (("red", 3.6), ("black", -3.6)):
    part("psu-lead-" + c, f"PSU lead, {c}", "w-" + c, [
        paint(WIRE[c]), tube([[dx, 0, 24.5], [dx, 0, 17], [dx - 9, 3 - dx * .3, 7], [-34, 6 - dx * .7, 3], [-78, 8 - dx * .7, 3]], 1.7),
        paint("#1d2023" if c == "black" else "#b3261f"), tube([[dx, 0, 24], [dx, 0, 16.5]], 2.5, 24)], XT60_AT)
probe("volt-xt-r", "red", [XT60_AT[0] + 3.6, XT60_AT[1], 38], (16, 6))
probe("volt-xt-b", "black", [XT60_AT[0] - 3.6, XT60_AT[1], 38], (-18, 6))

if __name__ == "__main__":
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump({"parts": PARTS}, f, ensure_ascii=False, separators=(",", ":"))
