"""Check the exports against the LoRa IMS jack, SV Microwave STEP and existing case models.
Save tessellated reference parts in front-face coordinates for the three views.
"""
import argparse
import hashlib
import json
from pathlib import Path
import cadquery as cq
import numpy as np
import trimesh as tm
from manifold3d import Manifold, Mesh
from plate import HERE, STEM, T, N, SW, SMA, CORNERS, MOUNTS, CSK, bolts, cylinder

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('folder', type=Path, help='Directory with the original M55339_28-30002.STEP')
folder = parser.parse_args().folder
out = HERE.parent / 'models'
out.mkdir(exist_ok=True)
models = HERE.parents[2] / 'assets/mockups/models'


def step(src, digest=None):
    if digest:
        assert hashlib.sha256(src.read_bytes()).hexdigest() == digest, src
    shape = cq.importers.importStep(str(src)).val()
    assert shape.isValid() and len(shape.Solids()) == 1
    return shape.Solids()[0]


def save(name, solid):
    # Display meshes only. Intersections use solids.
    path = out / (name+'.stl')
    solid.exportStl(str(path), tolerance=.025, angularTolerance=.30, relative=False)
    return tm.load(path)


def manifold(t):
    m = Manifold(Mesh(np.array(t.vertices, np.float32), np.array(t.faces, np.uint32)))
    assert m.status().name == 'NoError', m.status()
    return m


def clear(a, b, label):
    # Coincident bearing faces may produce a shell. Only solids have overlap volume.
    vol = sum(piece.Volume() for piece in a.intersect(b).Solids())
    assert abs(vol) < 1e-5, (label, vol)


panel = step(STEM.with_suffix('.step'))
stl = tm.load(STEM.with_suffix('.stl'))
assert stl.is_volume and stl.euler_number == -28 and len(stl.split()) == 1
assert np.allclose(stl.bounds, [[-38.95,-13.45,0],[38.95,13.45,3]])
assert abs(stl.volume/panel.Volume()-1) < .001
stl.apply_transform(tm.transformations.rotation_matrix(np.pi, [1,0,0]))
plate = manifold(stl)
print('Volume STEP / STL (mm³)', round(panel.Volume(),3), round(stl.volume,3))
vertices, facets = panel.tessellate(.008,.14)
reference = manifold(tm.Trimesh([v.toTuple() for v in vertices], facets))
assert (plate ^ reference).volume() > .999*panel.Volume()
assert np.allclose([SW-N,SMA-SW],[23.75,23.75])

# Reuse the complete IMS mounting stack from the LoRa N-flange study.
# Its source coordinates are relative to the enclosure, the plate here
# has the outside face at Z=0. The supplied 1 mm gasket stays in the stack.
ims = HERE.parents[1] / 'lora-top-n-flange/models'
dims = json.loads((ims/'dims.json').read_text())
assert dims['SPACING'] == MOUNTS[0][2] and dims['FLANGE'] == 17.5
shift = [N-dims['NX'], 0, -dims['OUTER']]
mounts = {}
for key in ('jack','ptfe','pin','screws','nuts','gasket','tag'):
    mesh = tm.load(ims/f'n_{key}.stl').apply_translation(shift)
    item = manifold(mesh)
    assert abs((plate ^ item).volume()) < .001, key
    mounts['N_'+key] = item
    if key == 'pin':
        assert np.isclose(mesh.bounds[0,2],-6.3)
    if key == 'jack':
        assert np.allclose(mesh.bounds[:,2],[1,19.7])
# Allow for the corners of a 5.5 AF nut at any rotation.
for x,y in bolts(N,12.7):
    envelope = tm.creation.cylinder(5.5/np.sqrt(3),2.9,sections=96)
    mounts[f'nut envelope {x} {y}'] = manifold(envelope.apply_translation([x,y,-T-1.45]))

# The STEP origin is the tip of the short barrel. The opposite flange
# face at -9.525 bears directly on the outer face of the plate.
sma = step(folder/'M55339_28-30002.STEP', 'd4230a0849c48af4fbfeb5cbd05d6ca9d00879c9b76d07c38894263a5a907469')
sma = sma.translate((SMA,0,9.525))
assert np.allclose([sma.BoundingBox().zmin,sma.BoundingBox().zmax],[-8.001,9.525])
clear(sma,panel,'SMA to plate')
mounts['SMA'] = manifold(save('SMA',sma))


def screw(x,y,z,length):
    # M2.5 socket head, Ø4.5 x 2.5. No thread detail.
    cap = cylinder(x,y,4.5,z,z+2.5)
    socket = cq.Workplane('XY',origin=(x,y,z+1.2)).polygon(6,4/np.sqrt(3)).extrude(2).val()
    return cylinder(x,y,2.5,z-length,z).fuse(cap.cut(socket))


