"""Generate Tracker OW-1455J-114 index 02. Millimetres, front at Z=0, +Z out, X right."""
from pathlib import Path
from math import radians, tan
import cadquery as cq

HERE = Path(__file__).resolve().parent
STEM = HERE.parent / 'files' / 'hammond1455J_endplate_top_N-PWR-SMA'
T = 3.0
N, SW, SMA = -17.65, 4.85, 27.35
SIGNS = (-1, 1)
CORNERS = [(i*35.01, j*9.51) for i in SIGNS for j in SIGNS]
# Both flanges on the outside. Use QAXIAL N-SMA46-01's panel cutout,
# not the Ø3.5 holes on the connector itself. The SMA uses Z029.
MOUNTS = [(N, 12.5, 18.2, 3.6), (SMA, 6.5, 8.6, 2.7)]
CSK = (3 - 1.85) / tan(radians(41))


def bolts(x, pitch):
    return [(x+i*pitch/2, j*pitch/2) for i in SIGNS for j in SIGNS]


def cylinder(x, y, d, z, end):
    return cq.Solid.makeCylinder(d/2, end-z, (x, y, z))


def rounded(x, w, h, r, z, end):
    return (cq.Workplane('XY', origin=(x, 0, z)).rect(w, h)
            .extrude(end-z).edges('|Z').fillet(r).val())


def build():
    body = rounded(0, 77.9, 26.9, 4, -T, 0)
    cuts = []
    for x, y in CORNERS:
        cuts += [cylinder(x, y, 3.7, -T-1, 1),
                 cq.Solid.makeCone(1.85, 3, CSK, (x, y, -CSK))]
    for x, bore, pitch, hole in MOUNTS:
        cuts.append(cylinder(x, 0, bore, -T-1, 1))
        cuts.extend(cylinder(u, v, hole, -T-1, 1) for u, v in bolts(x, pitch))
    # Rev D rotary seat, translated with the two marks.
    cuts.extend([cylinder(SW, 0, 6.6, -T-1, 1),
                 cylinder(SW, 0, 14.5, -T-1, -2)])
    x, y = SW-3.49189, 10.74694
    cuts.append(cylinder(x, y, 2.4, -.6, 1).cut(cylinder(x, y, 1.2, -1, 2)))
    cuts.append(cq.Workplane('XY', origin=(SW, 0, -.6)).polyline([
        (2.78820,9.71383), (3.45394,9.49752), (4.19558,11.78005),
        (3.52984,11.99636)]).close().extrude(1).val())
    panel = body.cut(*cuts).clean()
    assert len(panel.Solids()) == 1 and panel.isValid()
    return panel.Solids()[0]


if __name__ == '__main__':
    assert abs((SW-N)-(SMA-SW)) < 1e-8
    plate = build()
    STEM.parent.mkdir(exist_ok=True)
    target = STEM.with_suffix('.step')
    plate.exportStep(str(target))
    target.write_text(''.join(line.rstrip()+'\n' for line in target.read_text().splitlines()))
    plate.rotate((0,0,0), (1,0,0), 180).exportStl(
        str(STEM.with_suffix('.stl')), tolerance=.008, angularTolerance=.14, relative=False)
    print('114 volume (mm³)', round(plate.Volume(), 3))
