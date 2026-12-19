"""Rebuild Tracker's printable plate and purchased-part reference meshes in mm.
See README.md for supplier revisions, coordinate frames and outstanding tests.
"""
from pathlib import Path
import hashlib
import json
import math
import struct
import sys
import tempfile

import trimesh
from build123d import (Align, Box, Cone, Cylinder, Pos,
                       RectangleRounded, RegularPolygon, Rot, export_step,
                       export_stl, extrude, import_step)

OUT = Path(__file__).resolve().parents[2] / "assets/files/tracker"
OUT.mkdir(parents=True, exist_ok=True)
REFERENCE = Path(sys.argv[1])
CORE = Path(sys.argv[2])
CHECKS = Path(sys.argv[3])
CHECKS.mkdir(parents=True, exist_ok=True)
assert hashlib.sha256(REFERENCE.read_bytes()).hexdigest() == (
    "806991244fd2e8be7159bbd7487216689ad80ad83f421886e683c25e1e5167e4"
), "New RAK export. Check parts, datums and placement before changing the digest."

PITCH = 24.0
SMA_X = 26.5
T = 3.0
STEM = "hammond1455J_tracker_top"
layout = dict(pitch=PITCH, thickness=T, screwX=35.01, screwY=9.51, smaX=SMA_X, seat=4.10,
              module=[44.25, 23.0, 1.82108 + 0.75184], groups={})
base = (Align.CENTER, Align.CENTER, Align.MIN)


def cylinder(r, z0, z1):
    return Pos(Z=z0) * Cylinder(r, z1-z0, align=base)


def hexnut(af, z0, z1):
    return Pos(Z=z0) * extrude(RegularPolygon(af / math.sqrt(3), 6), amount=z1-z0)


def d_shape(radius, height, z0, z1):
    """Height is from the opposite tangent to the flat. Flat towards +Y."""
    return cylinder(radius, z0, z1) - Pos(0, height-radius+10, z0-1) * Box(
        24, 20, z1-z0+2, align=base)


