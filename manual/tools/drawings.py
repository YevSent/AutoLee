"""Ready-made realistic drawings for a manual's part generator: multimeter, probes, connectors, wire ends, arrows.

A generator (manual/src/components.py) imports what it needs, adds its own components, and saves one JSON file that
manifest.json includes. See references/geometry-manifest.md, "Ready-made drawings", and components.example.py.

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    from drawings import Meter, part, save

Sizes are in mm and schematic: replace a drawing when the project has the real part's datasheet. Every function returns
shapes (primitives of build_model.py); part() turns shapes into a part.
"""
import json
import math

Shapes = list
PARTS: list = []

SILVER, GOLD, IVORY, HILITE = "#c4cacf", "#d9b04c", "#ece8dc", "#e8590c"
SILK, INK = "#f2f4f4", "#202428"                       # light and dark lettering
SOLDER, FERRULE, COLLAR, COPPER = "#cfd4d8", "#d5dadd", "#e9e6dd", "#c98b4a"
WIRE = {"green": "#2f9e44", "black": "#26292c", "red": "#d3302a", "blue": "#2563eb", "orange": "#ff8c00"}


# ---------- parts ----------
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


def save(path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"parts": PARTS}, f, ensure_ascii=False, separators=(",", ":"))


# ---------- shape helpers ----------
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


# ---------- look here ----------
def outline(x0: float, x1: float, y0: float, y1: float, z: float, w: float = .9, color: str = HILITE) -> Shapes:
    """Highlight frame lying on a surface."""
    return [paint(color), box(x0 - w, x1 + w, y0 - w, y0, z, z + .5), box(x0 - w, x1 + w, y1, y1 + w, z, z + .5),
            box(x0 - w, x0, y0, y1, z, z + .5), box(x1, x1 + w, y0, y1, z, z + .5)]


def arrow(start: list, direction: list, length: float, r: float = 1.3, head: float = 3.6, shaft: float = .6) -> Shapes:
    """Arrow from `start` along `direction`; `shaft` is the shaft's share of the length."""
    k = length / math.sqrt(sum(q * q for q in direction))
    neck, tip = ([start[i] + direction[i] * k * f for i in range(3)] for f in (shaft, 1))
    return [paint(HILITE), tube([start, neck, neck, tip], [r, r, head, .05], 28)]


# ---------- wire ends (a wire itself is paint() and tube()) ----------
def solder(x: float, y: float, z: float = 1.6) -> Shapes:
    """Solder joint on a pad whose surface is at z."""
    return [paint(SOLDER), tube([[x, y, z + .1], [x, y, z + .8], [x, y, z + 1.8]], [1.6, 1.3, .5], 20)]


def strands(x0: float, x1: float, y: float, z: float, r: float) -> Shapes:
    """Bare stranded copper along x."""
    out = [paint(COPPER)]
    for k in range(7):
        a, d = math.radians(60 * k), 0 if k == 6 else r * .62
        out.append(tube([[x0, y + d * math.cos(a), z + d * math.sin(a)],
                         [x1, y + d * math.cos(a + .5), z + d * math.sin(a + .5)]], r * .42, 10))
    return out


def ferrule(tip: list, twin: bool = False) -> Shapes:
    """Ferrule pointing towards -y from its tip. The wire enters the collar at y + 16; a twin's two wires enter one
    above the other, 1.7 mm above and below the tip's height."""
    x, y, z = tip
    if twin:
        return [paint(FERRULE), tube([tip, [x, y + 10, z]], 1.05), paint(COLLAR), slab_y(x - 2.2, x + 2.2, z - 3.7, z + 3.7, y + 8.5, y + 17, 2.1)]
    return [paint(FERRULE), tube([tip, [x, y + 10, z]], .95), paint(COLLAR),
            tube([[x, y + 8.5, z], [x, y + 10, z], [x, y + 16, z]], [1.5, 2.1, 2.2], 24)]


def fork(at: list, sleeve: str) -> Shapes:
    """Insulated fork terminal under a screw at `at` (top face of the fork). The wire leaves the sleeve at y - 20."""
    x, y, z = at
    return [paint(FERRULE), box(x - 3.2, x + 3.2, y - 8, y + 3.4, z - .8, z), paint(sleeve),
            tube([[x, y - 7, z + .6], [x, y - 9, z + .6], [x, y - 20, z + .6]], [2.2, 3, 2.7], 22)]


def dupont(x: float, y: float, count: int = 1, z: float = 5.95) -> Shapes:
    """Female 2.54 mm housing on upright pins, first pin at (x, y), the others towards +y. Wires enter at z + 14."""
    return [paint("#1b1e21"), box(x - 1.25, x + 1.25, y - 1.25, y + 2.54 * (count - 1) + 1.25, z, z + 14)]


