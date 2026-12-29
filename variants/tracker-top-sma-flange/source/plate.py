"""OW-1455J-211. Only the GNSS cutout changes from Tracker Rev C.
Dimensions in mm, outside face at Z=0, +Z towards the antennas.
"""
from pathlib import Path
import cadquery as cq

HERE = Path(__file__).resolve().parents[1]
ASSETS = HERE.parents[1] / 'assets'
REV_C = ASSETS / 'files/tracker/hammond1455J_tracker_top.step'
STEM = HERE / 'files/hammond1455J_tracker_top_SMA-flange'
T, N, SMA = 3.0, -24.0, 26.5
PITCH = 8.64
BOLTS = [(SMA+i*PITCH/2, j*PITCH/2) for i in (-1,1) for j in (-1,1)]


def cylinder(x, y, d, z, end):
    return cq.Solid.makeCylinder(d/2, end-z, (x,y,z))


def build():
    body = cq.importers.importStep(str(REV_C)).val()
    # The round opening removes both the old bore and its anti-rotation flat.
    tools = [cylinder(SMA,0,6.6,-T-1,1)]
    tools.extend(cylinder(x,y,2.7,-T-1,1) for x,y in BOLTS)
    part = body.cut(*tools).clean()
    assert len(part.Solids()) == 1 and part.isValid()
    return part.Solids()[0]


if __name__ == '__main__':
    STEM.parent.mkdir(exist_ok=True)
    top = build()
    path = STEM.with_suffix('.step')
    top.exportStep(str(path))
    path.write_text(''.join(line.rstrip()+'\n' for line in path.read_text().splitlines()))
    top.rotate((0,0,0), (1,0,0), 180).exportStl(
        str(STEM.with_suffix('.stl')), tolerance=.008, angularTolerance=.14, relative=False)
    print('211 volume (mm³)', round(top.Volume(),3))
