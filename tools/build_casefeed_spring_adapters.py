"""Build the two adapters for a spring tube between the Dillon case feeder and the drop block.

Writes AutoLee-CaseFeeder-SpringAdapters.FCStd and .3mf to model/freecad/. Both parts lie as printed, no supports.

Spring tube: 1.4 mm wire, 15 mm outside, 12.2 mm inside. Thinner wire stretches and sags more when full of cases.
Cases must never meet an edge on the way down, so each part is narrower than the next one below it: the top adapter ends
at 11.8 mm, the spring is 12.2 mm, the bottom adapter 12.6 mm and the drop block's funnel 14.7 mm. A cable tie in each
groove squeezes the slotted end onto the spring or the tube.

- Top adapter: printed upside down. The Dillon tube (18 mm outside) goes in one end, the spring in the other.
- Bottom adapter: printed as used. It stands in the drop block's 18.3 mm socket; its cone rests on the socket's chamfer.

Run (no window is shown):
  flatpak run --env=QT_QPA_PLATFORM=offscreen \
      --env=AUTOLEE_REPO=$PWD org.freecad.FreeCAD tools/build_casefeed_spring_adapters.py
"""
import math
import os
import sys
import traceback

import FreeCAD as App
import MeshPart
import Part
from FreeCAD import Vector

OUT = os.path.join(os.environ.get("AUTOLEE_REPO", os.getcwd()), "model", "freecad", "AutoLee-CaseFeeder-SpringAdapters")
SPRING_OD, WIRE, SPRING_FIT, SPRING_DEPTH = 15.0, 1.4, 0.4, 25.0   # measure your spring and change the first two
SPRING_ID = SPRING_OD - 2 * WIRE
TUBE_OD, TUBE_FIT, TUBE_DEPTH = 18.0, 0.3, 25.0
THROAT, EXIT = SPRING_ID - 0.4, SPRING_ID + 0.4
FUNNEL_TOP, FUNNEL_ANGLE = 14.7, 8.0
assert THROAT >= 11.0, "spring too narrow for 9 mm cases"
assert SPRING_OD <= 15.2, "spring too wide: the wall inside the drop block's socket gets too thin"
GROOVE_W, GROOVE_D = 5.5, 1.0
SLOT_W, SLOT_DEPTH = 1.5, 14.0

sys.stdout = sys.stderr = sys.__stdout__  # FreeCAD sends prints to its own window otherwise


def turned(points):
    """Solid of revolution about z from (radius, z) points."""
    wire = Part.makePolygon([Vector(r, 0, z) for r, z in points + points[:1]])
    return Part.Face(wire).revolve(Vector(0, 0, 0), Vector(0, 0, 1), 360)


def slots(z):
    """Two crossed slots, so the end has four fingers."""
    bars = [Part.makeBox(40, SLOT_W, SLOT_DEPTH, Vector(-20, -SLOT_W / 2, z)), Part.makeBox(SLOT_W, 40, SLOT_DEPTH, Vector(-SLOT_W / 2, -20, z))]
    return bars[0].fuse(bars[1])


def groove(r, z):
    """Outline of a cable-tie groove from z upwards; its upper side slopes 45 degrees, so it prints without supports."""
    return [(r, z), (r - GROOVE_D, z), (r - GROOVE_D, z + GROOVE_W), (r, z + GROOVE_W + GROOVE_D)]


def top_adapter():
    tube, spring = (TUBE_OD + TUBE_FIT) / 2, (SPRING_OD + SPRING_FIT) / 2
    mouth, throat = FUNNEL_TOP / 2, THROAT / 2
    outer, collar = tube + 2.4, spring + 2.3
    z1 = TUBE_DEPTH                                                   # end of the tube's socket
    z2 = z1 + tube - mouth                                            # 45 degree step up to the funnel
    z3 = z2 + (mouth - throat) / math.tan(math.radians(FUNNEL_ANGLE))
    z4 = z3 + 2                                                       # the spring stops here
    top = z4 + SPRING_DEPTH
    outside = [(outer, 0)] + groove(outer, 4) + [(outer, z3), (collar, z3 + 2)] + groove(collar, top - 11) + [(collar, top)]
    inside = [(spring + 0.6, top), (spring, top - 0.6), (spring, z4), (throat, z4), (throat, z3), (mouth, z2), (tube, z1), (tube, 0.8), (tube + 0.8, 0)]
    return turned(outside + inside).cut(slots(0).fuse(slots(top - SLOT_DEPTH))).removeSplitter()


def bottom_adapter():
    spring, foot = (SPRING_OD + SPRING_FIT) / 2, TUBE_OD / 2
    collar, rim, ledge = spring + 2.3, 11.0, 2.0
    z1 = 23.5                                                         # the cone starts here and rests on the socket's chamfer
    z2 = z1 + rim - foot
    top = z2 + 2 + 17
    outside = [(foot, 0), (foot, z1), (rim, z2), (rim, z2 + 2), (collar, z2 + 2)] + groove(collar, top - 11) + [(collar, top)]
    inside = [(spring + 0.6, top), (spring, top - 0.6), (spring, ledge), (EXIT / 2, ledge), (EXIT / 2, 0)]
    return turned(outside + inside).cut(slots(top - SLOT_DEPTH)).removeSplitter()


def main():
    doc = App.newDocument("CaseFeeder_SpringAdapters")
    whole = None
    for name, label, shape, x in (("TopAdapter", "Top adapter: Dillon tube to spring", top_adapter(), 0), ("BottomAdapter", "Bottom adapter: spring to drop block", bottom_adapter(), 35)):
        assert shape.isValid() and len(shape.Solids) == 1, name
        obj = doc.addObject("Part::Feature", name)
        shape = shape.translated(Vector(x, 0, 0))
        obj.Label, obj.Shape = label, shape
        mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.03, AngularDeflection=0.15, Relative=False)
        assert mesh.isSolid() and not mesh.hasSelfIntersections(), name
        whole = mesh if whole is None else whole
        if whole is not mesh:
            whole.addMesh(mesh)
        b = shape.BoundBox
        print("%s %.1f x %.1f x %.1f mm, %.1f cm3" % (name, b.XLength, b.YLength, b.ZLength, shape.Volume / 1000), flush=True)
    doc.recompute()
    doc.saveAs(OUT + ".FCStd")
    whole.write(OUT + ".3mf")


try:
    main()
    code = 0
except Exception:
    traceback.print_exc()
    code = 1
os._exit(code)
