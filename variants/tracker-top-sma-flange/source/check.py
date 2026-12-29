"""Reopen the plate exports and check the rear flange in the stock Hammond box.
Supply the unmodified SV Microwave M55339_28-30002.STEP as the sole argument.
"""
import argparse
import hashlib
from pathlib import Path
import cadquery as cq
import numpy as np
import trimesh as tm
from manifold3d import Mesh, Manifold
from plate import HERE, ASSETS, REV_C, STEM, T, N, SMA, BOLTS, cylinder

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('adapter', type=Path)
source = parser.parse_args().adapter
assert hashlib.sha256(source.read_bytes()).hexdigest() == (
    'd4230a0849c48af4fbfeb5cbd05d6ca9d00879c9b76d07c38894263a5a907469'
), 'Check the adapter revision and orientation before using a new export.'
models = ASSETS/'mockups/models'
out = HERE/'models'
out.mkdir(exist_ok=True)


def solid(path):
    item = cq.importers.importStep(str(path)).val()
    assert item.isValid() and len(item.Solids()) == 1
    return item.Solids()[0]


def manifold(mesh):
    m = Manifold(Mesh(np.array(mesh.vertices, np.float32), np.array(mesh.faces, np.uint32)))
    assert m.status().name == 'NoError', m.status()
    return m


def save(name, item):
    path = out/(name+'.stl')
    item.exportStl(str(path), tolerance=.012, angularTolerance=.20, relative=False)
    return manifold(tm.load(path))


def clear(a,b,label):
    v = sum(s.Volume() for s in a.intersect(b).Solids())
    assert abs(v) < 1e-5, (label, v)


# Compare solids outside the GNSS station. It must be the same Rev C plate.
panel = solid(STEM.with_suffix('.step'))
old = solid(REV_C)
assert panel.cut(old).Volume() < 1e-5
assert old.cut(panel).cut(cylinder(SMA,0,16,-4,1)).Volume() < 1e-5
mesh = tm.load(STEM.with_suffix('.stl'))
assert mesh.is_volume and mesh.euler_number == -20 and mesh.body_count == 1
assert np.allclose(mesh.bounds, [[-38.95,-13.45,0],[38.95,13.45,3]])
assert abs(mesh.volume/panel.Volume()-1) < .001
mesh.apply_transform(tm.transformations.rotation_matrix(np.pi,[1,0,0]))
plate = manifold(mesh)
vertices,faces = panel.tessellate(.008,.14)
ref = manifold(tm.Trimesh([v.toTuple() for v in vertices],faces))
assert (ref ^ plate).volume() > .999*panel.Volume()
print('Plate STEP and STL (mm³)', round(panel.Volume(),3),round(mesh.volume,3))

# The manufacturer's STEP has the longer end towards -Z. Flip it so the
# -9.525 face bears on the rear of the 3 mm panel. No gasket or recess.
sv = solid(source).rotate((0,0,0),(1,0,0),180).translate((SMA,0,-9.525-T))
bb = sv.BoundingBox()
assert np.allclose([bb.zmin,bb.zmax,bb.xlen,bb.ylen],[-12.525,5.001,12.7,12.7])
assert any(abs(f.Center().z+T)<1e-6 and f.Area()>110 for f in sv.Faces())
clear(sv,panel,'adapter to plate')
hardware = {'SMA':save('SMA',sv)}


def screw(x,y):
    # Low button head, Ø4.7 maximum by 1.30. Full cap cylinder for fit.
    head = (cq.Workplane('XY',origin=(x,y,0)).circle(2.35).extrude(1.3)
            .edges('>Z').fillet(.90).val())
    key = cq.Workplane('XY',origin=(x,y,.45)).polygon(6,3/np.sqrt(3)).extrude(1).val()
    return cylinder(x,y,2.5,-8,0).fuse(head.cut(key))


def nut(x,y):
    # M2.5, 5 across flats by 2. One flat faces the SMA barrel.
    z = -T-1.651
    body = cq.Workplane('XY',origin=(x,y,z-2)).polygon(6,10/np.sqrt(3)).extrude(2).val()
    angle = 15 if (x-SMA)*y>0 else 45
    return body.rotate((x,y,0),(x,y,1),angle).cut(cylinder(x,y,2.5,z-3,z+1))


screws = cq.Compound.makeCompound([screw(x,y) for x,y in BOLTS])
nuts = cq.Compound.makeCompound([nut(x,y) for x,y in BOLTS])
for name,item in [('screws',screws),('nuts',nuts)]:
    clear(item,sv,name+' to flange')
    clear(item,panel,name+' to panel')
    hardware[name] = save(name,item)
clear(screws,nuts,'threads')
assert -screws.BoundingBox().zmin >= T+1.651+2
for x,y in BOLTS:
    clear(cylinder(x,y,4.7,0,1.3),sv,'button head envelope')

# The original case screws sit flush. Only their threads enter the channels.
corners = []
depth = (3-1.85)/np.tan(np.deg2rad(41))
for x in (-35.01,35.01):
    for y in (-9.51,9.51):
        head = cq.Solid.makeCone(1.75,2.9,depth,(x,y,-depth))
        for angle in [0,90]:
            slot = cq.Workplane('XY',origin=(x,y,-.55)).rect(.62,3.8).extrude(1).val()
            head = head.cut(slot.rotate((x,y,0),(x,y,1),angle))
        corners.append(head.fuse(cylinder(x,y,3.5,-12.7,-depth)))
case_screws = cq.Compound.makeCompound(corners)
for item in (sv,panel,nuts,screws):
    clear(item,case_screws,'case screw')
save('corners',case_screws)

# Same bezel and extrusion datums as variants/tracker/verify.py.
case = {}
for name,shift in [('bezel',0),('extrusion_120mm',-60)]:
    body = tm.load(models/f'hammond1455J_{name}.stl').apply_translation([0,0,shift-1.4-T])
    case[name] = m = manifold(body)
    assert (plate ^ m).volume() < 1e-4
    for part,obj in hardware.items():
        gap = m.min_gap(obj,10)
        print(part,'to',name,round(gap,3),'mm')
        assert gap > .4, (name,part,gap)
for name,x in [('n_bulkhead',N),('cazn_E10',0),('cazn_E10_cap',0)]:
    for part in tm.load(models/(name+'.glb')).geometry.values():
        if name.endswith('_cap'):
            part.apply_transform(tm.transformations.rotation_matrix(-np.pi/2,[0,0,1]))
        obj = manifold(part.apply_translation([x,0,0]))
        for target in [plate,*case.values(),*hardware.values()]:
            assert abs((obj ^ target).volume()) < 1e-4, name

# TS.16 is a surface model. Use Tracker's dielectric datum and a full-turn
# cylinder to bound the antenna. Thread engagement still needs a bench test.
ts = tm.load(ASSETS/'files/tracker/taoglas_ts16.stl')
radius = 13.64
assert np.linalg.norm(ts.vertices[:,:2],axis=1).max() < radius
assert abs(ts.bounds[0,2]) < .001
seat = bb.zmax-3.55
assert seat > 1.30
sweep = cylinder(SMA,0,2*radius,seat,seat+ts.extents[2])
for obj in (screws,case_screws,panel):
    clear(sweep,obj,'GNSS antenna')
print('GNSS seal datum',round(seat,3),'mm, minimum head clearance',round(seat-1.30,3),'mm')
for name,r in [('cap',10.6),('turning tab',11.85),('USB nut',11.25)]:
    gap = SMA-radius-r
    print(name,'to GNSS sweep',round(gap,2),'mm')
    assert gap > 1
print('Nominal Tracker rear mount passed')