def jumper(x: float, y: float, z: float = 26) -> Shapes:
    """Jumper cap across two 2.54 mm pins side by side in x; z is its lower edge."""
    return [paint("#d23a2e"), box(x - 2.5, x + 2.5, y - 1.2, y + 1.2, z, z + 5.2), box(x - 1.4, x + 1.4, y - .9, y + .9, z + 5.2, z + 6.2),
            paint("#5b1712"), box(x - 1.75, x - .8, y - .45, y + .45, z - .02, z + .02), box(x + .8, x + 1.75, y - .45, y + .45, z - .02, z + .02)]


# ---------- XT60 ----------
XT60_SHELL = [[-8, -1.6], [-5.4, -4.1], [8, -4.1], [8, 4.1], [-5.4, 4.1], [-8, 1.6]]
XT60_PIN = {"-": -3.6, "+": 3.6}   # x of the contacts


def xt60_male() -> Shapes:
    """Panel connector, 27.1 x 9.1 x 16.7: mating side towards -z, flange at z -2.5 to 0, solder cups up to z 12."""
    s = [paint("#e6b422"), slab_z(-13.5, 13.5, -4.55, 4.55, -2.5, 0, 4.4), ["prism", "z", XT60_SHELL, -9.5, -2.5], ["prism", "z", XT60_SHELL, 0, 7.2],
         paint("#5b460c"), ["prism", "z", [[x * .86, y * .78] for x, y in XT60_SHELL], -9.55, -9.5]]
    for x in (-10.25, 10.25):
        s += [paint("#33290a"), cyl("z", [x, 0, 0], 1.5, -2.55, -2.5)]
    for x in XT60_PIN.values():
        s += [paint(GOLD), cyl("z", [x, 0, 0], 1.75, -9.7, -9.5), cyl("z", [x, 0, 0], 2.4, 7.2, 12)]
    return s


def xt60_female(z: float = 0) -> Shapes:
    """Cable connector from z to its mating face at z + 16, + and - on the side towards -y."""
    s = [paint("#e6b422"), ["prism", "z", XT60_SHELL, z, z + 16]]
    for x in XT60_PIN.values():
        s += [paint("#8a6a12"), cyl("z", [x, 0, 0], 2.9, z + 16, z + 16.05), paint(GOLD), cyl("z", [x, 0, 0], 2.5, z + 16.05, z + 16.1),
              paint("#17191b"), cyl("z", [x, 0, 0], 1.7, z + 16.1, z + 16.15)]
    return s + [text(sign.replace("-", "−"), x, -4.12, z + 9, 5, INK, (1, 0, 0), (0, 0, 1)) for sign, x in XT60_PIN.items()]