def mesh(name, pieces):
    # Keep one binary STL per item. The web viewer assigns colours by facet
    # ranges without duplicating the geometry in GLB or changing the STL format.
    facets = bytearray()
    groups = []
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "piece.stl"
        for material, shape in pieces:
            surface = name == "taoglas_ts16"
            assert surface or (shape.is_valid and shape.volume > 0)
            # STEP subparts (e.g. plating) share faces. Fuse per component,
            # then weld near-coincident STL vertices and remove collapsed facets.
            board = name == "rak12501"
            if board and len(shape.solids()) > 1:
                first, *rest = shape.solids()
                shape = first.fuse(*rest)
            export_stl(shape, f, tolerance=0.025, angular_tolerance=0.55 if board else (0.36 if surface else 0.21))
            if board:
                part = trimesh.load(f)
                part.merge_vertices(digits_vertex=5)
                part.update_faces(part.nondegenerate_faces())
                part.update_faces(part.unique_faces())
                assert part.is_volume
                data = part.export(file_type="stl")
            else:
                data = f.read_bytes()
            count, = struct.unpack_from("<I", data, 80)
            assert len(data) == 84 + 50 * count
            groups.append([material, count])
            facets.extend(data[84:])
    (OUT / (name + ".stl")).write_bytes(
        struct.pack("<80sI", ("OpenWorks Tracker mm " + name).encode(), len(facets)//50) + facets)
    layout["groups"][name] = groups


# Outside face at Z=0, extrusion towards negative Z, no switch well or markings.
plate = Pos(Z=-T) * extrude(RectangleRounded(77.9, 26.9, 4), amount=T)
for x in (-layout["screwX"], layout["screwX"]):
    for y in (-layout["screwY"], layout["screwY"]):
        depth = (3-1.85)/math.tan(math.radians(41))
        plate -= Pos(x, y) * cylinder(1.85, -T-1, 1)
        plate -= Pos(x, y, -depth) * Cone(1.85, 3, depth, align=base)
for x, diameter, height in [(-PITCH, 16.3, 15.25), (0, 16, 15.15), (SMA_X, 6.5, 6)]:
    plate -= Pos(X=x) * d_shape(diameter/2, height, -T-1, 1)
export_step(plate, OUT / (STEM + ".step"))
mesh(STEM, [("print", Rot(X=180) * plate)])

# Taoglas TS.16.0111 D06. The STEP contains surfaces, including the seal
# and label, without closed volumes. Keep them intact as a reference STL.
antenna = Path(sys.argv[4])
assert hashlib.sha256(antenna.read_bytes()).hexdigest() == (
    "4e1a88d0ed8aefcd66e06aaf26c0cebffa03300044c648f0924662fdb22903ae"
)
ts = import_step(antenna)
assert len(ts.shells()) == 11 and len(ts.faces()) == 205 and not ts.solids()
colours = ["ceramic"] * 4 + ["gold", "gold", "ceramic", "gold", "ceramic", "dark", "radome"]
mesh("taoglas_ts16", [(colour, Pos(Z=8.67) * Rot(X=90) * shell)
                      for colour, shell in zip(colours, ts.shells())])

# Standard polarity SMA rear mount. Amphenol 336313-12 panel interface.
# Nut, washer and crimp are visual references. Threads shown at major OD.
barrel = d_shape(3.175, 5.85, -T, 7.65) + hexnut(8, -5, -T)
barrel += cylinder(1.65, -10.5, -5)
barrel -= cylinder(2.31, 5.7, 8)
washer = cylinder(4.4, 0, .5) - cylinder(3.23, -1, 1)
nut = hexnut(8, .5, 2.1) - cylinder(3.24, 0, 3)
insulator = cylinder(2.3, 5.7, 7.6) - cylinder(.68, 5.5, 8)
socket = cylinder(.65, 5.7, 7.55) - cylinder(.5, 5.6, 8)
mesh("sma_bulkhead", [("gold", barrel), ("steel", washer), ("gold", nut),
                      ("ceramic", insulator), ("gold", socket)])
export_step(Pos(X=SMA_X) * barrel, CHECKS / "sma.step")

# RAK's linked export with native placements. Preserve the older package
# envelope in the file, including its 0.752 mm PCB and asymmetric screw notch.
module = import_step(REFERENCE)
colours = {"Board": "pcb", "J7": "dark", "J8": "gold", "U7": "steel"}
mesh("rak12501", [(colours.get(c.label, "chip"), c) for c in module.children])
# Replace the collapsed shield triangles in the site's simplified core GLB
# with the intact can, in the same RAK4631 coordinates.
assert hashlib.sha256(CORE.read_bytes()).hexdigest() == (
    "7053a3d74ec8e3c0aa156051c04e3016a40a0a6c61691f1c79677ef0a73d8208"
)
shield, = [s for s in import_step(CORE).solids() if s.bounding_box().max.Z > 2.65]
mesh("rak4631_shield", [("steel", shield)])
(OUT / "layout.json").write_text(json.dumps(layout, indent=2) + "\n")

# Conservative cylindrical limits through the axial range of the removable
# parts, excluding the flexible tether. The cap body has a 10.6 mm radius.
for name, x, r, low, high in [
    ("ts16", SMA_X, 13.64, layout["seat"], layout["seat"]+60.75),
    ("blade", -PITCH, 11.4, 10.4, 239.45),
    ("cap", 0, 10.6, 4.9, 12.9),
    ("cap_turn", 0, 11.85, 4.9, 12.9),
    ("usb_nut", 0, 11.25, 1, 4.5),
]:
    export_step(Pos(X=x) * cylinder(r, low, high), CHECKS / (name + ".step"))
print("Plate volume (mm^3)", plate.volume)
print("RAK J7 installed at", layout["module"][0]-5, layout["module"][1]-21.2)
