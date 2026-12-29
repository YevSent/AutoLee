"""Ball screw kit and coupler of the interactive manual, imported by components.py.

Adds the parts to drawings.PARTS: each one on the machine (Steps 3.2 to 3.4) and laid out on the bench (Step 3.2, view 1).
Every drawing has its origin on the screw's axis, z up towards the motor and -y towards the machine's front.

Sizes in mm. Sources: screw and ball nut from the kit drawing (docs/mechanical/img/SFU1605 ball screw 300mm.jpg); BK12 from
Sorotec's datasheet; BF12 and bracket (DSG16H) from sellers' tables; which way round they sit from the designer's photos.
The coupler is 30 mm long (measured by a builder), so its clamp screw lines up with the hole in Frame-Top's side.
"""
import math

from drawings import SILVER, Shapes, box, cyl, paint, part, tube

SCREW_300_UP = 50                          # the 300 mm screw raises the BK12, the coupler and the motor by this much
AXIS = (.13, 11.81)                        # x and y of the ball screw on the machine
SHOULDER_Z, BK12_Z, NUT_Z, BF12_Z, COUPLER_Z = 8.8, 13.8, -98.35, -187.5, 66.4     # origins on the machine, 250 mm screw
BF_SHOULDER_Z = -176.2
FLANGE_SCREW_DEG = (0, 45, 135, 180, 225, 315)      # none at the front and back, where the flange has its flats
FLANGE_SCREW_R, GREASE_DEG = 19, 22.5
STEEL, DARK_STEEL, BLACK, DARK, ALU = "#d3d8db", "#9aa1a6", "#33383c", "#14171a", "#cdd2d6"
BLOCK_HOLES = tuple((x, y) for x in (-22.88, 22.87) for y in (-17.56, .69))
M5_HOLE_R = 2.75


def polar(r: float, deg: float) -> tuple[float, float]:
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def spot(x: float, y: float, z: float, r: float, color: str = DARK) -> Shapes:
    """A hole or ring, drawn as a thin disc centred on the surface z."""
    return [paint(color), cyl("z", [x, y, 0], r, z - .03, z + .03)]


# ---------- drawings ----------
def thread(z0: float, z1: float, pitch: float = 5, r: float = 6.9, ridge: float = 1.1) -> Shapes:
    """Ball screw thread: a core with a helical ridge."""
    steps = int((z1 - z0 - 2 * ridge) / pitch * 6)
    helix = [[*polar(r, 60 * i), z0 + ridge + pitch * i / 6] for i in range(steps + 1)]
    return [paint(DARK_STEEL), cyl("z", [0, 0, 0], r, z0, z1), paint(STEEL), tube(helix, ridge, 5)]


def screw(length: float) -> Shapes:
    """Origin at the upper shoulder. Up: d12 x 39 with M12x1 x 14, then d10 x 15. Down: thread, then d10 x 11."""
    low = 65 - length
    rings = [[0, 0, 25 + i] for i in range(15)]
    return [*thread(low, 0), paint(STEEL), cyl("z", [0, 0, 0], 6, 0, 25), paint(DARK_STEEL),
            tube(rings, [6 if i % 2 else 5.6 for i in range(15)], 28), paint(STEEL), cyl("z", [0, 0, 0], 5, 39, 54),
            cyl("z", [0, 0, 0], 5, low - 8, low), paint(DARK_STEEL), cyl("z", [0, 0, 0], 4.7, low - 9.15, low - 8),
            paint(STEEL), cyl("z", [0, 0, 0], 5, low - 11, low - 9.15)]


def ball_nut() -> Shapes:
    """Origin under the flange: flange d48 x 10 with flats 40 apart, body d28 x 32 below it."""
    flat = math.degrees(math.asin(20 / 24))
    arc = [flat * (i / 8 - 1) for i in range(17)]
    outline = [[*polar(24, a)] for a in arc] + [[*polar(24, 180 + a)] for a in arc]
    s = [paint(STEEL), ["prism", "z", outline, 0, 10], cyl("z", [0, 0, 0], 14, -32, 0), *spot(0, 0, 10, 11, "#eceae3")]
    for a in FLANGE_SCREW_DEG:
        s += spot(*polar(FLANGE_SCREW_R, a), 10, M5_HOLE_R)
    return [*s, paint(DARK), tube([[*polar(r, GREASE_DEG), 5] for r in (23.5, 24.05)], 2.6, 20)]


def grease_nipple() -> Shapes:
    """M6, 45 degrees, in the flange's edge (ball nut's origin), its tip turned to the machine's open side."""
    def out(r: float, past: float = 0) -> list[float]:
        (x, y), (dx, dy) = polar(r, GREASE_DEG), polar(past, GREASE_DEG - 45)
        return [x + dx, y + dy, 5]

    return [paint("#d9b04c"), tube([out(16), out(24.1)], 2.5, 18), tube([out(24.1), out(28)], 4, 6),
            tube([out(28), out(29.5), out(29.5, 5)], [2.6, 2.8, 2.6], 18),
            tube([out(29.5, r) for r in (5, 6, 7.4, 8.6)], [3.2, 3.2, 2, 1.6], 18)]


