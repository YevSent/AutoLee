"""Build a coloured FreeCAD assembly of AutoLee from the project 3MF.

Writes four documents to model/freecad/:
  * AutoLee-assembly-250-vs-300mm.FCStd: 300 mm SFU1605 build with Frame-Top v2, as planned in
                                         docs/mechanical/ballscrew-300mm.md; the changes are highlighted.
                                         Has the driver housing with Buck B's bosses
  * AutoLee-stock-250mm.FCStd:           stock build, 250 mm SFU1605
  * AutoLee-separate-boxes.FCStd:        PSU enclosure and lid (position not defined)
  * AutoLee-Frame-Top-v2.FCStd:          Frame-Top v2 alone, as one printable solid
  * AutoLee-DriverHousing-BuckB.FCStd:   DriverHousing 36v with one Buck A boss moved and two bosses for Buck B,
                                         as one printable solid

The 3MF holds print-bed positions only, so the assembly positions here were
derived by matching mating features (hole patterns, tongue/channel) between the
meshes. Hardware (ball screw, BK12/BF12, nut, coupler, motor, Lee posts) and the
electronics in the driver housing are drawn as simple approximate shapes for reference only.

Run (needs the FreeCAD GUI modules for colours; no window is shown):
  flatpak run --env=QT_QPA_PLATFORM=offscreen \
      --env=AUTOLEE_REPO=$PWD org.freecad.FreeCAD tools/build_assembly.py
Optional: --env=AUTOLEE_DELTA=50  (Δ in mm, from Step 0 of the plan)
          --env=AUTOLEE_CHECKS=0  (skip the overlap checks at the end, which take about 15 minutes)
Progress, errors and check results go to model/freecad/build_assembly.log.
"""
import os
import zipfile
import xml.etree.ElementTree as ET

import numpy as np
import FreeCAD as App
import Mesh
import MeshPart
import Part
from FreeCAD import Vector, Placement, Rotation

REPO = os.environ.get("AUTOLEE_REPO", os.getcwd())
SRC = os.path.join(REPO, "model", "AutoLeeConcept-v1.32-36v.3mf")
OUT_DIR = os.path.join(REPO, "model", "freecad")
OUT = {  # document key -> file name
    "v2": "AutoLee-assembly-250-vs-300mm.FCStd",
    "stock": "AutoLee-stock-250mm.FCStd",
    "boxes": "AutoLee-separate-boxes.FCStd",
    "ft_v2": "AutoLee-Frame-Top-v2.FCStd",
    "dh_b": "AutoLee-DriverHousing-BuckB.FCStd",
}
LOG = os.path.join(REPO, "model", "freecad", "build_assembly.log")
DELTA = float(os.environ.get("AUTOLEE_DELTA", "50"))
V2_OFFSET = 0.0  # world x offset of the 300 mm assembly (each build has its own document)
PRINT_PART_OFFSET = 0.0  # world x offset of the standalone printable Frame-Top v2

log_f = open(LOG, "w")


def log(msg):
    log_f.write(msg + "\n")
    log_f.flush()


# --------------------------------------------------------------------------
# 3MF reading
# --------------------------------------------------------------------------
NS = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PPATH = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path"


def read_3mf(path):
    """Return {object id: (name, [(component name, V, T), ...])} in object frames."""
    z = zipfile.ZipFile(path)
    root = ET.fromstring(z.read("3D/3dmodel.model"))
    cfg = ET.fromstring(z.read("Metadata/model_settings.config"))
    names, pnames = {}, {}
    for o in cfg.iter("object"):
        for m in o.findall("metadata"):
            if m.get("key") == "name":
                names[o.get("id")] = m.get("value")
        for p in o.iter("part"):
            for m in p.findall("metadata"):
                if m.get("key") == "name":
                    pnames[p.get("id")] = m.get("value")
    files = {}
    out = {}
    for o in root.iter(NS + "object"):
        comps = []
        for c in o.iter(NS + "component"):
            fp = c.get(PPATH).lstrip("/")
            if fp not in files:
                r = ET.fromstring(z.read(fp))
                files[fp] = {x.get("id"): x for x in r.iter(NS + "object")}
            src = files[fp][c.get("objectid")]
            V = np.array([[float(v.get(a)) for a in "xyz"] for v in src.iter(NS + "vertex")])
            T = np.array([[int(t.get(a)) for a in ("v1", "v2", "v3")] for t in src.iter(NS + "triangle")])
            tr = [float(x) for x in c.get("transform").split()]
            M = np.array(tr[:9]).reshape(3, 3)  # row-vector convention
            V = V @ M + np.array(tr[9:])
            comps.append((pnames.get(c.get("objectid")), V, T))
        out[o.get("id")] = (names.get(o.get("id")), comps)
    return out


