"""LoRa variant, bottom USB-C in a hex well: the bottom end plate, and the parts for the 3D views.
The main build's CAZN E10T socket and nut sit at the bottom of a hex well, the nut's own shape for the full depth, and a
new slotted cap closes it 0.5 mm under the face. Box coordinates: x across (seen from outside), y up, z out of the box;
plate inner face z 1.4, outer face 4.4.
CAZN parts from CAZN's drawings (as in the main build's models): 5/8"-27 UNS thread, 9.8 mm from the panel face to the
thread end (a 3 mm panel), 20 AF nut 3.5 thick, flange 20.5 x 2 with a ~1 mm gasket.
Writes, from this folder:
  ../files/hammond1455J_endplate_bottom_CAZN-hex.stl   the plate, outside face down, y mirrored like the other plates
  ../models/                                            the plate and the parts in box coordinates, for scene.html
Needs numpy, trimesh and manifold3d (pip install numpy trimesh manifold3d). Run: python3 plate.py"""
import os, sys, json, struct, numpy as np, trimesh
from manifold3d import Manifold, CrossSection, JoinType, set_circular_segments
set_circular_segments(96)
HERE = os.path.dirname(os.path.abspath(__file__))
MODELS, FILES = os.path.join(HERE, '..', 'models'), os.path.join(HERE, '..', 'files')
HAMMOND = os.path.join(HERE, '..', '..', '..', 'assets', 'mockups', 'models')
def rrect(w, h, r, z0, z1, x=0, y=0):
    r = min(r, w / 2 - 1e-3, h / 2 - 1e-3)
    cs = CrossSection.square((w - 2 * r, h - 2 * r), True).offset(r, JoinType.Round, circular_segments=48)
    return cs.extrude(z1 - z0).translate((x, y, z0))
def cyl(r, z0, z1, x=0, y=0, seg=96, r1=None): return Manifold.cylinder(z1 - z0, r, r if r1 is None else r1, seg).translate((x, y, z0))
def hexagon(af, z0, z1, corners_on_y=True, chamfer=None):
    rc = af / np.sqrt(3); a0 = np.pi / 2 if corners_on_y else 0
    h = CrossSection([[(rc * np.cos(a0 + np.pi / 3 * i), rc * np.sin(a0 + np.pi / 3 * i)) for i in range(6)]]).extrude(z1 - z0).translate((0, 0, z0))
    if chamfer: h = h ^ cyl(chamfer, z0, z1)
    return h
def stadium(w, h): return CrossSection.square((w - h, h), True) + CrossSection.circle(h / 2, 48).translate((-(w - h) / 2, 0)) + CrossSection.circle(h / 2, 48).translate(((w - h) / 2, 0))
def thread(r, pitch, z0, z1, seg=96):
    prof, z = [(0, z1)], z1
    while z - pitch > z0: prof += [(r, z), (r - .45 * pitch, z - pitch / 2)]; z -= pitch
    prof += [(r, z), (r, z0), (0, z0)]
    cs = CrossSection([prof])
    if cs.area() <= 0: cs = CrossSection([prof[::-1]])
    return Manifold.revolve(cs, seg)
def flat_cut(f, z0=-60, z1=60): return Manifold.cube((60, 30, z1 - z0)).translate((-30, f, z0))
def tm(m):
    t = m.to_mesh(); return trimesh.Trimesh(np.asarray(t.vert_properties)[:, :3], np.asarray(t.tri_verts))
def write(path, m):
    m = tm(m) if isinstance(m, Manifold) else m
    V = np.asarray(m.vertices, float); F = np.asarray(m.faces)
    A, B, C = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    n = np.cross(B - A, C - A); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    with open(path, 'wb') as fh:
        fh.write(b'openworks bottom plate CAZN'.ljust(80, b' ')); fh.write(struct.pack('<I', len(F)))
        for k in range(len(F)): fh.write(struct.pack('<12fH', *n[k], *A[k], *B[k], *C[k], 0))


