"""LoRa variant, top plate with two 4-hole square-flange SMA jacks (IMS K-2145) either side of the power switch and knob:
the top end plate, the flange gasket and the parts for the 3D views. The cable and its U.FL end are left out.
Starts from the main build's printed top plate (assets/files/lora/) and changes only its two ends:
  - the N D-hole (x -22.8) and the USB-C D-hole (x +22.8) are filled;
  - each jack sits on the same centre, x -22.8 and +22.8, mounted from outside on a 1 mm TPU gasket: its 3.1 mm rear
    barrel and the cable go through a 4.2 mm hole, wide enough to feed the U.FL plug through first;
  - four 2.9 mm holes per jack on the flange's 8.6 mm square, for M2.5 x 8 pan heads with nuts inside;
  - the four corner holes, their countersinks and the switch's hole stay as in the main build.
The jack is the flange mount cable jack of IMS's K-2145 cable assembly (3924.42.2418.01, gold-plated brass, PTFE), from
IMS's drawing od_K-2145: flange 12.7 mm square, 1.6 mm thick, 2.6 mm holes on an 8.6 mm square; 1/4"-36 UNS-2A thread;
7.75 mm from the flange's front face to the front, 16.35 mm overall, so a 7.0 mm rear barrel. The steps along the front
and the barrel's 3.1 mm are measured from its side view (5:1); the corner chamfers (1.4 mm) from its front view.
The mating interface inside the front is approximate (IEC 169-15).
Box coordinates: x across (seen from outside), y up, z out; plate inner face z 1.4, outer face 4.4.
Writes, from this folder:
  ../files/hammond1455J_endplate_top_SMA-PWR-SMA.stl   the plate, outside face down, y mirrored like the other plates
  ../files/hammond1455J_endplate_top_SMA-PWR-SMA_Amphenol.stl   for two front-mounted M55339/28-30002 adapters
  ../files/SMA-flange_gasket_TPU_1mm.stl               a 1 mm gasket for under each flange (print two)
  ../models/                                         the plate and the parts, for scene.html: the jack's parts in the jack's
                                                     own x, y (axis at 0, 0) and the box's z, placed at x +-22.8 by the scene;
                                                     and the jack on its own (IMS_3924.42.2418.01_SMA_jack.stl)
Needs numpy, scipy, trimesh, rtree, shapely and manifold3d. Run: python3 plate.py"""
import os, json, struct, numpy as np, trimesh
from manifold3d import Manifold, Mesh, CrossSection, JoinType
HERE = os.path.dirname(os.path.abspath(__file__))
MODELS, FILES = os.path.join(HERE, '..', 'models'), os.path.join(HERE, '..', 'files')
ROOT = os.path.join(HERE, '..', '..', '..')
SRC = os.path.join(ROOT, 'assets', 'files', 'lora', 'hammond1455J_endplate_D_top_LORA-PWR-USB.stl')
HAMMOND = os.path.join(ROOT, 'assets', 'mockups', 'models')
SEG = 96

def cyl(r, z0, z1, x=0, y=0, seg=SEG, r1=None):
    return Manifold.cylinder(z1 - z0, r, r if r1 is None else r1, seg).translate((x, y, z0))
def rrect(w, h, r, z0, z1, x=0, y=0):
    cs = CrossSection.square((w - 2 * r, h - 2 * r), True).offset(r, JoinType.Round, 2.0, 48)
    return cs.extrude(z1 - z0).translate((x, y, z0))
def chamf_pts(w, c):
    h = w / 2
    return [(h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c), (-h + c, -h)]
def chamfered(w, c, z0, z1, x=0, y=0):                # a square with 45 deg corner chamfers of leg c
    return CrossSection([chamf_pts(w, c)]).extrude(z1 - z0).translate((x, y, z0))