def merged(comps):
    Vs, Ts, n = [], [], 0
    for _, V, T in comps:
        Vs.append(V)
        Ts.append(T + n)
        n += len(V)
    return np.vstack(Vs), np.vstack(Ts)


def to_mesh(V, T):
    return Mesh.Mesh([[tuple(V[i]) for i in tri] for tri in T])


def to_solid(V, T):
    sh = Part.Shape()
    sh.makeShapeFromMesh(to_mesh(V, T).Topology, 0.05)
    s = Part.makeSolid(sh)
    try:
        s = s.removeSplitter()
    except Exception:
        pass
    return s


# --------------------------------------------------------------------------
# Coordinates
# World frame = Frame-Top's own mesh frame: x width, y up, z towards the front.
# FreeCAD frame: X = x, Y = -z (front of machine faces -Y, FreeCAD "Front"),
# Z = y (up). Every part keeps its 3MF object frame and gets a Placement.
# --------------------------------------------------------------------------
R_UP = Rotation(Vector(1, 0, 0), 90)


def place(t, xoff=0.0):
    return Placement(Vector(), R_UP) * Placement(Vector(t[0] + xoff, t[1], t[2]), Rotation())


# Assembly translations (world, y up), derived from mating features:
#   Backplane:     M4 holes y 94/109 <-> Frame-Top inserts y 34/49; channel floor <-> tongue end face
#   Frame-Bottom:  M4 inserts y +-11.75 <-> backplane holes y -117.5/-141; tongue in the channel;
#                  BF12 hole pattern centre in line with the BK12 pattern in Frame-Top
#   Motor mount:   3 bolt holes <-> Frame-Top inserts (+-20.27, 22.5), (0.86, -46.5)
#   Display mount: screw hole <-> Frame-Top front insert (0.43, 12.76); seated on the chamfer
#   Sled:          clamp holes around the Lee posts (Frame-Top post holes at x +-11.02, z 39.5)
#   Driver housing: countersunk holes <-> backplane M4 holes at y 34, access holes <-> M4 screws at y 49; plate on the backplane back face
#   E-stop housing: its open 56.2 mm sleeve slides over the motor and sits on the motor mount top (y 91);
#                   E-stop face to the front, cable duct towards the driver housing
SLED_Y = -120.0  # sled height is arbitrary (mid stroke)
PARTS = {
    # id: (expected name, label, colour, translation)
    "33": ("Top", "Frame-Top", (0.20, 0.45, 0.85), (0, 0, 0)),
    "29": ("Frame - Backplane 36v", "Backplane (270 mm)", (0.30, 0.30, 0.32), (0, -60, -19)),
    "6": ("Base", "Frame-Bottom", (0.15, 0.65, 0.35), (0, -189.25, -9)),
    "16": ("Motormount", "Motor mount", (0.60, 0.35, 0.80), (0, 75, -15)),
    "18": ("Controlpanelmount", "Display mount", (0.10, 0.75, 0.80), (0.01, 35.43, 54.0)),
    "4": ("Top", "Sled top", (0.95, 0.80, 0.15), (0.28, SLED_Y, 30.6)),
    "2": ("Bottom", "Sled bottom", (0.85, 0.60, 0.10), (0.28, SLED_Y - 21.65 - 3.75, 35.6)),
    "31": ("Driverhousing 36v", "Driver housing", (0.55, 0.40, 0.25), (0, -18.5, -87)),
    "20": ("Driverhousinglid 36v", "Driver housing lid", (0.75, 0.60, 0.45), (0, -17.2, -88)),
    "14": ("AutoLee-EStopHousing", "E-stop housing", (0.85, 0.15, 0.15), (0.13, 163.5, -31.81)),
}
# Not attached to the press in the model: shown beside it, position arbitrary.
LOOSE = {
    "35": ("36v PSU Enclosure", "PSU enclosure (position not defined)", (0.45, 0.50, 0.55), (-190, 20, 140)),
    "37": ("36v PSU Enclosure Lid", "PSU enclosure lid (position not defined)", (0.62, 0.66, 0.70), (-190, 160, 140)),
}
# Parts that ride up with the Frame-Top arm in the 300 mm build
MOVES_WITH_ARM = {"16", "18", "14"}