def nut_bracket() -> Shapes:
    """Origin on the axis at the top face: 52 x 39.7 x 40, flat front with the four threads for the sled."""
    s = [paint(ALU), ["prism", "z", [[-26, -19.41], [26, -19.41], [26, .5], [13.5, 20.29], [-13.5, 20.29], [-26, .5]], -40, 0]]
    s += spot(0, 0, 0, 14.1) + spot(0, 0, -40, 14.1)
    for a in FLANGE_SCREW_DEG:
        s += spot(*polar(FLANGE_SCREW_R, a), 0, 2.2)
    return s + [paint(DARK), *(cyl("y", [x, 0, z], 2.2, -19.44, -19.38) for x in (-20, 20) for z in (-31.9, -7.9))]


def block(narrow: float, height: float) -> Shapes:
    """Housing of a BK12 or BF12: 60 wide, 43 deep, its base to the front, `narrow` wide at the back."""
    n = narrow / 2
    outline = [[-30, -25], [30, -25], [30, 7.5], [n, 7.5], [n, 16], [n - 2, 18], [2 - n, 18], [-n, 16], [-n, 7.5], [-30, 7.5]]
    s = [paint(BLACK), ["prism", "z", outline, 0, height]]
    for x, y in BLOCK_HOLES:
        s += spot(x, y, 0, M5_HOLE_R) + spot(x, y, height, M5_HOLE_R)
    return s


def bk12() -> Shapes:
    """Origin at the housing's lower face; the cover plate with its four screws is below it, towards the thread."""
    s = [*block(34, 25), paint("#454b51"), box(-17, 17, -17, 17, -5, 0)]
    for x in (-13.2, 13.2):
        for y in (-13.2, 13.2):
            s += [*spot(x, y, -5, 3.4, SILVER), *spot(x, y, -5.03, 1.7)]
    for z, up in ((-5, -1), (25, 1)):      # seal, inner ring and bore on both faces
        s += [*spot(0, 0, z, 12), paint(STEEL), cyl("z", [0, 0, 0], 8.5, *sorted((z, z + up * (1.4 if up > 0 else .1)))),
              *spot(0, 0, z + up * (1.4 if up > 0 else .1), 6)]
    return s


def lock_nut() -> Shapes:
    """M12x1, 19 across its flats, 7 high (BK12's origin), its set screw to the front right."""
    side = [polar(9.5 / math.cos(math.radians(22.5)), 22.5 + 45 * i) for i in range(8)]
    return [paint("#454b51"), ["prism", "z", [list(p) for p in side], 26.4, 33.4], *spot(0, 0, 33.4, 6), *spot(0, 0, 26.4, 6),
            paint(SILVER), tube([[*polar(r, -45), 29.9] for r in (9, 9.6)], 1.9, 16), paint(DARK), tube([[*polar(r, -45), 29.9] for r in (9.6, 9.65)], 1, 6)]


def bf12() -> Shapes:
    """Origin at the lower face; the bearing goes in from the top."""
    return [*block(35, 20), *spot(0, 0, 20, 13.2), *spot(0, 0, 0, 10)]


def bearing() -> Shapes:
    """6000ZZ, 10 x 26 x 8. Origin at the screw's lower shoulder, against which it sits."""
    s = [paint(STEEL), cyl("z", [0, 0, 0], 13, -8, 0)]
    for z, up in ((-8, -1), (0, 1)):
        s += [*spot(0, 0, z, 11.2, DARK_STEEL), *spot(0, 0, z + up * .03, 7.2, STEEL), *spot(0, 0, z + up * .06, 5)]
    return s


def circlip() -> Shapes:
    """S10 retaining ring in the groove below the bearing, its two eyes to the front."""
    gap = 28
    outer = [list(polar(6.4, -90 + gap + (360 - 2 * gap) * i / 24)) for i in range(25)]
    inner = [list(polar(4.75, -90 - gap + (2 * gap - 360) * i / 24)) for i in range(25)]
    s = [paint(BLACK), ["prism", "z", outer + inner, -9.1, -8.1]]
    for x in (-2.9, 2.9):
        s += [paint(BLACK), cyl("z", [x, -6.6, 0], 1.8, -9.1, -8.1, 20), *spot(x, -6.6, -9.1, .8, SILVER), *spot(x, -6.6, -8.1, .8, SILVER)]
    return s