def revolve(rz, seg=SEG): return Manifold.revolve(CrossSection([rz]), seg)
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def from_tm(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
def tm(m):
    k = m.to_mesh(); return trimesh.Trimesh(np.asarray(k.vert_properties)[:, :3], np.asarray(k.tri_verts))
def write(path, m, name='openworks top plate SMA flange'):
    t = tm(m) if isinstance(m, Manifold) else m
    V, F = np.asarray(t.vertices, float), np.asarray(t.faces)
    A, B, C = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    n = np.cross(B - A, C - A); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    with open(path, 'wb') as fh:
        fh.write(name.encode().ljust(80, b' ')); fh.write(struct.pack('<I', len(F)))
        for k in range(len(F)): fh.write(struct.pack('<12fH', *n[k], *A[k], *B[k], *C[k], 0))

Z0, OUTER = 1.4, 4.4
T = OUTER - Z0
SCREW_X, SCREW_Y, CSK_R = 35.01, 9.51, 2.955        # the box's corner screws and their countersinks, as in the main build
OLD_X = 22.8                                        # the main build's N (-) and USB-C (+)
NX = OLD_X                                          # the jacks on the same centres
SIDES = (-1, 1)
# the jack, from the flange's back face (the panel side, local z 0) forward and back
FLANGE, SPACING, FL_T, FL_HOLE_R, FL_CH = 12.7, 8.6, 1.6, 1.3, 1.4
FRONT, OVERALL = 7.75, 16.35
REAR = OVERALL - FRONT - FL_T                        # 7.0
BARREL_R, MAJ = 3.13 / 2, 6.35 / 2
PITCH, MIN = 25.4 / 36, 6.35 / 2 - .38
HOLE_R, THRU_R, GASK_T = 2.1, 1.45, 1.0              # the barrel's hole (passes the U.FL plug), M2.5 clearance, the gasket
PAIRS = [(x * SPACING / 2, y * SPACING / 2) for x in (-1, 1) for y in (-1, 1)]

# ---------- the plate, in print coordinates (outside face at z 0, y mirrored; every new hole is symmetric in y) ----------
orig = from_tm(trimesh.load(SRC))
assert orig.status().name == 'NoError', orig.status()
p = orig
for s in SIDES: p = p + cyl(8.6, 0, T, s * OLD_X, 0)                # fill the two D-holes
p = p ^ rrect(77.9, 26.9, 4.0, -1, T + 1)                          # trim the fill to the plate outline
# Alternative front mount, long SMA barrel through the plate, no IMS gasket.
# Use the SV Microwave drilling dimensions from Tracker drawing 114.
alt = p
for s in SIDES:
    alt = alt - cyl(3.30, -1, T + 1, s * NX)
    for dx in (-4.32, 4.32):
        for dy in (-4.32, 4.32):
            alt = alt - cyl(1.35, -1, T + 1, s * NX + dx, dy, 48)
assert tm(alt).is_volume and tm(alt).euler_number == -28
for s in SIDES:
    p = p - cyl(HOLE_R, -1, T + 1, s * NX, 0)
    for x, y in PAIRS: p = p - cyl(THRU_R, -1, T + 1, s * NX + x, y, 48)
os.makedirs(FILES, exist_ok=True); os.makedirs(MODELS, exist_ok=True)
write(f'{FILES}/hammond1455J_endplate_top_SMA-PWR-SMA_Amphenol.stl', alt)
write(f'{FILES}/hammond1455J_endplate_top_SMA-PWR-SMA.stl', p)
g = chamfered(FLANGE, FL_CH, 0, GASK_T) - cyl(HOLE_R, -1, 2)
for x, y in PAIRS: g = g - cyl(THRU_R, -1, 2, x, y, 48)
write(f'{FILES}/SMA-flange_gasket_TPU_1mm.stl', g, 'SMA flange gasket 12.7 sq 1 mm TPU')

# ---------- box coordinates: turn the plate over (180 deg about x) and lift its outside face to z 4.4 ----------
pb = p.rotate((180, 0, 0)).translate((0, 0, OUTER))
write(f'{MODELS}/plate_SMA.stl', pb)

# The jack in its own frame: axis on z, the flange's back face at z 0, the front at +9.35, the barrel's end at -7.0.
F0 = FL_T
c = .2
outline = [(0, -REAR), (BARREL_R - .2, -REAR), (BARREL_R, -REAR + .2), (BARREL_R, .05),           # rear barrel
           (2.8, .05), (2.8, F0), (3.15, F0), (3.15, F0 + 1.05), (2.7, F0 + 1.05), (2.7, F0 + 1.9),    # collar, undercut
           (MIN, F0 + 1.9), (MIN, F0 + 6.7), (2.7, F0 + 6.7), (2.7, F0 + FRONT - .15), (2.55, F0 + FRONT),  # thread core, lip
           (2.1, F0 + FRONT), (2.1, F0 + 2.0), (0, F0 + 2.0)]
body = revolve(outline)
z = F0 + 1.9
while z < F0 + 6.7 - 1e-6:                           # thread: a V ring per pitch
    h = min(PITCH, F0 + 6.7 - z) / 2
    body = body + cyl(MIN, z, z + h, 0, 0, SEG, MAJ) + cyl(MAJ, z + h, z + 2 * h, 0, 0, SEG, MIN)
    z += PITCH
cham = revolve([(0, F0 + 1.7), (MIN - .05, F0 + 1.7), (MAJ + .1, F0 + 1.9 + .45), (MAJ + .1, F0 + 6.7 - .45), (MIN - .05, F0 + 6.9), (0, F0 + 6.9)])
band = box(-5, 5, -5, 5, F0 + 1.9, F0 + 6.7)
body = (body - band) + ((body ^ band) ^ cham)          # 45 deg ends on the thread
fl = chamfered(FLANGE, FL_CH, 0, FL_T)
for x, y in PAIRS: fl = fl - cyl(FL_HOLE_R, -1, FL_T + 1, x, y, 48)
body = body + (fl - cyl(2.79, -1, FL_T + 1))
# the mating end, approximate: PTFE filling the 4.2 mm bore flush with the front, the slotted socket in it
ptfe = cyl(2.1, F0 + 2.0, F0 + FRONT - .05) - cyl(.6, F0 + 4, F0 + FRONT + 1)
pin = cyl(.6, F0 + 4.0, F0 + FRONT - .15, 0, 0, 32) - cyl(.42, F0 + 5, F0 + FRONT + 1, 0, 0, 24)
for a in (0, 90): pin = pin - box(-.08, .08, -1, 1, F0 + FRONT - 1.6, F0 + FRONT).rotate((0, 0, a))
write(f'{MODELS}/IMS_3924.42.2418.01_SMA_jack.stl', body + ptfe + pin, 'IMS 3924.42.2418.01 SMA jack (drawn)')

# In the box: the flange's back face on the gasket on the plate's face.
ZB = OUTER + GASK_T                                  # the flange's back face
ZF = ZB + FL_T                                       # its front face
def place(m): return m.translate((0, 0, ZB))
jack, ptfe_b, pin_b = place(body), place(ptfe), place(pin)
gasket = g.translate((0, 0, OUTER))
def m25(x, y, L):                                    # M2.5 pan head with a cross recess, head on the flange
    s = cyl(2.25, ZF, ZF + 1.5, x, y, 48) + cyl(1.25, ZF - L, ZF, x, y, 32)
    for a in (0, 90): s = s - box(-.25, .25, -1.3, 1.3, ZF + .9, ZF + 2).rotate((0, 0, a)).translate((x, y, 0))
    return s
L_SCREW = 8.0                                        # flange 1.6 + gasket 1 + plate 3 + nut 2 = 7.6
AF, NUT_T = 5.0, 2.0
def hexnut(x, y, z0, z1, a=30):
    return CrossSection.circle(AF / np.sqrt(3), 6).extrude(z1 - z0).rotate((0, 0, a)).translate((x, y, z0)) - cyl(1.25, z0 - 1, z1 + 1, x, y, 24)
screws, nuts = Manifold(), Manifold()
for x, y in PAIRS: screws = screws + m25(x, y, L_SCREW); nuts = nuts + hexnut(x, y, Z0 - NUT_T, Z0)
def csk6(x, y):                                      # the main build's #6 x 1/2" flat head, flush with the face
    s = cyl(1.75, OUTER - 1.6, OUTER, x, y, 48, 2.75) + cyl(1.75, OUTER - 12.7, OUTER - 1.6, x, y, 32)
    for a in (0, 90): s = s - box(-.3, .3, -1.8, 1.8, OUTER - .5, OUTER + 1).rotate((0, 0, a)).translate((x, y, 0))
    return s
boxscrews = Manifold()
for x in (-1, 1):
    for y in (-1, 1): boxscrews = boxscrews + csk6(x * SCREW_X, y * SCREW_Y)

parts = {'jack': jack, 'ptfe': ptfe_b, 'pin': pin_b, 'gasket': gasket, 'screws': screws, 'nuts': nuts}
for f in os.listdir(MODELS):
    if f.startswith('sma_') and f.endswith('.stl'): os.remove(os.path.join(MODELS, f))
for k, m in parts.items(): write(f'{MODELS}/sma_{k}.stl', m, 'openworks SMA flange ' + k)
write(f'{MODELS}/sma_boxscrews.stl', boxscrews, 'openworks box screws')
ext = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_extrusion_120mm.stl'))).translate((0, 0, -60))
write(f'{MODELS}/sma_box_end.stl', ext ^ box(-45, 45, -20, 20, -6, 1), 'Hammond 1455J extrusion, last 6 mm')
json.dump({'NX': NX, 'Z0': Z0, 'OUTER': OUTER, 'ZB': ZB, 'ZF': ZF, 'FRONT': ZF + FRONT, 'REAR_END': ZB - REAR, 'FLANGE': FLANGE,
           'SPACING': SPACING, 'SCREW_X': SCREW_X, 'SCREW_Y': SCREW_Y, 'THREAD': [ZF + 1.9, ZF + 6.7], 'NUT_T': NUT_T},
          open(f'{MODELS}/dims.json', 'w'), indent=1)

# ---------- checks ----------
print('plate', p.status().name, 'genus', p.genus(), 'volume', round(p.volume(), 1), 'was', round(orig.volume(), 1),
      'print bounds', [round(v, 2) for v in p.bounding_box()])
bez = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_bezel.stl')))
def glb(n):
    sc = trimesh.load(os.path.join(HAMMOND, n + '.glb')); return sc.to_geometry() if hasattr(sc, 'to_geometry') else sc
sw_t, knob_t = glb('grayhill_56SD'), glb('kilo_DDS50')
sw, knob = [from_tm(trimesh.convex.convex_hull(t)).translate((0, 0, OUTER)) for t in (sw_t, knob_t)]   # hulls: conservative
def inter(a, b): return round((a ^ b).volume(), 3)
for s in SIDES:
    for k, m in parts.items():
        m = m.translate((s * NX, 0, 0))
        print(f'{"left " if s < 0 else "right"} {k:7s} overlap: extrusion {inter(m, ext):6.3f}  bezel {inter(m, bez):6.3f}  plate {inter(m, pb):6.3f}'
              f'  switch {inter(m, sw):6.3f}  knob {inter(m, knob):6.3f}  box screws {inter(m, boxscrews):6.3f} mm3')
print('box screws vs plate', inter(boxscrews, pb), '(the main build\'s plate:', inter(boxscrews, orig.rotate((180, 0, 0)).translate((0, 0, OUTER))), ')')
print('plate vs extrusion', inter(pb, ext), ' plate vs bezel', inter(pb, bez))
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from scipy.spatial import cKDTree
def section(m, z):
    k = tm(m).section(plane_origin=(0, 0, z), plane_normal=(0, 0, 1))
    return unary_union(k.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))[0].polygons_full)