AXIS_X, AXIS_Z = 0.13, -11.81  # ball screw axis (BK12/BF12 pattern, motor bore)

# --------------------------------------------------------------------------
# Document helpers
# --------------------------------------------------------------------------
docs = {k: App.newDocument("AutoLee_" + k) for k in OUT}


def group(name, parent=None, doc=None):
    """Top-level group in `doc`, or a subgroup of `parent` (in the parent's document)."""
    doc = parent.Document if parent else doc
    g = doc.addObject("App::DocumentObjectGroup", name.replace(" ", "_")[:40])
    g.Label = name
    if parent:
        parent.addObject(g)
    return g


def style(obj, color, transparency=0, visible=True):
    vo = obj.ViewObject
    if vo is None:
        return
    vo.ShapeColor = tuple(float(c) for c in color)
    vo.Transparency = transparency
    if hasattr(vo, "Lighting"):
        try:
            vo.Lighting = "Two side"
        except Exception:
            pass
    vo.Visibility = visible


def add_mesh(label, V, T, color, plc, grp, transparency=0, visible=True):
    o = grp.Document.addObject("Mesh::Feature", "M")
    o.Mesh = to_mesh(V, T)
    o.Label = label
    o.Placement = plc
    grp.addObject(o)
    style(o, color, transparency, visible)
    return o


def add_shape(label, shape, color, plc, grp, transparency=0, visible=True):
    o = grp.Document.addObject("Part::Feature", "S")
    own = shape.Placement  # e.g. the +Δ move of the arm; the feature Placement would override it
    shape = shape.copy()
    shape.Placement = Placement()
    o.Shape = shape
    o.Label = label
    o.Placement = plc.multiply(own)
    grp.addObject(o)
    style(o, color, transparency, visible)
    return o


def note(label, text_lines, pos_world, xoff, grp, color=(0.0, 0.0, 0.0)):
    a = grp.Document.addObject("App::Annotation", "Note")
    a.Label = label
    a.LabelText = text_lines
    p = place(pos_world, xoff)
    a.Position = p.Base
    grp.addObject(a)
    vo = a.ViewObject
    if vo is not None:
        vo.FontSize = 14
        vo.TextColor = tuple(float(c) for c in color)
    return a


def box(x0, x1, y0, y1, z0, z1):
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, Vector(x0, y0, z0))


def cyl_y(r, y0, y1, x=AXIS_X, z=AXIS_Z):
    return Part.makeCylinder(r, y1 - y0, Vector(x, y0, z), Vector(0, 1, 0))


# --------------------------------------------------------------------------
# Hardware (approximate, world y-up coordinates)
# --------------------------------------------------------------------------
STEEL = (0.75, 0.75, 0.78)
DARK = (0.25, 0.25, 0.28)
ALU = (0.62, 0.64, 0.68)
COUPLER = (0.90, 0.45, 0.20)


def support_block(y0, y1, b1):
    """BK12 / BF12 housing (Sorotec BK12, THK BF12 tables): B 60, H 43, h 25 (axis to base face),
    H1 32.5 (wide part), B1 narrow part width. The base face points to the front (+z)."""
    base = AXIS_Z + 25.0
    return box(-30, 30, y0, y1, base - 32.5, base).fuse(
        box(-b1 / 2, b1 / 2, y0, y1, AXIS_Z - 18.0, base - 32.5))


# Ball screw end machining from docs/mechanical/img/SFU1605 ball screw 300mm.jpg:
#   BK end: d10 x 15 motor end, then d12 x 39 (M12x1 x 14 at its outer end); BF end: d10 x 11,
#   circlip groove 8 from the shoulder. Thread length = L - 15 - 39 - 11 = L - 65.
# BK12 (Sorotec datasheet): housing L2 25 along the axis, overall L 41: 11 on the lock-nut side
#   (BL, nut N 7, square WS 19) and 5 on the other (L1); the screw shoulder bears on the L1 side.
BK_CEILING = 38.8  # Frame-Top pocket ceiling (BK12 top face), measured from the mesh
BF_FLOOR = -187.5  # Frame-Bottom pocket floor (BF12 bottom face)


