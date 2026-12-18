"""Bottom end plate for the Amphenol MUSBR-M5C1 (MUSBRM5C1M0: non-locking, vertical PCB mount, rear panel mount) centred on it.
Box coordinates: x across (as seen from outside), y up, z out of the box; plate inner face z = Z0 = 1.4,
outer face z = 4.4. The connector's own frame (its STEP): mating axis +z, nose face at z 2.7, gasket face 0.5,
flange 0..-2, M2.5 holes 18.5 apart; its board sits parallel to the plate on two bosses at z -12.25. It goes in at z_box = z_conn + 1.7, so the nose face is level
with the plate's outer face and the gasket presses on the floor of a 0.8 mm pocket in the plate's inner face.
Writes ../models/plate_MUSBR-M5C1.stl (box coordinates, for the 3D views) and
../files/hammond1455J_endplate_bottom_MUSBR-M5C1.stl (outside face down, y mirrored like the other plates: ready to slice).
Given the connector as STL (python3 step_to_stl.py MUSBRM5C1M0.stp MUSBR-M5C1_raw.stl), also writes the connector in box
coordinates for the 3D views: python3 plate.py MUSBR-M5C1_raw.stl
Needs numpy, trimesh and manifold3d (pip install numpy trimesh manifold3d)."""
import os, sys
import struct, numpy as np, trimesh
from manifold3d import Manifold, CrossSection, JoinType, set_circular_segments
set_circular_segments(96)
T, Z0 = 3.0, 1.4
OUTER = Z0 + T
SHIFT = 1.7                     # connector z -> box z
POCKET = 0.8                    # into the inner face: gasket face at z_conn 0.5 -> 2.2
FLOOR = Z0 + POCKET
def rrect(w, h, r, z0, z1, x=0, y=0):
    r = min(r, w / 2 - 1e-3, h / 2 - 1e-3)
    cs = CrossSection.square((w - 2 * r, h - 2 * r), True).offset(r, JoinType.Round, circular_segments=48)
    return cs.extrude(z1 - z0).translate((x, y, z0))
def cyl(r, z0, z1, x=0, y=0): return Manifold.cylinder(z1 - z0, r, r, 96).translate((x, y, z0))
def plate_base():
    p = rrect(77.9, 26.9, 4.0, Z0, OUTER)
    k = np.tan(np.radians(41)); zc = OUTER - (3.0 - 1.85) / k
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 35.01, sy * 9.51
            p -= cyl(1.85, Z0 - 1, OUTER + 1, x, y)
            p -= Manifold.cylinder(OUTER + .5 - zc, 1.85, 1.85 + k * (OUTER + .5 - zc), 96).translate((x, y, zc))
    return p
p = plate_base()
# pocket for the flange and its gasket (flange 23.5 x 8.8, chamfered corners; 0.2 mm clearance all round)
p -= rrect(23.9, 9.2, 1.0, Z0 - 1, FLOOR)
# nose 10 x 5: Amphenol's recommended cut-out, 10.55 x 5.55 R1.25
p -= rrect(10.55, 5.55, 1.25, FLOOR - 1, OUTER + 1)
# M2.5 panel screws from outside into the flange's threads at x +-9.25: 2.8 clearance, 90 deg countersink to 5.2.
# The countersink stops 1.38 mm short of the cut-out (screw axis to cut-out edge 3.98 mm).
for sx in (-1, 1):
    x = sx * 9.25
    p -= cyl(1.4, Z0 - 1, OUTER + 1, x)
    p -= Manifold.cylinder(1.3 + .01, 1.3, 2.6 + .01, 96).translate((x, 0, OUTER - 1.3))
    p -= cyl(2.6, OUTER, OUTER + 1, x)
def write(path, m):
    t = m.to_mesh(); V = np.asarray(t.vert_properties)[:, :3].astype(float); F = np.asarray(t.tri_verts)
    A, B, C = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    n = np.cross(B - A, C - A); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    with open(path, 'wb') as fh:
        fh.write(b'openworks bottom plate MUSBR'.ljust(80, b' ')); fh.write(struct.pack('<I', len(F)))
        for k in range(len(F)): fh.write(struct.pack('<12fH', *n[k], *A[k], *B[k], *C[k], 0))
HERE = os.path.dirname(os.path.abspath(__file__))
out = lambda *p: os.path.join(HERE, '..', *p)
write(out('models', 'plate_MUSBR-M5C1.stl'), p)
# print orientation: outside face down at z 0, y flipped like the published plates (y_stl = -y)
pp = p.translate((0, 0, -OUTER)).mirror((0, 0, 1)).mirror((0, 1, 0))
write(out('files', 'hammond1455J_endplate_bottom_MUSBR-M5C1.stl'), pp)
print('plate volume', round(p.volume(), 1), 'print bounds', [round(v, 2) for v in pp.bounding_box()])
# the connector in box coordinates, pins tinted separately
if len(sys.argv) < 2: sys.exit()
m = trimesh.load(sys.argv[1])
Vz = m.vertices[m.faces]
pin = np.all(Vz[:, :, 2] < -11.95, axis=1) & np.all(np.abs(Vz[:, :, 0]) < 8.8, axis=1)   # tails and the two shell posts
m.apply_translation((0, 0, SHIFT))
body = m.submesh([np.where(~pin)[0]], append=True); pins = m.submesh([np.where(pin)[0]], append=True)
body.export(out('models', 'MUSBR-M5C1.stl')); pins.export(out('models', 'MUSBR-M5C1_pins.stl'))
print('connector z', np.round(m.bounds[:, 2], 2), 'pins faces', pin.sum())