Z0, OUTER = 1.4, 4.4
TE = 9.8                                # CAZN: thread end above the panel face (a 3 mm panel)
NUT_T = 3.5
CZ0, CAP_H = 4.9, 9.0                   # new cap: skirt 4.9 above the panel face, 9 mm tall
GASK_T = 1.0                            # flat gasket in the cap, on the thread's end face
CAP_R = 9.5                             # cap 19.0 across
SLOT_W, SLOT_D = 2.6, 1.6               # coin slot: takes coins up to 2.4 mm thick
RECESS = 0.5
ZF = OUTER - RECESS - (CZ0 + CAP_H)     # panel (floor) outer face
ZB = ZF - 3.0
HEX_AF = 20.6                           # well: nut 20 AF + 0.3 per side, the full depth; cap 19.0 turns inside it
CUP_AF = 23.7                           # cup outside, flats on +-y; the box is 24.0 inside
HOLE_R = 8.05
TH = 15.875 / 2
print(f'floor outer face z {ZF:.2f}, gasket seat z {ZB:.2f}, well depth {OUTER - ZF:.2f}, cap top solid {CZ0 + CAP_H - TE - GASK_T:.2f}')

def plate_base():
    p = rrect(77.9, 26.9, 4.0, Z0, OUTER)
    k = np.tan(np.radians(41)); zc = OUTER - (3.0 - 1.85) / k
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 35.01, sy * 9.51
            p -= cyl(1.85, Z0 - 1, OUTER + 1, x, y)
            p -= Manifold.cylinder(OUTER + .5 - zc, 1.85, 1.85 + k * (OUTER + .5 - zc), 96).translate((x, y, zc))
    return p
p = plate_base() + hexagon(CUP_AF, ZB, Z0 + .01, corners_on_y=False)
p = p - hexagon(HEX_AF, ZF, OUTER + 1, corners_on_y=False) - cyl(HOLE_R, ZB - 1, ZF + .1)
# 0.6 mm chamfer round the hex at the face
p = p - Manifold.batch_hull([hexagon(HEX_AF + 1.2, OUTER, OUTER + .01, corners_on_y=False), hexagon(HEX_AF, OUTER - .6, OUTER - .59, corners_on_y=False)])
write(f'{MODELS}/plate_CAZN_hex.stl', p)
pp = p.translate((0, 0, -OUTER)).mirror((0, 0, 1)).mirror((0, 1, 0))
write(f'{FILES}/hammond1455J_endplate_bottom_CAZN-hex.stl', pp)
print('plate volume', round(p.volume(), 1), 'print bounds', [round(v, 2) for v in pp.bounding_box()])

mv = lambda m: m.translate((0, 0, ZF))
sock = thread(TH - .02, 25.4 / 27, -3.0, TE) - flat_cut(7.05) - cyl(6.1, TE - 1.0, TE + .1)
mouth = stadium(8.4, 2.6).extrude(9).translate((0, 0, TE - 8.9))
sock = sock - mouth + cyl(10.25, -6.0, -4.0) + cyl(8.8, -10.4, -6.0)
shell = stadium(8.4, 2.6).extrude(5.6).translate((0, 0, TE - 6.6)) - stadium(7.9, 2.1).extrude(6).translate((0, 0, TE - 6.8))
tongue = Manifold.cube((6.6, .7, 4.6), True).translate((0, 0, TE - 4.9 - 1.0))
gasket = cyl(10.0, -4.0, -3.0) - cyl(8.1, -4.1, -2.9)
stiff = Manifold.cube((8.5, .8, 4.5), True).translate((0, 0, -10.4 - 2.25))
fpc = Manifold.cube((8.0, .2, 14.0), True).translate((0, 0, -10.4 - 4.5 - 7.0))
nut = hexagon(20.0, 0, NUT_T, corners_on_y=False, chamfer=11.25) - cyl(TH + .05, -.1, NUT_T + .1)
# the new cap: plain cylinder, 0.4 mm chamfers, internal 5/8"-27 thread (drawn as its minor bore), flat gasket on the
# thread end, a coin slot across the top
CT = CZ0 + CAP_H
cap = Manifold.batch_hull([cyl(CAP_R - .4, CZ0, CZ0 + .01), cyl(CAP_R, CZ0 + .4, CT - .4), cyl(CAP_R - .4, CT - .01, CT)])
cap = cap - cyl(TH - .45 * 25.4 / 27, CZ0 - .1, TE + GASK_T) - cyl(TH + .05, CZ0 - .1, TE - .3)
for k in range(5):                                                   # thread crests inside, for the look
    z = CZ0 + .6 + k * 25.4 / 27
    cap = cap + (cyl(TH + .06, z, z + .35) - cyl(TH - .45 * 25.4 / 27, z - .1, z + .45))
