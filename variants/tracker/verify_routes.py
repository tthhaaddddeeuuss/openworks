"""Screen the routed paths sampled from the running Tracker viewer, in mm."""
import json
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
from scipy.spatial import cKDTree
import trimesh as tr

root = Path(__file__).resolve().parents[2] / "assets"
models = root / "mockups/models"
parts = root / "files/tracker"
seated, lifted = json.loads(Path(sys.argv[1]).read_text())
radii = dict(LoRa=.68, GNSS=.68, BLE=.49, USB=0, red=.39, black=.39,
             redExt=.39, blackExt=.39)
samples = {key: np.array(path["edges"]).reshape(-1, 3) if key == "USB"
           else np.array(path["p"]) for key, path in seated.items()}

for key, start, end, length in [
    ("LoRa", [-24,0,-25], [-9.17,7.85,-87.19], 98.8),
    ("GNSS", [26.5,0,-10.5], [-6.488,6.94,-101.31], 147.16),
    ("USB", [0,0,-14.9], [-3.32,4.68,-47.82], 78)
]:
    route = seated[key]
    assert np.allclose([route["p"][0], route["p"][-1]], [start,end])
    assert abs(route["length"]-length) < .1
    print(key, round(route["length"], 2), "mm")
assert abs(lifted["USB"]["length"]-78) < .1
for a,b in combinations(samples, 2):
    gap = cKDTree(samples[a]).query(samples[b])[0].min()-radii[a]-radii[b]
    assert gap > .25, (a,b,gap)


def board(name, position):
    if name == "rak12501":
        m = tr.load(parts / "rak12501.stl")
        m.vertices[:,:2] *= -1
    else:
        glb = tr.load(models / (name+".glb"))
        keep = [o for j,o in enumerate(glb.geometry.values()) if not (name=="rak4631" and j==4)]
        if name == "rak4631":
            keep.append(tr.load(parts / "rak4631_shield.stl"))
        m = tr.util.concatenate(keep)
    m.apply_translation(position)
    x,y,z = m.vertices.T
    m.vertices = np.stack([15-y, 2.062+z, -59.4-x],axis=1)
    return m


sled = tr.load(root / "files/lora/hammond1455J_carrier_sled_RAK19007.stl")
u,v,h = sled.vertices.T
sled.vertices = np.stack([-v,-.938-h,u-123.4],axis=1)
case = tr.load(models / "hammond1455J_extrusion_120mm.stl").apply_translation([0,0,-64.4])
cell = tr.creation.box([40,8,60]).apply_translation([0,-6.938,-90.4])
assert tr.boolean.intersection([sled,cell],engine="manifold").volume < 1e-4

# Exclude the intended terminations inside the jacks and cell.
for name, solid in [
    ("sled",sled), ("case",case), ("base",board("rak19007",[0,0,0])),
    ("core",board("rak4631",[56.96,20.447,2.57292])),
    ("receiver",board("rak12501",[44.25,23,2.57292]))
]:
    gaps = {}
    for key,points in samples.items():
        _,dist,_ = tr.proximity.closest_point(solid,points[::2])
        gaps[key] = dist.min()-radii[key]
        assert gaps[key] > .2, (name,key,gaps[key])
    print(name, "nearest sample", min(gaps,key=gaps.get), round(min(gaps.values()),3), "mm")