def hardware(dy, screw_len):
    """Return [(label, shape, colour)]; dy = how far the BK12 end has risen (0 or Δ)."""
    top = BK_CEILING + dy  # BK12 housing top face
    shoulder = top - 25.0 - 5.0  # thread end, BK side
    thread = screw_len - 65.0
    bf_shoulder = shoulder - thread
    motor_face = 91.0 + dy  # top of the motor mount
    items = [
        (f"BK12 fixed support (housing L 25)", support_block(top - 25.0, top, 34.0), ALU),
        ("BK12 lock nut M12x1 (WS 19, approx.)",
         box(AXIS_X - 9.5, AXIS_X + 9.5, top + 4.0, top + 11.0, AXIS_Z - 9.5, AXIS_Z + 9.5), DARK),
        ("BK12 collar (L1 5, approx. d20)", cyl_y(10, shoulder, top - 25.0), ALU),
        ("BF12 floating support (housing L 20)", support_block(BF_FLOOR, BF_FLOOR + 20.0, 35.0), ALU),
        ("Ball screw: BF end d10 x 11", cyl_y(5, bf_shoulder - 11.0, bf_shoulder), STEEL),
        (f"Ball screw: thread d16 x {thread:g} ({screw_len:g} mm kit)", cyl_y(8, bf_shoulder, shoulder), STEEL),
        ("Ball screw: BK journal d12 x 39 (M12x1 x 14 at top)", cyl_y(6, shoulder, shoulder + 39.0), STEEL),
        ("Ball screw: motor end d10 x 15", cyl_y(5, shoulder + 39.0, shoulder + 54.0), STEEL),
        ("Coupler 8-10 mm (approx.)", cyl_y(12.5, shoulder + 44.0, shoulder + 69.0), COUPLER),
        ("NEMA 23 motor 57x57x82 (approx.)",
         box(AXIS_X - 28.5, AXIS_X + 28.5, motor_face, motor_face + 82, AXIS_Z - 28.5, AXIS_Z + 28.5), DARK),
        ("Motor shaft d8", cyl_y(4, motor_face - 21, motor_face), STEEL),
        ("Ball nut flange d48 x 10", cyl_y(24, SLED_Y + 21.65, SLED_Y + 31.65), STEEL),
        ("Ball nut body d28 (42 overall)", cyl_y(14, SLED_Y + 21.65 - 32.0, SLED_Y + 21.65), STEEL),
        ("Ball nut bracket (approx.)",
         box(-26, 26, SLED_Y - 21.65, SLED_Y + 21.65, AXIS_Z - 19.4, 7.6), ALU),
    ]
    if dy:
        items.append((f"Extra {screw_len - 250:g} mm of thread (vs 250 mm kit)",
                      cyl_y(8.3, shoulder - (screw_len - 250.0), shoulder), (1.0, 0.15, 0.15)))
    for sx in (-11.02, 11.02):
        items.append((f"Lee APP guide post x{sx:+.0f} (approx.)", cyl_y(6, -215, -59, x=sx, z=39.5), STEEL))
    return items


# --------------------------------------------------------------------------
# Electronics in the driver housing (approximate). Unlike the hardware above, these are in the
# FreeCAD frame (X right, Y towards the back, Z up), which is also the build manual's frame.
#   Driver:  4 M3 inserts at X +-25, Z -18.5 / -60.5
#   Buck A:  2 M3 inserts at (14.93, 21) and (-15.07, 5): 30 x 16 mm apart, like the boards' holes.
#            The 3MF housing has the first one at (14.07, 20.5), only 29.14 x 15.5 mm apart
#   Buck B:  Buck A's layout moved up BUCK_B_UP_MM, clear of Buck A and of the backplane-screw
#            access holes; the 3MF housing has no bosses for it (docs/open-questions.md)
#   Fan:     inside, on the housing floor over its grille (32 mm hole pattern around X -10, Y 93.5);
#            its outer faces meet the lid's inner side and front walls
#   Lid:     2 x M3x10 through the lid's side holes into the housing's side blocks at Y 66.8, Z -71
# --------------------------------------------------------------------------
BUCK_B_UP_MM = 21.75  # keeps Buck B's left boss clear of the backplane-screw access hole
BUCK_A_INSERTS = ((14.93, 21.0), (-15.07, 5.0))  # (X, Z) of Buck A's bosses; the second is the 3MF housing's own
BUCK_A_OLD_INSERT = (14.07, 20.5)  # the 3MF housing's other boss, measured from the mesh; BUCK_A_INSERTS[0] replaces it
BOSS_R_MM, INSERT_R_MM = 4.0, 2.15  # Buck A's boss and blind insert hole, both 5 mm tall on the back plate
PLATE_Y_MM = 63.5  # inner face of the housing's back plate
PCB = (0.10, 0.45, 0.20)
FAN = (0.15, 0.15, 0.17)


