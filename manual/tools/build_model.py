"""Build the interactive manual's line-art model from exported geometry and a parts manifest.

Usage:  python3 -I build_model.py <manifest.json> <out_dir>
        python3 -I build_model.py --holes <manifest.json> <part_id> [r_min r_max]
Writes: <out_dir>/model-meta.json and <out_dir>/model.bin (stdlib only; no numpy).
--holes lists the cylindrical holes of one part (axis, centre, radius, extent, blind or through):
use it to place a stand-in on its host's real mounting holes and to check the result.

The manifest (see references/geometry-manifest.md) lists every part the manual draws:
  - "from": records of the export JSON (export_freecad.py) matched by doc + label
  - "shapes": stand-in primitives (box, cyl, bolt) for parts the CAD does not have
  - "inserts": heat inserts generated at the blind holes found in host parts
Coordinates are millimetres in the export's world frame (FreeCAD: Z up).
"""
import gzip
import json
import math
import os
import sys
from array import array

CREASE_DEG = 30.0


# ---------------------------------------------------------------- geometry helpers
def tri_normals(V: list, T: list) -> list:
    out = []
    for a, b, c in T:
        A, B, C = V[a], V[b], V[c]
        u = [B[i] - A[i] for i in range(3)]
        w = [C[i] - A[i] for i in range(3)]
        n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]]
        ln = math.sqrt(sum(x * x for x in n)) or 1.0
        out.append([x / ln for x in n])
    return out


def crease_segments(V: list, T: list, angle_deg: float = CREASE_DEG) -> list:
    """Feature edges of a mesh: dihedral angle above the threshold, plus open boundaries."""
    cos_t = math.cos(math.radians(angle_deg))
    normals = tri_normals(V, T)
    edges: dict = {}
    for t, (a, b, c) in enumerate(T):
        for p, q in ((a, b), (b, c), (c, a)):
            edges.setdefault((p, q) if p < q else (q, p), []).append(t)
    segs = []
    for (p, q), ts in edges.items():
        if len(ts) == 2 and sum(normals[ts[0]][i] * normals[ts[1]][i] for i in range(3)) > cos_t:
            continue
        segs.append(V[p] + V[q])
    return segs


def merge(meshes: list) -> tuple:
    V, T, S = [], [], []
    for m in meshes:
        o = len(V)
        V += m[0]
        T += [[a + o, b + o, c + o] for a, b, c in m[1]]
        S += m[2]
    return V, T, S


def shift(m: tuple, d: list) -> tuple:
    V, T, S = m
    return ([[v[0] + d[0], v[1] + d[1], v[2] + d[2]] for v in V], T,
            [[s[0] + d[0], s[1] + d[1], s[2] + d[2], s[3] + d[0], s[4] + d[1], s[5] + d[2]] for s in S])


def rotate(m: tuple, axis: list, deg: float) -> tuple:
    """Rotate about an axis through the origin (Rodrigues)."""
    k = [x / (math.sqrt(sum(y * y for y in axis)) or 1) for x in axis]
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))

    def r(p: list) -> list:
        kxp = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]]
        kdp = sum(k[i] * p[i] for i in range(3))
        return [p[i] * c + kxp[i] * s + k[i] * kdp * (1 - c) for i in range(3)]

    V, T, S = m
    return [r(v) for v in V], T, [r(s_[:3]) + r(s_[3:]) for s_ in S]


