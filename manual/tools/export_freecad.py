"""Export assembled geometry to JSON for the interactive manual (runs inside FreeCAD's Python).

Every visible solid or mesh in the input documents becomes one record, in FreeCAD world
coordinates (Z up, millimetres), with its global placement applied:

    {"doc": key, "name": obj.Name, "label": obj.Label, "verts": [[x, y, z], ...],
     "tris": [[i, j, k], ...], "lines": [[[x, y, z], ...], ...] | absent}

"lines" holds the CAD edges of B-rep shapes (cylinder seams removed). Meshes carry no
lines; build_model.py derives their feature edges from the dihedral angle.

Configuration (environment variables, no hard-coded paths):
    MANUAL_INPUTS  semicolon-separated "key=path" pairs; .FCStd is opened, .step/.stp/.iges/.igs
                   is imported, .stl/.3mf/.obj is read as a mesh
    MANUAL_OUT     output JSON path
    MANUAL_DEFLECTION_MM   tessellation deflection, default 0.08

Run headless, e.g. with the flatpak build:
    flatpak run --filesystem=<out dir> --filesystem=<repo>:ro \
        --env=MANUAL_INPUTS="stock=/repo/model/a.FCStd" --env=MANUAL_OUT=/out/fc.json \
        --command=FreeCADCmd org.freecad.FreeCAD export_freecad.py
"""
import json
import os

import FreeCAD as App
import Mesh
import Part

DEFLECTION_MM = float(os.environ.get("MANUAL_DEFLECTION_MM", "0.08"))
EDGE_DEFLECTION_MM = 0.05


def round3(v) -> list:
    return [round(v.x, 3), round(v.y, 3), round(v.z, 3)]


def is_visible(obj) -> bool:
    vis = getattr(obj, "Visibility", True)
    return bool(vis)


def mesh_record(obj) -> dict:
    """Mesh points are already in the object's placement; add any parent containers' placement."""
    extra = obj.getGlobalPlacement().multiply(obj.Placement.inverse())
    verts = [round3(extra.multVec(App.Vector(p.x, p.y, p.z))) for p in obj.Mesh.Points]
    tris = [list(f.PointIndices) for f in obj.Mesh.Facets]
    return {"verts": verts, "tris": tris}


def shape_record(obj) -> dict | None:
    sh = Part.getShape(obj)  # global placement applied, links resolved
    if sh.isNull() or not sh.Solids:
        return None
    v, f = sh.tessellate(DEFLECTION_MM)
    seams = set()
    for face in sh.Faces:
        for e in face.Edges:
            try:
                if e.isSeam(face):
                    seams.add(e.hashCode())
            except Exception:
                pass
    lines = []
    for e in sh.Edges:
        if e.hashCode() in seams:
            continue
        try:
            pts = e.discretize(Deflection=EDGE_DEFLECTION_MM)
        except Exception:
            continue
        lines.append([round3(p) for p in pts])
    return {"verts": [round3(p) for p in v], "tris": [list(t) for t in f], "lines": lines}


def open_input(key: str, path: str):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".fcstd":
        return App.openDocument(path)
    doc = App.newDocument("manual_" + key)
    if ext in (".step", ".stp", ".iges", ".igs"):
        import Import
        Import.insert(path, doc.Name)
    elif ext in (".stl", ".3mf", ".obj", ".ply"):
        Mesh.insert(path, doc.Name)
    else:
        raise SystemExit(f"unsupported input: {path}")
    doc.recompute()
    return doc


def main() -> None:
    inputs = [p.split("=", 1) for p in os.environ["MANUAL_INPUTS"].split(";") if p.strip()]
    out = []
    for key, path in inputs:
        doc = open_input(key.strip(), path.strip())
        for obj in doc.Objects:
            if not is_visible(obj):
                continue
            rec = None
            if obj.TypeId == "Mesh::Feature":
                rec = mesh_record(obj)
            elif obj.TypeId.startswith("Part::") or obj.TypeId.startswith("PartDesign::Body"):
                rec = shape_record(obj)
            if not rec or not rec["tris"]:
                continue
            rec.update({"doc": key.strip(), "name": obj.Name, "label": obj.Label, "type": obj.TypeId})
            out.append(rec)
        App.closeDocument(doc.Name)
    with open(os.environ["MANUAL_OUT"], "w") as f:
        json.dump(out, f)
    print(f"exported {len(out)} objects")


main()
