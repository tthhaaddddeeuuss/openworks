"""Reopen the delivered geometry independently. Run after build.py."""
import json
import math
import sys
from pathlib import Path
import numpy as np
import trimesh
from build123d import import_step

root = Path(__file__).resolve().parents[2] / "assets"
files = root / "files/tracker"
models = root / "mockups/models"
layout = json.loads((files / "layout.json").read_text())
parts = {}
for key, ranges in layout["groups"].items():
    m = trimesh.load(files / (key + ".stl"))
    assert (key == "taoglas_ts16" or m.is_volume) and sum(n for _, n in ranges) == len(m.faces), key
    parts[key] = m
    print(key, m.extents.round(3), "mm")

stem = "hammond1455J_tracker_top"
plate = parts[stem]
assert plate.euler_number == -12 and plate.body_count == 1
assert np.allclose(plate.extents, [77.9, 26.9, 3]) and abs(plate.bounds[0, 2]) < 1e-5
plate.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0]))
solid = import_step(files / (stem + ".step"))
assert solid.is_valid and len(solid.solids()) == 1
error = abs(plate.volume / solid.volume - 1)
assert error < .001
print(f"Plate STEP/STL volume difference {100*error:.3f}%")

def sections(z):
    outlines = plate.section(plane_normal=[0,0,1], plane_origin=[0,0,z]).discrete
    return [np.stack((o.min(axis=0),o.max(axis=0)))[:, :2] for o in outlines]

def match(paths, target):
    assert sum(np.allclose(p, target, atol=.02) for p in paths) == 1, target

bores = sections(-1.5)
assert len(bores) == 8
for x, r, high in [(-24,8.15,7.10),(0,8,7.15),(26.5,3.25,2.75)]:
    match(bores, [[x-r, -r], [x+r, high]])
for x in [-35.01,35.01]:
    for y in [-9.51,9.51]:
        for z,r in [(-2,1.85),(-.01,2.9913)]:
            match(sections(z), [[x-r,y-r],[x+r,y+r]])

ts = parts["taoglas_ts16"]
assert np.allclose(ts.extents, [27.169,27.169,60.75], atol=.03)
assert abs(ts.bounds[0,2]) < .001
assert 13.62 < np.linalg.norm(ts.vertices[:,:2],axis=1).max() < 13.64
assert layout["pitch"] == 24 and layout["smaX"] == 26.5 and layout["seat"] == 4.1
assert np.allclose(np.array(layout["module"])-[5,21.2,.75184], [39.25,1.8,1.82108])
bezel = trimesh.load(models / "hammond1455J_bezel.stl").apply_translation([0,0,-4.4])
case = trimesh.load(models / "hammond1455J_extrusion_120mm.stl").apply_translation([0,0,-64.4])

def clear(a,b):
    # Coincident seats are intentional. Check for positive material overlap.
    assert abs(trimesh.boolean.intersection([a,b], engine="manifold").volume) < 1e-4

clear(plate,bezel)
clear(plate,case)
for name,x in [("n_bulkhead",-24),("cazn_E10",0),("cazn_E10_cap",0)]:
    for m in trimesh.load(models / (name+".glb")).geometry.values():
        if name.endswith("_cap"):
            m.apply_transform(trimesh.transformations.rotation_matrix(-math.pi/2,[0,0,1]))
        m.apply_translation([x,0,0])
        for fixed in [plate,bezel,case]:
            clear(fixed,m)
sma = parts["sma_bulkhead"].apply_translation([26.5,0,0])
for fixed in [plate,bezel,case]:
    clear(fixed,sma)
print("Seven plate openings, flat orientation, seats and housing checks passed")

if len(sys.argv) > 1:
    for pair, expected in {"cap-blade":2,"cap-ts16":2.26,"cap_turn-blade":.75,
                           "cap_turn-ts16":1.01,"usb_nut-ts16":1.61}.items():
        result = json.loads((Path(sys.argv[1]) / pair / "fit.json").read_text())["summary"]
        assert result["status"] == "pass" and result["overlap_count"] == 0
        assert abs(result["measured_mm"]-expected) < .001
        print(pair, expected, "mm")