def box(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> tuple:
    V = [[x, y, z] for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    faces = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    T = []
    for a, b, c, d in faces:
        T += [[a, b, c], [a, c, d]]
    E = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]
    return V, T, [V[a] + V[b] for a, b in E]


def cyl(axis: str, c: list, r: float, a0: float, a1: float, seg: int = 28) -> tuple:
    """Closed cylinder along 'x'|'y'|'z' through centre c (axis component ignored), from a0 to a1."""
    ax = "xyz".index(axis)
    o1, o2 = [i for i in range(3) if i != ax]

    def pt(ang: float, a: float, rad: float) -> list:
        p = [0.0, 0.0, 0.0]
        p[ax] = a
        p[o1] = c[o1] + rad * math.cos(ang)
        p[o2] = c[o2] + rad * math.sin(ang)
        return p

    V = [pt(2 * math.pi * i / seg, a, r) for a in (a0, a1) for i in range(seg)]
    T = []
    for i in range(seg):
        j = (i + 1) % seg
        T += [[i, j, seg + j], [i, seg + j, seg + i]]
    ca, cb = len(V), len(V) + 1
    V += [pt(0, a0, 0), pt(0, a1, 0)]
    for i in range(seg):
        j = (i + 1) % seg
        T += [[ca, j, i], [cb, seg + i, seg + j]]
    S = [V[base + i] + V[base + (i + 1) % seg] for base in (0, seg) for i in range(seg)]
    return V, T, S


def bolt(axis: str, c: list, head_face: float, sgn: int, d: float, length: float, head_d: float, head_h: float) -> tuple:
    """Socket head cap screw. head_face = axis coordinate under the head; sgn = +1 if the head is on the + side."""
    shank = cyl(axis, c, d / 2, *sorted((head_face, head_face - sgn * length)), seg=16)
    head = cyl(axis, c, head_d / 2, *sorted((head_face, head_face + sgn * head_h)), seg=24)
    top = head_face + sgn * head_h
    sock = cyl(axis, c, head_d * 0.27, *sorted((top, top - sgn * 0.01)), seg=6)
    return merge([shank, head, sock])


PRIMS = {"box": box, "cyl": cyl, "bolt": bolt}


# ---------------------------------------------------------------- hole search (heat inserts)
def find_holes(V: list, T: list, radii: list, bin_mm: float = 0.25) -> list:
    """Cylindrical holes by Hough voting on wall normals; returns blind/through holes per axis."""
    normals = tri_normals(V, T)
    cents = [[(V[a][i] + V[b][i] + V[c][i]) / 3 for i in range(3)] for a, b, c in T]
    found_all = []
    for ax in range(3):
        o1, o2 = [i for i in range(3) if i != ax]
        votes: dict = {}
        for t, n in enumerate(normals):
            if abs(n[ax]) > 0.03:
                continue
            ln = math.hypot(n[o1], n[o2]) or 1
            nu, nv = n[o1] / ln, n[o2] / ln
            for r in radii:
                key = (round((cents[t][o1] + nu * r) / bin_mm), round((cents[t][o2] + nv * r) / bin_mm), r)
                votes.setdefault(key, []).append((t, math.atan2(-nv, -nu)))
        found = []
        for (bu, bv, r), vs in votes.items():
            if len({int((a + math.pi) / (2 * math.pi) * 36) % 36 for _, a in vs}) < 26:
                continue
            cu, cv = bu * bin_mm, bv * bin_mm
            ok, lo, hi = 0, 1e9, -1e9
            for t, _ in vs:
                for vi in T[t]:
                    ok += abs(math.hypot(V[vi][o1] - cu, V[vi][o2] - cv) - r) < 0.2
                    lo, hi = min(lo, V[vi][ax]), max(hi, V[vi][ax])
            if ok >= 0.8 * 3 * len(vs):
                found.append((len(vs), cu, cv, r, lo, hi))
        found.sort(key=lambda f: -f[0])
        kept = []
        for f in found:
            if any(math.hypot(f[1] - k[1], f[2] - k[2]) < 1.0 and not (f[5] < k[4] - 0.5 or f[4] > k[5] + 0.5) for k in kept):
                continue
            kept.append(f)
        for _, cu, cv, r, lo, hi in kept:
            floor = None
            for t, n in enumerate(normals):
                if abs(n[ax]) < 0.98 or math.hypot(cents[t][o1] - cu, cents[t][o2] - cv) >= r:
                    continue
                if abs(cents[t][ax] - lo) < 0.05:
                    floor = "lo"; break
                if abs(cents[t][ax] - hi) < 0.05:
                    floor = "hi"; break
            c = [0.0, 0.0, 0.0]
            c[o1], c[o2] = cu, cv
            found_all.append({"axis": "xyz"[ax], "c": c, "r": r, "lo": lo, "hi": hi, "floor": floor})
    return found_all


# ---------------------------------------------------------------- build
def load_records(paths: list) -> list:
    """Export JSON files; a .gz path is read compressed (commit the export gzipped to keep the repo small)."""
    recs = []
    for p in paths:
        with (gzip.open(p, "rt") if p.endswith(".gz") else open(p)) as f:
            recs += json.load(f)
    return recs


def match(recs: list, spec: dict) -> list:
    how = spec.get("match", "prefix")
    out = []
    for r in recs:
        if "doc" in spec and r["doc"] != spec["doc"]:
            continue
        lab = r["label"]
        if (how == "exact" and lab == spec["label"]) or (how == "prefix" and lab.startswith(spec["label"])) or \
           (how == "contains" and spec["label"] in lab):
            out.append(r)
    if not out:
        raise SystemExit(f"manifest: no export record matches {spec}")
    return out


def record_mesh(r: dict, edges: str, crease_deg: float) -> tuple:
    V, T = r["verts"], r["tris"]
    lines = r.get("lines")
    use_cad = edges == "cad" or (edges == "auto" and lines and len(lines) <= len(T) / 2)
    if use_cad and lines:
        S = [pl[i] + pl[i + 1] for pl in lines for i in range(len(pl) - 1)]
        return V, T, S
    return V, T, crease_segments(V, T, crease_deg)


def part_mesh(spec: dict, recs: list) -> tuple:
    meshes = []
    for src in spec.get("from", []):
        meshes += [record_mesh(r, spec.get("edges", "auto"), spec.get("crease_deg", CREASE_DEG)) for r in match(recs, src)]
    for prim in spec.get("shapes", []):
        meshes.append(PRIMS[prim[0]](*prim[1:]))
    m = merge(meshes)
    if "rotate" in spec:
        m = rotate(m, *spec["rotate"])
    if "translate" in spec:
        m = shift(m, spec["translate"])
    return m


def size_of(r: float, sizes: list) -> dict | None:
    for s in sizes:
        if s["r"][0] - 1e-6 <= r <= s["r"][1] + 1e-6:
            return s
    return None


def list_holes(manifest_path: str, part_id: str, r_min: float = 1.0, r_max: float = 25.0) -> None:
    base = os.path.dirname(os.path.abspath(manifest_path))
    with open(manifest_path) as f:
        man = json.load(f)
    spec = next((p for p in man["parts"] if p["id"] == part_id), None)
    if spec is None:
        raise SystemExit(f"no part '{part_id}' in {manifest_path}")
    V, T, _ = part_mesh(spec, load_records([os.path.join(base, p) for p in man["inputs"]]))
    for h in find_holes(V, T, frange(r_min, r_max, 0.25)):
        kind = "through" if h["floor"] is None else f"blind (floor {h['floor']})"
        c = [round(x, 2) for x in h["c"]]
        print(f"axis {h['axis']}  centre {c}  r {h['r']:.2f}  from {h['lo']:.2f} to {h['hi']:.2f}  {kind}")


def main() -> None:
    if sys.argv[1] == "--holes":
        list_holes(sys.argv[2], sys.argv[3], *[float(x) for x in sys.argv[4:6]])
        return
    manifest_path, out_dir = sys.argv[1], sys.argv[2]
    base = os.path.dirname(os.path.abspath(manifest_path))
    with open(manifest_path) as f:
        man = json.load(f)
    recs = load_records([os.path.join(base, p) for p in man["inputs"]])
    parts = []
    by_id = {}

    def add(meta: dict, mesh: tuple) -> None:
        if meta["id"] in by_id:
            raise SystemExit(f"duplicate part id {meta['id']}")
        meta["mesh"] = mesh
        parts.append(meta)
        by_id[meta["id"]] = meta

    keys = ("name", "kind", "when", "parent", "variantOf", "approx", "dir", "group")
    for spec in man["parts"]:
        mesh = part_mesh(spec, recs)
        meta = {k: spec.get(k) for k in keys}
        copies = spec.get("copies")
        if copies:
            for i, d in enumerate(copies, 1):
                add({**meta, "id": f"{spec['id']}-{i}"}, shift(mesh, d))
        else:
            add({**meta, "id": spec["id"]}, mesh)

    counts: dict = {}
    ins = man.get("inserts")
    if ins:
        radii = sorted({round(x * 4) / 4 for s in ins["sizes"] for x in frange(s["r"][0], s["r"][1], 0.25)})
        for host in ins["hosts"]:
            hp = by_id[host]
            V, T, _ = hp["mesh"]
            n = 0
            for h in find_holes(V, T, radii):
                sz = size_of(h["r"], ins["sizes"])
                if sz is None or (ins.get("require_floor", True) and h["floor"] is None):
                    continue
                ax = "xyz".index(h["axis"])
                sgn = 1 if h["floor"] == "lo" else -1
                mouth = h["hi"] if sgn == 1 else h["lo"]
                a0, a1 = sorted((mouth, mouth - sgn * sz["length"]))
                mid = (a0 + a1) / 2
                mesh = merge([cyl(h["axis"], h["c"], h["r"] + 0.2, a0, a1, seg=20),
                              cyl(h["axis"], h["c"], h["r"] + 0.35, mid - 0.6, mid + 0.6, seg=20)])
                d = [0, 0, 0]
                d[ax] = sgn
                n += 1
                iid = f"insert-{host}-{n}"
                variants = [v for v in ins.get("variants", []) if v["host"] == host and not hole_matches(h, v.get("except"))]
                meta = {"name": f"{sz['size']} heat insert", "kind": "insert", "parent": host, "dir": d,
                        "group": host, "approx": False, "variantOf": None,
                        "when": hp.get("when") if variants else None}
                add({**meta, "id": iid}, mesh)
                for v in variants:
                    tag = v["to"].split("@", 1)[1] if "@" in v["to"] else "v"
                    add({**meta, "id": f"{iid}@{tag}", "parent": v["to"], "when": v["when"], "variantOf": iid},
                        shift(mesh, v.get("shift", [0, 0, 0])))
                counts[sz["size"]] = counts.get(sz["size"], 0) + 1
        exp = ins.get("expect")
        if exp and exp != counts:
            raise SystemExit(f"insert count mismatch: found {counts}, expected {exp} (check the BOM or the size ranges)")

    blob = bytearray()

    def put(arr: array) -> list:
        nonlocal blob
        while len(blob) % 4:
            blob += b"\0"
        off = len(blob)
        blob += arr.tobytes()
        return [off, len(arr)]

    out_parts, tris = [], 0
    for p in parts:
        V, T, S = p.pop("mesh")
        xs, ys, zs = [v[0] for v in V], [v[1] for v in V], [v[2] for v in V]
        tris += len(T)
        p["box"] = [[round(min(xs), 2), round(min(ys), 2), round(min(zs), 2)], [round(max(xs), 2), round(max(ys), 2), round(max(zs), 2)]]
        p["pos"] = put(array("f", [c for v in V for c in v]))
        p["idx"] = put(array("I", [i for t in T for i in t]))
        p["seg"] = put(array("f", [c for s in S for c in s]))
        out_parts.append({k: v for k, v in p.items() if v is not None})
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "model.bin"), "wb") as f:
        f.write(blob)
    with open(os.path.join(out_dir, "model-meta.json"), "w") as f:
        json.dump({"source": man.get("source", ""), "bytes": len(blob), "parts": out_parts}, f)
    print(f"parts {len(out_parts)}  triangles {tris}  bytes {len(blob)}  inserts {counts}")


def frange(a: float, b: float, step: float) -> list:
    out, x = [], a
    while x <= b + 1e-9:
        out.append(x)
        x += step
    return out


def hole_matches(h: dict, cond: dict | None) -> bool:
    if not cond:
        return False
    return all(abs(h[k] - v) < 1e-6 if isinstance(v, (int, float)) else h[k] == v for k, v in cond.items())


if __name__ == "__main__":
    main()
