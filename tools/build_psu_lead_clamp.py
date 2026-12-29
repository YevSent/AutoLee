"""Build the clamp that holds the 36 V lead in the PSU casing's lid.

Writes AutoLee-PSU-Lead-Clamp.FCStd and .3mf to model/freecad/. The part lies as printed: plate on the bed, rib up.

The lid ("36v PSU Enclosure Lid") has two insert holes, 4.3 mm, 16.5 mm apart, on both sides of the channel in front of
the lead's slot. The channel is 8.0 mm wide and 5.05 mm deep; its middle is 0.37 mm off the middle of the holes. The rib
reaches into it and stops 1.6 mm above its floor, so the screws press on any wire thicker than that.

Run (no window is shown):
  flatpak run --env=QT_QPA_PLATFORM=offscreen \
      --env=AUTOLEE_REPO=$PWD org.freecad.FreeCAD tools/build_psu_lead_clamp.py
"""
import os
import sys
import traceback

import FreeCAD as App
import MeshPart
import Part
from FreeCAD import Vector

OUT = os.path.join(os.environ.get("AUTOLEE_REPO", os.getcwd()), "model", "freecad", "AutoLee-PSU-Lead-Clamp")
WIDTH, DEPTH, PLATE = 24.6, 9.6, 3.0
RIB_WIDTH, RIB_HEIGHT, RIB_ROUND = 6.6, 3.45, 1.5
HOLE, PITCH = 3.4, 16.5

sys.stdout = sys.stderr = sys.__stdout__  # FreeCAD sends prints to its own window otherwise


def clamp():
    plate = Part.makeBox(WIDTH, DEPTH, PLATE, Vector(-WIDTH / 2, -DEPTH / 2, 0))
    plate = plate.makeFillet(2.0, [e for e in plate.Edges if abs(e.tangentAt(e.FirstParameter).z) > 0.9])
    rib = Part.makeBox(RIB_WIDTH, DEPTH, RIB_HEIGHT + 1, Vector(-RIB_WIDTH / 2, -DEPTH / 2, PLATE - 1))
    top = PLATE + RIB_HEIGHT
    # the wires run across the rib's two short ends: round them, so they don't bite
    rib = rib.makeFillet(RIB_ROUND, [e for e in rib.Edges if abs(e.tangentAt(e.FirstParameter).x) > 0.9 and abs(e.CenterOfMass.z - top) < 1e-6])
    shape = plate.fuse(rib)
    for x in (-PITCH / 2, PITCH / 2):
        shape = shape.cut(Part.makeCylinder(HOLE / 2, PLATE + 2, Vector(x, 0, -1)))
    return shape.removeSplitter()


def main():
    shape = clamp()
    assert shape.isValid() and len(shape.Solids) == 1
    doc = App.newDocument("PSU_Lead_Clamp")
    obj = doc.addObject("Part::Feature", "PSU_Lead_Clamp")
    obj.Label, obj.Shape = "PSU lead clamp", shape
    obj.ViewObject.ShapeColor = (0.12, 0.12, 0.13)
    doc.recompute()
    doc.saveAs(OUT + ".FCStd")
    mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.03, AngularDeflection=0.2, Relative=False)
    assert mesh.isSolid() and not mesh.hasSelfIntersections()
    mesh.write(OUT + ".3mf")
    b = shape.BoundBox
    print("clamp %.2f x %.2f x %.2f mm, %.2f cm3" % (b.XLength, b.YLength, b.ZLength, shape.Volume / 1000), flush=True)


try:
    main()
    code = 0
except Exception:
    traceback.print_exc()
    code = 1
os._exit(code)