slot = Manifold.cube((2 * CAP_R + 2, SLOT_W, SLOT_D + 1), True).translate((0, 0, CT - SLOT_D + (SLOT_D + 1) / 2))
cap = cap - slot
seal = cyl(TH, TE, TE + GASK_T, seg=64) - cyl(4.2, TE - .1, TE + GASK_T + .1, seg=48)
json.dump({'ZF': ZF, 'ZB': ZB, 'HEX_AF': HEX_AF, 'CUP_AF': CUP_AF, 'NUT_T': NUT_T, 'CZ0': CZ0, 'CAP_H': CAP_H, 'TE': TE, 'CAP_R': CAP_R,
           'SLOT_W': SLOT_W, 'SLOT_D': SLOT_D}, open(f'{MODELS}/dims.json', 'w'), indent=1)
parts = {'sock': sock, 'shell': shell, 'tongue': tongue, 'gasket': gasket, 'stiff': stiff, 'fpc': fpc, 'nut': nut, 'cap': cap, 'seal': seal}
for k, m in parts.items(): write(f'{MODELS}/cazn_{k}.stl', mv(m))
# a 1 euro coin: 23.25 x 2.33, outer ring and centre
coin_r = cyl(11.625, -1.165, 1.165) - cyl(8.0, -2, 2); coin_c = cyl(8.0, -1.165, 1.165)
write(f'{MODELS}/coin_ring.stl', coin_r); write(f'{MODELS}/coin_centre.stl', coin_c)

def inter(a, b): return round((a ^ b).volume(), 3)
print('overlap with the plate (mm3): socket', inter(p, mv(sock)), 'gasket', inter(p, mv(gasket)), 'nut', inter(p, mv(nut)), 'cap', inter(p, mv(cap)),
      ' cap vs socket (the two threads meeting)', inter(mv(cap), mv(sock)), ' cap vs nut', inter(mv(cap), mv(nut)), ' seal vs socket', inter(mv(seal), mv(sock)))
# the nut goes in from outside: lower it down the well to its seat
path = [round(inter(p, nut.translate((0, 0, z))), 3) for z in np.arange(ZF, OUTER + .01, .5)]
print('nut lowered from the face to the floor: largest overlap with the plate', max(path), 'mm3')
print('cap r', CAP_R, 'vs well inscribed r', HEX_AF / 2, '-> clearance', round(HEX_AF / 2 - CAP_R, 2), '; nut corners 11.25 vs well flats', HEX_AF / 2)
print('cup outside: flats +-', CUP_AF / 2, 'corners +-', round(CUP_AF / np.sqrt(3), 2), '; walls', round((CUP_AF - HEX_AF) / 2, 2))
ext = trimesh.load(os.path.join(HAMMOND, 'hammond1455J_extrusion_120mm.stl')); ext.apply_translation((0, 0, -60))
bez = trimesh.load(os.path.join(HAMMOND, 'hammond1455J_bezel.stl'))
pts = tm(p).sample(40000)
print('plate surface points inside the extrusion:', int(ext.contains(pts).sum()), ' inside the bezel:', int(bez.contains(pts).sum()))
print('thread end z', round(ZF + TE, 2), 'cap top z', round(ZF + CT, 2), 'nut top z', round(ZF + NUT_T, 2), 'cap skirt z', round(ZF + CZ0, 2))