def cyl(axis, centre, r, a0, a1):
    """Cylinder along X, Y or Z from a0 to a1 through `centre` (its own axis coordinate is ignored)."""
    i = "xyz".index(axis)
    base = list(centre)
    base[i] = a0
    return Part.makeCylinder(r, a1 - a0, Vector(*base), Vector(*[1.0 if k == i else 0.0 for k in range(3)]))


def buck(dz):
    """LM2596 module on 5 mm bosses, components towards the lid; dz = height above Buck A."""
    return box(-22, 21, 68.5, 70.1, 2.25 + dz, 23.25 + dz).fuse([
        box(-6, 6, 70.1, 77, 6.5 + dz, 18.5 + dz), box(-21, -14, 70.1, 74, 4 + dz, 9 + dz),
        cyl("y", (12, 0, 8 + dz), 4, 70.1, 80), cyl("y", (-15, 0, 17 + dz), 4, 70.1, 80)])


def buck_b():
    """Buck B: Buck A's module on the upper two bosses, turned half round, so that its IN pads are at Buck A's OUT end."""
    (x0, z0), (x1, z1) = BUCK_A_INSERTS
    board = buck(BUCK_B_UP_MM)
    board.rotate(Vector((x0 + x1) / 2, 0, (z0 + z1) / 2 + BUCK_B_UP_MM), Vector(0, 1, 0), 180)
    return board


def lid_screw(side):
    """M3x10, head outside the lid wall at X = side * 31.2."""
    face = 31.2 * side
    return cyl("x", (0, 66.8, -71), 1.5, min(face, face - 10 * side), max(face, face - 10 * side)).fuse(
        cyl("x", (0, 66.8, -71), 2.75, min(face, face + 3 * side), max(face, face + 3 * side)))


def housing_buck_b(housing):
    """DriverHousing 36v (world frame, placed) with Buck A's boss at BUCK_A_OLD_INSERT moved to
    BUCK_A_INSERTS[0], plus Buck A's two bosses copied BUCK_B_UP_MM higher for Buck B.
    Buck B's bosses clear Buck A, the lettering and the four access holes for the backplane screws."""
    def post(x, z, r):
        return Part.makeCylinder(r, 5.0, Vector(x, z, -PLATE_Y_MM - 5.0), Vector(0, 0, 1))  # world: y = Z, z = -Y

    posts = [BUCK_A_INSERTS[0]] + [(x, z + BUCK_B_UP_MM) for x, z in BUCK_A_INSERTS]
    out = housing.cut(post(*BUCK_A_OLD_INSERT, BOSS_R_MM + 0.05))
    out = out.fuse([post(x, z, BOSS_R_MM) for x, z in posts]).cut([post(x, z, INSERT_R_MM) for x, z in posts])
    try:
        out = out.removeSplitter()
    except Exception:
        pass
    return out


def electronics():
    """Return [(label, shape, colour)] in the FreeCAD frame."""
    return [
        ("TMC5160T Plus driver (approx.)", box(-29, 29, 68.5, 70.1, -64.5, -14.5).fuse([
            box(-20, 20, 70.1, 88, -58.5, -20.5), box(22, 28.5, 70.1, 81, -62, -17)]), PCB),
        ("Buck A LM2596HVS 36-24 V (approx.)", buck(0.0), PCB),
        ("Buck B LM2596S 24-5 V (approx.)", buck_b(), PCB),
        ("Fan 40x40x20 inside, on the floor (approx.)", box(-30, 10, 73.5, 113.5, -94.5, -74.5).fuse([
            cyl("z", (-10, 93.5, 0), 18, -74.5, -74.4), cyl("z", (-10, 93.5, 0), 7, -74.4, -74.2)]), FAN),
        ("Lid screw M3x10, right", lid_screw(1), STEEL),
        ("Lid screw M3x10, left", lid_screw(-1), STEEL),
    ]


