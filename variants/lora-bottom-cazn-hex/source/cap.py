"""Generate the resin fit sample for the CAZN E10T cap. Python 3, mm.
Local +Z runs from the open skirt to the coin face. The STL rotates the
part by 180 degrees about X to leave the thread visible from above.
"""
import json
from math import asin, ceil, cos, dist, sin, sqrt, tau
from pathlib import Path
from struct import pack

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / 'files' / 'CAZN_slotted_cap_5-8-27_UNS.stl'
D = json.loads((HERE / 'models' / 'dims.json').read_text())
R, H = D['CAP_R'], D['CAP_H']
HALF, FLOOR = D['SLOT_W'] / 2, H - D['SLOT_D']
CHAMFER = 0.4
LENGTH = D['TE'] - D['CZ0']
SEAT, BACK = 8.0, LENGTH + 1.0

# Radial offset of the basic 60 degree UN internal form for the first print.
# The opening flares to diameter 16.4. The far end blends into the seat.
P = 25.4 / 27
ALLOWANCE = 0.0625
ROOT = 5 / 16 * 25.4 + ALLOWANCE
DEPTH = 5 * sqrt(3) / 16 * P
MINOR = ROOT - DEPTH
ENTRY, RUNOUT = 8.2, 0.45
assert MINOR < ROOT <= SEAT < ENTRY < R - CHAMFER and BACK < FLOOR
KNOTS = [(-3/8, MINOR), (-1/16, ROOT), (1/16, ROOT), (3/8, MINOR), (5/8, MINOR)]
N = 192


def angles():
    # At either end a profile break may meet the rim between two ordinary
    # samples. Include those points on adjacent surfaces to avoid T-junctions.
    a = asin(HALF / R) / tau
    critical = [a, .5-a, .5+a, 1-a]
    critical += [(z/P - k) % 1 for z in (0, LENGTH) for k, _ in KNOTS[:-1]]
    ordinary = [i/N for i in range(N) if min(abs(i/N - x) for x in critical) > 0.001]
    return sorted(set(ordinary + critical))


def polar(t, r, z):
    return r * cos(t*tau), r * sin(t*tau), z


def polygon(points):
    """Fan a convex patch. Clipping can leave coincident corner points."""
    pts = list(dict.fromkeys(tuple(round(a, 7) for a in v) for v in points))
    for i in range(2, len(pts)):
        yield pts[0], pts[i-1], pts[i]


def band(a, b):
    """Join two matched, closed contours."""
    for i in range(len(a)):
        yield from polygon([a[i-1], a[i], b[i], b[i-1]])


def disk(ring, centre):
    for i in range(len(ring)):
        yield from polygon([centre, ring[i-1], ring[i]])


def clip(points, signed):
    """Keep the non-negative side of a plane in (turns, height, radius)."""
    out = []
    for i, b in enumerate(points):
        a = points[i-1]
        da, db = signed(*a), signed(*b)
        if da * db < 0:
            out.append(tuple(x + (y-x)*da/(da-db) for x, y in zip(a, b)))
        if db >= 0:
            out.append(b)
    return out


def entry(z):
    return ENTRY - (ENTRY - MINOR) * z / RUNOUT


def exit_relief(z):
    return SEAT - (SEAT - MINOR) * (LENGTH-z) / RUNOUT


def bore(ts):
    # Each flat or flank is a planar strip in unwrapped coordinates.
    # z rises by P per positive revolution, a single right-handed start.
    # Split at both relief cones before wrapping the patches onto the bore.
    for a, b in zip(ts, ts[1:] + [1.0]):
        for n in range(-1, ceil(LENGTH/P) + 1):
            for (p, r), (q, s) in zip(KNOTS, KNOTS[1:]):
                patch = [(a, (a+n+p)*P, r), (a, (a+n+q)*P, s),
                         (b, (b+n+q)*P, s), (b, (b+n+p)*P, r)]
                if patch[2][1] <= 0 or patch[0][1] >= LENGTH:
                    continue
                patch = clip(patch, lambda t,z,u: z)
                patch = clip(patch, lambda t,z,u: LENGTH-z)
                for cone in (entry, exit_relief):
                    relief = clip(patch, lambda t,z,u: cone(z)-u)
                    yield from polygon(polar(t, cone(z), z) for t,z,_ in relief)
                    patch = clip(patch, lambda t,z,u: u-cone(z))
                yield from polygon(polar(t, u, z) for t,z,u in patch)


def outside(ts):
    ring = lambda r, z: [polar(t, r, z) for t in ts]
    yield from band(ring(ENTRY, 0), ring(R-CHAMFER, 0))
    yield from band(ring(R-CHAMFER, 0), ring(R, CHAMFER))
    yield from band(ring(R, CHAMFER), ring(R, FLOOR))

    # Above the slot floor each half is a circular segment. Its straight
    # closing chord forms a slot wall. Keep y fixed through the chamfer.
    arcs = {1: [], -1: []}
    for t in ts:
        x, y, z = polar(t, R, FLOOR)
        if abs(y) >= HALF - 1e-8:
            arcs[1 if y > 0 else -1].append(t)
    strip = [p for p in ring(R, FLOOR) if abs(p[1]) <= HALF + 1e-8]
    yield from disk(strip, (0, 0, FLOOR))
    for sign, arc in arcs.items():
        low = [polar(t, R, FLOOR) for t in arc]
        high = [polar(t, R, H-CHAMFER) for t in arc]
        top = [polar(t, R-CHAMFER, H) for t in arc]
        x = sqrt((R-CHAMFER)**2 - HALF**2)
        top[0], top[-1] = (sign*x, sign*HALF, H), (-sign*x, sign*HALF, H)
        yield from band(low, high)
        yield from band(high, top)
        yield from disk(top, (0, sign * R/2, H))


def mesh():
    ts = angles()
    yield from outside(ts)
    yield from bore(ts)
    back = [polar(t, SEAT, BACK) for t in ts]
    yield from band(back, [polar(t, SEAT, LENGTH) for t in ts])
    yield from disk(back[::-1], (0, 0, BACK))


def record(tri):
    a, b, c = [(x, -y, round(H-z, 7)) for x,y,z in tri]
    u, v, w = (j-i for i,j in zip(a,b))
    p, q, r = (j-i for i,j in zip(a,c))
    cross = (v*r-w*q, w*p-u*r, u*q-v*p)
    length = dist(cross, (0,0,0))
    normal = [x/length for x in cross]
    return pack('<12fH', *normal, *a, *b, *c, 0)


if __name__ == '__main__':
    data = b''.join(map(record, mesh()))
    header = b'OpenWorks | CAZN slotted cap | 5/8-27 UNS RH | resin fit sample | mm'
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(pack('<80sI', header, len(data)//50) + data)
    print(OUT.name, len(data)//50, 'facets')