E = section(ext, -3.0)
def hex2d(x, y, a):
    r = AF / np.sqrt(3); return Polygon([(x + r * np.cos(np.radians(a + 60 * k)), y + r * np.sin(np.radians(a + 60 * k))) for k in range(6)])
# the nuts sit on the plate's inner face, z -0.6..1.4, partly in the bezel's frame (z 0..1.4) and partly in the box
B = section(bez, .7)
for s in SIDES:
    print(f'{"left " if s < 0 else "right"} nuts at their worst angle: to the box {min(E.distance(hex2d(s * NX + x, y, a)) for x, y in PAIRS for a in range(60)):.2f},'
          f' to the bezel {min(B.distance(hex2d(s * NX + x, y, a)) for x, y in PAIRS for a in range(60)):.2f} mm')
fl2d = Polygon([(NX + a, b) for a, b in chamf_pts(FLANGE, FL_CH)])
csk = [Point(SCREW_X, sy * SCREW_Y).buffer(CSK_R, 64) for sy in (-1, 1)]
print(f'flange and gasket to the corner countersinks (at the face): {min(fl2d.distance(cc) for cc in csk):.2f} mm;'
      f' to the plate\'s edge {13.45 - FLANGE / 2:.2f} mm; screw holes to the barrel hole {np.hypot(SPACING / 2, SPACING / 2) - THRU_R - HOLE_R:.2f} mm')
def pts(m, n=60000): return trimesh.sample.sample_surface_even(tm(m), n, seed=1)[0]
kn_tree, sw_tree = cKDTree(trimesh.sample.sample_surface_even(knob_t, 60000, seed=1)[0] + [0, 0, OUTER]), \
                   cKDTree(trimesh.sample.sample_surface_even(sw_t, 60000, seed=1)[0] + [0, 0, OUTER])
for k in ('jack', 'gasket', 'screws', 'nuts'):
    q = pts(parts[k].translate((-NX, 0, 0)))
    print(f'{k:6s} to the knob {kn_tree.query(q)[0].min():.2f}, to the switch {sw_tree.query(q)[0].min():.2f} mm')
print(f'thread (r {MAJ:.2f}) to the knob skirt (r 9.42): {NX - MAJ - 9.42:.2f} mm; an SMA plug\'s 8 mm hex coupling nut (9.2 across corners):'
      f' {NX - 9.24 / 2 - 9.42:.2f} mm')
print(f'front of the jack {ZF + FRONT - OUTER:.2f} mm out of the face (knob top 18.48); barrel end {Z0 - (ZB - REAR):.2f} mm inside the plate\'s inner face')