def nut(x,y,angle):
    ring = (cq.Workplane('XY', origin=(x,y,-T-2)).polygon(6,10/np.sqrt(3))
            .extrude(2).val().rotate((x,y,0),(x,y,1),angle))
    return ring.cut(cylinder(x,y,2.5,-T-3,-T+1))


screws, nuts = [], []
for x,y in bolts(SMA,8.64):
    screws.append(screw(x,y,1.651,8))
    nuts.append(nut(x,y,15 if (x-SMA)*y>0 else 45))
for key,group in [('SMA_screws',screws),('SMA_nuts',nuts)]:
    obj = cq.Compound.makeCompound(group)
    for other in (panel,sma):
        clear(obj,other,key)
    mounts[key] = manifold(save(key,obj))
assert 8-1.651 >= T+2

# Original #6 x 1/2 in 82 degree flat heads. Thread envelopes only.
case_screws = []
for x,y in CORNERS:
    head = cq.Solid.makeCone(1.75,2.9,CSK,(x,y,-CSK))
    for angle in [0,90]:
        slot = cq.Workplane('XY',origin=(x,y,-.55)).rect(.62,3.8).extrude(1).val()
        head = head.cut(slot.rotate((x,y,0),(x,y,1),angle))
    case_screws.append(head.fuse(cylinder(x,y,3.5,-12.7,-CSK)))
cases = cq.Compound.makeCompound(case_screws)
clear(cases,panel,'corner screws')
mounts['corners'] = manifold(save('corners',cases))
for key,item in mounts.items():
    if key != 'corners':
        assert (item ^ mounts['corners']).volume() < .001, key

# The inner face bears on the stock bezel at box Z=1.4.
case = {}
for name, shift in [('bezel',0),('extrusion_120mm',-60)]:
    model = tm.load(models/f'hammond1455J_{name}.stl').apply_translation([0,0,shift-1.4-T])
    case[name] = body = manifold(model)
    if name == 'bezel':
        # The nominal 3.5 mm screw contacts the 3.5 mm bore. Measure each
        # centre and diameter rather than treating faceting as interference.
        section = model.section(plane_normal=[0,0,1], plane_origin=[0,0,-T-.7])
        for x,y in CORNERS:
            bounds = np.array([[x-1.75,y-1.75],[x+1.75,y+1.75]])
            assert any(np.allclose([p[:,:2].min(0),p[:,:2].max(0)],bounds,atol=.01)
                       for p in section.discrete), (x,y)
    for label, item in {'panel':plate,**mounts}.items():
        if label == 'corners':
            continue  # bezel checked above, threads engage the extrusion
        assert (item ^ body).volume() < .001, (label,name,(item ^ body).volume())
    worst = min(item.min_gap(body,4) for k,item in mounts.items() if k.startswith('nut envelope'))
    print('M3 nut at any angle to',name,round(worst,3))
    assert worst > .35
    for key in ['N_nuts','SMA_nuts']:
        gap = mounts[key].min_gap(body,10)
        assert gap > .35, (key,name,gap)
        print(key,'to',name,'(mm)', round(gap,3))

# Check the switch and rotating skirt against conservative cylinders.
switch = tm.load(models/'grayhill_56SD.glb',force='mesh').apply_translation([SW,0,0])
knob = tm.load(models/'kilo_DDS50.glb',force='mesh').apply_translation([SW,0,0])
for name, mesh, R in [('switch',switch,6.42),('knob',knob,9.43)]:
    assert np.linalg.norm(mesh.vertices[:,:2]-[SW,0],axis=1).max() < R
    env = cylinder(SW,0,2*R,*mesh.bounds[:,2])
    if name == 'knob':
        clear(env,panel,name)
    swept = manifold(tm.creation.cylinder(R, np.ptp(mesh.bounds[:,2]), sections=128)
                     .apply_translation([SW,0,mesh.bounds[:,2].mean()]))
    for label, part in {**mounts,**case}.items():
        assert (swept ^ part).volume()<.001, (label,name)
# The switch bushing crosses the remaining 2 mm. Check sections through the web.
for z in np.linspace(-2,-.01,17):
    section = switch.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
    assert np.linalg.norm(section.vertices[:,:2]-[SW,0],axis=1).max()<3.30
# Bound the blade and GNSS antenna by their swept radii from Tracker.
# This is a conservative radial check, independent of antenna seating.
for x,name,r in [(N,'LoRa',11.41),(SMA,'GNSS',13.64)]:
    gap = abs(x-SW)-9.43-r
    print(name,'antenna to rotating knob (mm)',round(gap,3))
    assert gap > .5
# Tracker uses the TS.16 dielectric datum 3.55 mm inside the antenna.
assert sma.BoundingBox().zmax-3.55 > max(s.BoundingBox().zmax for s in screws)
(out/'dims.json').write_text(json.dumps(dict(N=N,SW=SW,SMA=SMA,T=T),indent=2)+'\n')
print('Passed nominal plate fit')