# ---------- multimeter ----------
class Meter:
    """Generic multimeter lying on the bench, 80 x 140 mm, its left edge at x, its middle at y.

    add_parts() adds each piece as a part of its own, so a view picks the exact setting by naming them:
      meter                       the body
      knob-<key>, mark-<key>      dial position and its highlight; keys: ohm, beep, volt, ac
      lcd-<key>                   one per reading passed in
      plug-red, plug-black        plugs in the VΩ and COM jacks
      tail-red, tail-black        short lead ends, for a view without probes
    probe() adds a probe on a point with its lead back to the jack: name it instead of the tail.
    Kinds used: meter, p-red, p-black, target (see `kinds` in steps.example.json).
    """
    ANGLE = {"OFF": 158, "V~": 118, "V⎓": 78, "Ω": 38, "•)))": -2}
    KEYS = {"ohm": "Ω", "beep": "•)))", "volt": "V⎓", "ac": "V~"}
    JACK = {"red": "VΩ", "black": "COM"}

    def __init__(self, x: float, y: float, height: float = 20) -> None:
        self.x, self.y, self.z = x, y, height
        self.dial = [x + 40, y - 4]
        self.jack_x, self.jack_y, self.plug_top = {"10A": x + 12, "COM": x + 34, "VΩ": x + 56}, y - 47, height + 16

    def dial_at(self, mode: str, r: float = 25.2) -> tuple:
        """x and y of a dial position, for callouts: the lettering is at the default radius."""
        a = math.radians(self.ANGLE[mode])
        return self.dial[0] + r * math.cos(a), self.dial[1] + r * math.sin(a)

    def body(self) -> Shapes:
        mx, my, mz = self.x, self.y, self.z
        s = [paint("#e8a81c"), slab_z(mx, mx + 80, my - 70, my + 70, 0, mz - 2.5, 11), paint("#30353a"), slab_z(mx + 4, mx + 76, my - 66, my + 66, mz - 2.5, mz, 8),
             paint("#15181a"), slab_z(mx + 9, mx + 71, my + 31, my + 61, mz, mz + .5, 3), paint("#454c52"), cyl("z", [*self.dial, 0], 17.5, mz, mz + .6, 56)]
        for mode in self.ANGLE:
            x, y = self.dial_at(mode, 18.6)
            s += [paint("#dfe3e5"), cyl("z", [x, y, 0], .65, mz, mz + .3, 12)]
            x, y = self.dial_at(mode)
            s.append(text(mode, x, y, mz + .6, 4.4))
        for name, x in self.jack_x.items():
            s += [paint("#8b9297" if name == "COM" else WIRE["red"]), cyl("z", [x, self.jack_y, 0], 5.6, mz, mz + 1),
                  paint("#0d0f10"), cyl("z", [x, self.jack_y, 0], 3.6, mz + 1, mz + 1.1), text(name, x + 11.4, self.jack_y, mz + .1, 3.5)]
        return s

    def knob(self, mode: str) -> Shapes:
        a, z = math.radians(self.ANGLE[mode]), self.z

        def turned(u: float, v: float) -> list:
            return [self.dial[0] + u * math.cos(a) - v * math.sin(a), self.dial[1] + u * math.sin(a) + v * math.cos(a)]

        return [paint("#23272b"), cyl("z", [*self.dial, 0], 14, z + .6, z + 3, 48),
                paint("#565e65"), ["prism", "z", [turned(-13, -3.6), turned(9, -3.6), turned(14.5, 0), turned(9, 3.6), turned(-13, 3.6)], z + 3, z + 9],
                paint("#ffffff"), ["prism", "z", [turned(4, -.8), turned(12.6, -.8), turned(12.6, .8), turned(4, .8)], z + 9, z + 9.2]]

    def mark(self, mode: str) -> Shapes:
        x, y = self.dial_at(mode)
        return [paint(HILITE), slab_z(x - 6.2, x + 6.2, y - 4.2, y + 4.2, self.z, self.z + .5, 2)]

    def display(self, reading: str, unit: str, symbol: str = "") -> Shapes:
        """The lit display. Up to four characters are drawn large, longer readings smaller."""
        x, y, z, ink = self.x, self.y, self.z + .85, "#15210f"
        long = len(reading) > 4
        s = [paint("#b9c9a6"), slab_z(x + 11, x + 69, y + 33, y + 59, self.z + .5, self.z + .8, 2),
             text(reading, x + (32 if long else 35), y + 44, z, 9 if long else 13, ink), text(unit, x + 61, y + 41, z, 6, ink)]
        return s + ([text(symbol, x + 60, y + 54, z, 3.6, ink)] if symbol else [])

    def plug(self, color: str) -> Shapes:
        x, y, z = self.jack_x[self.JACK[color]], self.jack_y, self.z
        return [paint(WIRE[color]), tube([[x, y, h] for h in (z + 1.1, z + 2, z + 10, self.plug_top)], [4.4, 4.7, 4.2, 2.2], 28)]

    def tail(self, color: str) -> Shapes:
        x, y, top = self.jack_x[self.JACK[color]], self.jack_y, self.plug_top
        return [paint(WIRE[color]), tube([[x, y, top - 1], [x - 1, y - 6, top + 4], [x - 5, y - 20, top - 6], [x - 9, y - 34, 6], [x - 12, y - 46, 3]], 1.5)]

    def add_parts(self, readings: dict, keys: tuple = ("ohm", "beep", "volt")) -> None:
        """`readings`: {key: (reading, unit, symbol)}, one display part each."""
        part("meter", "Multimeter", "meter", self.body())
        for key in keys:
            part("knob-" + key, "Dial", "meter", self.knob(self.KEYS[key]))
            part("mark-" + key, "Dial position", "target", self.mark(self.KEYS[key]))
        for key, reading in readings.items():
            part("lcd-" + key, "Meter display", "meter", self.display(*reading))
        for c in self.JACK:
            part("plug-" + c, f"Meter plug, {c}", "p-" + c, self.plug(c))
            part("tail-" + c, f"Meter lead, {c}", "p-" + c, self.tail(c))

    def probe(self, pid: str, color: str, tip: list, lean: tuple) -> None:
        """A probe touching `tip`, leaning by `lean` (x, y) per 34 mm of height. The lead runs in front of the meter, so
        keep the tested part to the left of it and lean the two probes apart."""
        red, jx, y = color == "red", self.jack_x[self.JACK[color]], self.y
        v = [lean[0], lean[1], 34]
        n = math.sqrt(sum(q * q for q in v))

        def along(d: float) -> list:
            return [round(tip[k] + v[k] / n * d, 3) for k in range(3)]

        end = along(56)
        part(pid, "Meter probe, " + color, "p-" + color, [
            paint(FERRULE), tube([along(d) for d in (0, 1.6, 13)], [.15, .8, .8], 14),
            paint(WIRE[color]), tube([along(d) for d in (12, 14, 17, 17.2, 19, 19.2, 48, 56)], [1.7, 2.5, 2.9, 4.6, 4.6, 3.0, 3.5, 1.9], 24),
            tube([along(55), along(62), [min(end[0] + (3 if red else -3), self.x - 11), y - 52, 16], [(end[0] + jx) / 2, y - (94 if red else 88), 4],
                  [jx - 9, y - (88 if red else 84), 10], [jx - 2.5, self.jack_y - 13, self.plug_top - 3], [jx - .6, self.jack_y - 4, self.plug_top + 3],
                  [jx, self.jack_y, self.plug_top - 1]], 1.5)])