def coupler() -> Shapes:
    """Clamp coupler d25 x 30, origin at its middle: 10 mm bore below, 8 mm above, clamp screws to the machine's right."""
    s = [paint(ALU), cyl("z", [0, 0, 0], 12.5, -15, 15), paint(BLACK)]
    s += [cyl("z", [0, 0, 0], 12.53, z - .3, z + .3) for z in (-4.5, -1.5, 1.5, 4.5)]
    for z, up, bore in ((-15, -1, 5), (15, 1, 4)):
        s += [*spot(0, 0, z, bore), paint(DARK), box(-.5, .5, bore, 12.55, *sorted((z + up * .03, z - up * 9))),
              paint(BLACK), cyl("x", [0, 8.6, z - up * 4.6], 2.6, 5, 10), paint(SILVER), cyl("x", [0, 8.6, z - up * 4.6], 1.3, 10, 10.05, 6)]
    return s


# ---------- on the machine ----------
def fitted(pid: str, name: str, shapes: Shapes, z: float, raised: bool = False, **extra) -> None:
    """A part on the screw's axis; `raised` ones sit 50 mm higher with the 300 mm screw."""
    part(pid, name, "hardware", shapes, [*AXIS, z], loose=False, **({"when": "screw=250"} if raised else {}), **extra)
    if raised:
        part(pid + "@300", name, "hardware", shapes, [*AXIS, z + SCREW_300_UP], loose=False, when="screw=300", variantOf=pid, **extra)


NAMES = {"nut": "Ball nut", "bracket": "Ball nut bracket", "nipple": "M6 grease nipple", "bk12": "BK12 fixed support",
         "lock": "BK12 lock nut, M12", "bf12": "BF12 floating support", "bearing": "BF12 bearing", "circlip": "Circlip, 10 mm shaft",
         "coupler": "Coupler 8 → 10 mm"}
part("ballscrew", "Ball screw SFU1605, 250 mm", "hardware", screw(250), [*AXIS, SHOULDER_Z], loose=False, when="screw=250")
part("ballscrew@300", "Ball screw SFU1605, 300 mm", "hardware", screw(300), [*AXIS, SHOULDER_Z + SCREW_300_UP], loose=False,
     when="screw=300", variantOf="ballscrew")
fitted("ballnut", NAMES["nut"], ball_nut(), NUT_Z)
part("grease-nipple", NAMES["nipple"], "hardware", grease_nipple(), [*AXIS, NUT_Z])     # optional: loose, so only the view that names it shows it
fitted("nut-bracket", NAMES["bracket"], nut_bracket(), NUT_Z)
fitted("bk12", NAMES["bk12"], bk12(), BK12_Z, raised=True)
fitted("bk12-nut", NAMES["lock"], lock_nut(), BK12_Z, raised=True)
fitted("bf12", NAMES["bf12"], bf12(), BF12_Z)
fitted("bf12-bearing", NAMES["bearing"], bearing(), BF_SHOULDER_Z)
fitted("bf12-circlip", NAMES["circlip"], circlip(), BF_SHOULDER_Z)
fitted("coupler", NAMES["coupler"], coupler(), COUPLER_Z, raised=True)
# The nut and its bracket on their own, travelling with the sled in Phase 7
part("nut-moving", "Ball nut and bracket", "hardware", ball_nut() + nut_bracket() + [paint(BLACK)] + [
    ["bolt", "z", [*polar(FLANGE_SCREW_R, a), 0], 10, 1, 5, 10, 8.5, 5] for a in FLANGE_SCREW_DEG], [*AXIS, NUT_Z])

# ---------- the kit laid out on the bench (z 0), front row towards the viewer at -y ----------
LYING, FACE_TOP, FACE_BOTTOM = [[0, 1, 0], 90], [[1, 0, 0], 90], [[0, 1, 1], 180]   # turned so that this face looks to the front
for suffix, mm, extra in (("", 250, {"when": "screw=250"}), ("@300", 300, {"when": "screw=300", "variantOf": "kit-screw"})):
    part("kit-screw" + suffix, f"Ball screw SFU1605, {mm} mm", "hardware", screw(mm), [71, 35, 24], LYING, **extra)
part("kit-ballnut", NAMES["nut"], "hardware", ball_nut(), [-25, 35, 24], LYING)
part("kit-bk12", NAMES["bk12"], "hardware", bk12(), [-90, -65, 25], FACE_BOTTOM)
part("kit-bf12", NAMES["bf12"], "hardware", bf12(), [-10, -65, 25], FACE_TOP)
part("kit-bearing", NAMES["bearing"], "hardware", bearing(), [-10, -85.3, 25], FACE_TOP)
part("kit-bracket", NAMES["bracket"], "hardware", nut_bracket(), [65, -85, 19.41], FACE_TOP)
part("kit-coupler", NAMES["coupler"], "hardware", coupler(), [120, -75, 15])
part("kit-lock-nut", NAMES["lock"], "hardware", lock_nut(), [-90, -125, -26.4])
part("kit-circlip", NAMES["circlip"], "hardware", circlip(), [-10, -125, 9.1])
