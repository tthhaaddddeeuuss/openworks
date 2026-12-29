"""Check the exports against the two original STEP files and existing case models.
Save tessellated reference parts in front-face coordinates for the three views.
"""
import argparse
import hashlib
import json
from pathlib import Path
from math import atan2, degrees
import cadquery as cq
import numpy as np
import trimesh as tm
from manifold3d import Manifold, Mesh
from plate import HERE, STEM, T, N, SW, SMA, CORNERS, MOUNTS, CSK, bolts, cylinder

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('folder', type=Path, help='Directory with both original Telegärtner STEP files')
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
    # Display meshes only. Intersections with RF adapters use exact solids.
    path = out / (name+'.stl')
    solid.exportStl(str(path), tolerance=.025, angularTolerance=.30, relative=False)
    return tm.load(path)


def manifold(t):
    m = Manifold(Mesh(np.array(t.vertices, np.float32), np.array(t.faces, np.uint32)))
    assert m.status().name == 'NoError', m.status()
    return m


def clear(a, b, label):
    vol = a.intersect(b).Volume()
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
assert SW-N == SMA-SW == 22.0

# Both flanges bear directly on the outer face. The N-side seal faces out.
n = step(folder/'J01027B0008.STEP', '217993e44519abc3ed545539ef1104a236236fa3adfe23e14d8258e0819dde72')
n = n.translate((N,0,18.7))
sma = step(folder/'J01154A0011.STEP', '8a1746ce8477113118ef142b8c5936b6218db057a3b05365d076a8b67fba138a')
sma = sma.translate((SMA,0,9.5))  # short end out
for name, part in [('N',n),('SMA',sma)]:
    clear(part, panel, name+' v plate')
    print(name, 'rear / tip Z', round(part.BoundingBox().zmin,2), round(part.BoundingBox().zmax,2))
    save(name, part)


def washer(x,y):
    # Ø6 x 0.8, Ø2.7 bore. File the inner edge to a flat 1.7 from the axis.
    blank = cylinder(x,y,6,2,2.8).cut(cylinder(x,y,2.7,1,3))
    trim = cq.Solid.makeBox(4,8,2,(x-5.7,y-4,1.5))
    return blank.cut(trim).rotate((x,y,0),(x,y,1),degrees(atan2(y,x-N)))


def screw(x,y,z):
    # M2.5 x 8 socket head, Ø4.5 x 2.5. No thread detail.
    cap = cylinder(x,y,4.5,z,z+2.5)
    socket = cq.Workplane('XY',origin=(x,y,z+1.2)).polygon(6,4/np.sqrt(3)).extrude(2).val()
    return cylinder(x,y,2.5,z-8,z).fuse(cap.cut(socket))


def nut(x,y,angle):
    ring = (cq.Workplane('XY', origin=(x,y,-T-2)).polygon(6,10/np.sqrt(3))
            .extrude(2).val().rotate((x,y,0),(x,y,1),angle))
    return ring.cut(cylinder(x,y,2.5,-T-3,-T+1))


mounts = {}
for x, _, pitch, _ in MOUNTS:
    big = x == N
    face = 2.8 if big else 1.6
    screws, nuts, washers = [], [], []
    for u,v in bolts(x,pitch):
        screws.append(screw(u,v,face))
        # Flats parallel to case at N, toward the threaded barrel at SMA.
        nuts.append(nut(u,v,0 if big else 15 if (u-x)*v>0 else 45))
        if big:
            washers.append(washer(u,v))
    assert face-8 <= -T-2
    for kind, group in [('screws',screws),('nuts',nuts),('washers',washers)]:
        if not group:
            continue
        obj = cq.Compound.makeCompound(group)
        key = ('N' if big else 'SMA')+'_'+kind
        for other in (panel,n,sma):
            clear(obj, other, key)
        mounts[key] = manifold(save(key,obj))

# Original #6 x 1/2 in 82 degree flat heads. Thread envelopes only.
case_screws = []
for x,y in CORNERS:
    head = cq.Solid.makeCone(1.75,2.9,CSK,(x,y,-CSK))
    for angle in [0,90]:
        slot = cq.Workplane('XY',origin=(x,y,-.55)).rect(.62,3.8).extrude(1).val()
        head = head.cut(slot.rotate((x,y,0),(x,y,1),angle))
    case_screws.append(head.fuse(cylinder(x,y,3.5,-12.7,-CSK)))
cases = cq.Compound.makeCompound(case_screws)
for part in (panel,n,sma):
    clear(cases,part,'corner screws')
print('N / SMA flange to case fastener (mm)',round(n.distance(cases),3),round(sma.distance(cases),3))
mounts['corners'] = manifold(save('corners',cases))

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
    for part in (sma,n,cases):
        clear(env,part,name)
        if name == 'knob' and part is not cases:
            print('Skirt envelope to jack (mm)', round(env.distance(part),3))
    swept = manifold(tm.creation.cylinder(R, np.ptp(mesh.bounds[:,2]), sections=128)
                     .apply_translation([SW,0,mesh.bounds[:,2].mean()]))
    for label, part in {**mounts,**case}.items():
        assert (swept ^ part).volume()<.001, (label,name)
# The switch bushing crosses the remaining 2 mm. Check sections through the web.
for z in np.linspace(-2,-.01,17):
    section = switch.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
    assert np.linalg.norm(section.vertices[:,:2]-[SW,0],axis=1).max()<3.30
# Enclose the rear of each adapter in a cylinder through the bezel and box.
for x, adapter, r in [(N,n,6.1),(SMA,sma,3.25)]:
    tail = cylinder(x,0,2*r,-20,-T)
    slab = cq.Solid.makeBox(100,50,20-T,(-50,-25,-20))
    assert adapter.intersect(slab).cut(tail).Volume() < 1e-5
    env = manifold(tm.creation.cylinder(r,20-T,sections=96).apply_translation([x,0,-(20+T)/2]))
    assert all((env ^ part).volume()<.001 for part in case.values())
(out/'dims.json').write_text(json.dumps(dict(N=N,SW=SW,SMA=SMA,T=T),indent=2)+'\n')
print('Passed nominal plate fit')