# --------------------------------------------------------------------------
# Frame-Top v2: the seven operations from docs/mechanical/ballscrew-300mm.md
# (Frame-Top mesh frame = world frame)
# --------------------------------------------------------------------------
def frame_top_v2(ft_solid, d):
    big = 200
    lower = ft_solid.common(box(-big, big, -big, -15, -big, big))
    upper = ft_solid.common(box(-big, big, -15, big, -big, big))
    back_strip = upper.common(box(-big, big, -big, big, -big, -32))  # step 2: stays
    arm = upper.cut(box(-big, big, -big, big, -big, -32))  # step 3: moves +Δ
    arm.translate(Vector(0, d, 0))
    filler = box(-32.27, 32.27, -15, -15 + d, 26.5, 50.5)  # step 4
    column = box(-32.27, 32.27, 59, 59 + d, -60.5, -32)  # step 5
    # step 7: cable channel: drop at the back face over the backplane notch,
    # plus the top groove continued from the raised arm to the back
    channel = box(-12.3, -4.3, 59 - 0.01, 59 + d + 0.01, -60.51, -50.5).fuse(
        box(-12.3, -4.3, 53.75 + d, 59 + d + 0.01, -60.51, -32 + 0.01))
    # step 6: third motor-mount insert hole in the new top face
    insert = Part.makeCylinder(2.75, 13.01, Vector(0.86, 59 + d - 13, -46.5), Vector(0, 1, 0))
    column = column.cut(channel).cut(insert)
    fused = lower.fuse([back_strip, arm, filler, column]).cut(channel).cut(insert)
    try:
        fused = fused.removeSplitter()
    except Exception:
        pass
    return dict(lower=lower, back_strip=back_strip, arm=arm, filler=filler, column=column, fused=fused)


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------
def main():
    data = read_3mf(SRC)
    for oid, (expect, *_rest) in list(PARTS.items()) + list(LOOSE.items()):
        name = data[oid][0]
        assert name == expect, f"object {oid}: expected {expect!r}, found {name!r}"
    log(f"Read {SRC}; Δ = {DELTA} mm")

    g_stock = group("A. Stock build - 250 mm screw", doc=docs["stock"])
    g_v2 = group("B. 300 mm screw build - Frame-Top v2 (changes highlighted)", doc=docs["v2"])
    g_loose = group("C. Separate boxes (position not defined by the model)", doc=docs["boxes"])
    g_notes_stock = group("D. Notes", doc=docs["stock"])
    g_notes_v2 = group("D. Notes", doc=docs["v2"])
    g_notes_ft = group("D. Notes", doc=docs["ft_v2"])

    for g, xoff, dy in ((g_stock, 0.0, 0.0), (g_v2, V2_OFFSET, DELTA)):
        pre = "A: " if dy == 0 else "B: "
        g_print = group(pre[0] + ". Printed parts", g)
        g_hw = group(("A" if dy == 0 else "B") + ". Hardware (approx.)", g)
        for oid, (_, label, color, t) in PARTS.items():
            if oid in ("33", "31") and dy:
                continue  # replaced by Frame-Top v2 and the housing with Buck B bosses below
            comps = data[oid][1]
            tt = (t[0], t[1] + (dy if oid in MOVES_WITH_ARM else 0), t[2])
            suffix = f"  [raised {DELTA:g} mm]" if (dy and oid in MOVES_WITH_ARM) else ""
            if oid == "29":  # backplane: body and red lettering separately
                body = [c for c in comps if c[0].endswith("SOLID-2")]
                letters = [c for c in comps if not c[0].endswith("SOLID-2")]
                add_mesh(pre + label + suffix, *merged(body), color, place(tt, xoff), g_print)
                add_mesh(pre + "Backplane lettering", *merged(letters), (0.87, 0.26, 0.26), place(tt, xoff), g_print)
            else:
                add_mesh(pre + label + suffix, *merged(comps), color, place(tt, xoff), g_print)
        for label, shp, color in hardware(dy, 300.0 if dy else 250.0):
            hl = pre + label
            if dy and ("BK12" in label or "Coupler" in label or "motor" in label.lower()
                       or "journal" in label):
                hl += f"  [raised {DELTA:g} mm]"
            add_shape(hl, shp, color, place((0, 0, 0), xoff), g_hw)
        g_el = group(pre[0] + ". Electronics in the driver housing (approx.)", g)
        for label, shp, color in electronics():
            add_shape(pre + label, shp, color, Placement(Vector(xoff, 0, 0), Rotation()), g_el)

    # Axial stack check: the BF12 bearing (6000ZZ, 8 wide, between the BF shoulder and the circlip)
    # must stay inside the 20 mm BF12 housing; the BF side floats, so this is the real limit on Δ.
    for name, dy, L in (("stock", 0.0, 250.0), ("300 mm", DELTA, 300.0)):
        shoulder = BK_CEILING + dy - 30.0
        bf_sh = shoulder - (L - 65.0)
        log(f"  {name}: BF bearing {bf_sh - 8:.1f}..{bf_sh:.1f}, BF12 housing {BF_FLOOR:.1f}..{BF_FLOOR + 20:.1f}, "
            f"margin bottom {bf_sh - 8 - BF_FLOOR:.1f} / top {BF_FLOOR + 20 - bf_sh:.1f} mm")
    lo = BF_FLOOR + 8 - (BK_CEILING - 30.0 - 235.0)
    hi = BF_FLOOR + 20 - (BK_CEILING - 30.0 - 235.0)
    log(f"  Δ range that keeps the BF bearing inside its housing (300 mm kit): {lo:.1f} .. {hi:.1f} mm")

    # Frame-Top v2
    ft_V, ft_T = merged(data["33"][1])
    log("Converting Frame-Top mesh to a solid ...")
    ft_solid = to_solid(ft_V, ft_T)
    log(f"  stock Frame-Top solid: valid={ft_solid.isValid()} volume={ft_solid.Volume:.0f} mm3")
    v2 = frame_top_v2(ft_solid, DELTA)
    g_ft = group("B. Frame-Top v2 (the only new print)", g_v2)
    p0 = place((0, 0, 0), V2_OFFSET)
    BLUE = PARTS["33"][2]
    add_shape("FT v2: post clamp + front column, unchanged", v2["lower"], BLUE, p0, g_ft)
    add_shape("FT v2: back strip (tongue + 4x M4 to backplane), unchanged", v2["back_strip"], BLUE, p0, g_ft)
    add_shape(f"FT v2: arm with BK12 pocket, MOVED UP {DELTA:g} mm", v2["arm"], (1.0, 0.55, 0.0), p0, g_ft)
    add_shape(f"FT v2: NEW filler block (front column, {DELTA:g} mm)", v2["filler"], (1.0, 0.1, 0.1), p0, g_ft)
    add_shape(f"FT v2: NEW back column over backplane top ({DELTA:g} mm)", v2["column"], (1.0, 0.1, 0.1), p0, g_ft)
    # The printable part has its own document, so it never overlaps the coloured pieces of the
    # 300 mm build (which show the same geometry split by what changed).
    g_print_part = group("E. Frame-Top v2 - printable part (export this one)", doc=docs["ft_v2"])
    add_shape(f"Frame-Top v2 (delta {DELTA:g} mm) - single printable solid", v2["fused"], BLUE,
              place((0, 0, 0), PRINT_PART_OFFSET), g_print_part)
    log(f"  Frame-Top v2 fused: valid={v2['fused'].isValid()} volume={v2['fused'].Volume:.0f} mm3")
    bb = v2["fused"].BoundBox
    log(f"  Frame-Top v2 size: {bb.XLength:.1f} x {bb.YLength:.1f} x {bb.ZLength:.1f} (x, y up, z)")

    # Driver housing with Buck B bosses: its own document, like Frame-Top v2
    log("Converting driver housing mesh to a solid ...")
    housing = to_solid(*merged(data["31"][1]))
    housing.translate(Vector(*PARTS["31"][3]))
    dh_b = housing_buck_b(housing)
    g_dh = group("F. Driver housing with Buck B bosses - printable part (export this one)", doc=docs["dh_b"])
    add_shape("Driver housing 36v + Buck B bosses - single printable solid", dh_b, PARTS["31"][2],
              place((0, 0, 0)), g_dh)
    # In the 300 mm build it is a mesh, like the other printed parts there (g_print is still that build's group):
    # as a solid it makes FreeCAD freeze at random while it opens the assembly.
    dh_mesh = MeshPart.meshFromShape(Shape=dh_b, LinearDeflection=0.03, AngularDeflection=0.2, Relative=False)
    pts, tris = dh_mesh.Topology
    add_mesh("B: Driver housing with Buck B bosses", np.array([tuple(q) for q in pts]), np.array(tris), PARTS["31"][2],
             place((0, 0, 0), V2_OFFSET), g_print)
    log(f"  driver housing: valid={housing.isValid()} volume={housing.Volume:.0f} mm3; "
        f"with Buck B bosses: valid={dh_b.isValid()} volume={dh_b.Volume:.0f} mm3 "
        f"(+{dh_b.Volume - housing.Volume:.0f})")

    for oid, (_, label, color, t) in LOOSE.items():
        add_mesh(label, *merged(data[oid][1]), color, place(t), g_loose)

    # Notes (world y-up coordinates). Text is screen-sized, so titles and footers are
    # staggered in height to keep neighbouring labels from overlapping.
    note("Title A", ["A. STOCK, 250 mm screw"], (-30, 250, 0), 0, g_notes_stock)
    note("Title B", [f"B. 300 mm screw, Frame-Top v2 (delta {DELTA:g} mm)"], (-30, 285, 0), V2_OFFSET, g_notes_v2)
    note("Title E", ["E. Frame-Top v2, printable solid"], (-30, 320, 0), PRINT_PART_OFFSET, g_notes_ft)
    note("Footer A", ["Backplane top = Frame-Top top (+59)"], (-30, -245, 0), 0, g_notes_stock)
    note("Footer B", [f"Red = new material, orange = raised {DELTA:g} mm,", "backplane and Frame-Bottom unchanged"],
         (-30, -280, 0), V2_OFFSET, g_notes_v2, (0.8, 0, 0))

    for key, d in docs.items():
        d.recompute()
        path = os.path.join(OUT_DIR, OUT[key])
        d.saveAs(path)
        log(f"Saved {path}")

    if os.environ.get("AUTOLEE_CHECKS", "1") != "1":
        return
    # Checks: overlap between mating parts (should be ~0) in the stock build. Slow (~15 min).
    log("Interference check, stock build (common volume, mm3):")
    solids = {}
    for oid in ("33", "29", "6", "16", "18"):
        V, T = merged(data[oid][1])
        s = to_solid(V, T) if oid != "33" else ft_solid.copy()
        s.translate(Vector(*PARTS[oid][3]))
        solids[oid] = s
    for a, b in (("33", "29"), ("6", "29"), ("16", "33"), ("18", "33"), ("16", "29")):
        v = solids[a].common(solids[b]).Volume
        dist = solids[a].distToShape(solids[b])[0]
        log(f"  {PARTS[a][1]} / {PARTS[b][1]}: overlap {v:.2f}, gap {dist:.2f}")
    bp = solids["29"].BoundBox
    log(f"  backplane top y = {bp.YMax:.2f}; Frame-Top top y = {ft_solid.BoundBox.YMax:.2f}")

    # Placed parts and electronics, FreeCAD frame (stock build): overlap should be ~0
    log("Interference check, driver housing and E-stop housing (common volume, mm3):")
    placed = {}
    for oid in ("31", "20", "16", "14"):
        s = to_solid(*merged(data[oid][1]))
        s.Placement = place(PARTS[oid][3])
        placed[PARTS[oid][1]] = s
    motor = next(shp for label, shp, _ in hardware(0.0, 250.0) if label.startswith("NEMA 23")).copy()
    motor.Placement = place((0, 0, 0))
    placed["NEMA 23 motor (approx.)"] = motor
    placed.update({label: shp for label, shp, _ in electronics()})
    placed["Driver housing + Buck B bosses"] = dh_b.copy()
    placed["Driver housing + Buck B bosses"].Placement = place((0, 0, 0))
    for a, b in (("E-stop housing", "Motor mount"), ("E-stop housing", "NEMA 23 motor (approx.)"),
                 ("Fan 40x40x20 inside, on the floor (approx.)", "Driver housing"),
                 ("Fan 40x40x20 inside, on the floor (approx.)", "Driver housing lid"),
                 ("Buck B LM2596S 24-5 V (approx.)", "Driver housing"),
                 ("Buck B LM2596S 24-5 V (approx.)", "Driver housing lid"),
                 ("Buck B LM2596S 24-5 V (approx.)", "Buck A LM2596HVS 36-24 V (approx.)"),
                 ("Buck B LM2596S 24-5 V (approx.)", "Driver housing + Buck B bosses")):
        sa, sb = placed[a], placed[b]
        log(f"  {a} / {b}: overlap {sa.common(sb).Volume:.2f}, gap {sa.distToShape(sb)[0]:.2f}")

    # v2 checks
    log("Interference check, 300 mm build (new pieces only):")
    mm2 = solids["16"].copy()
    mm2.translate(Vector(0, DELTA, 0))
    for name in ("column", "filler", "arm"):
        piece = v2[name]
        log(f"  {name} / backplane: overlap {piece.common(solids['29']).Volume:.2f}, "
            f"gap {piece.distToShape(solids['29'])[0]:.2f}")
        log(f"  {name} / raised motor mount: overlap {piece.common(mm2).Volume:.2f}, "
            f"gap {piece.distToShape(mm2)[0]:.2f}")


try:
    main()
except Exception:
    import traceback
    log("ERROR\n" + traceback.format_exc())
finally:
    log_f.close()
    os._exit(0)
