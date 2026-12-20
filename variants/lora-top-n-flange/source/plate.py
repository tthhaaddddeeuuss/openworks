"""LoRa variant, top plate with a 4-hole square-flange N jack (IMS 198.62.2218.095): the top end plate, the gasket, and the
parts for the 3D views.
Starts from the main build's printed top plate (assets/files/lora/) and changes only the antenna end:
  - the old N D-hole (x -22.8) is filled; the jack sits 1 mm further in, at x -21.8, so that the nut on its lower outer
    screw clears the lip of the box's corner-screw channel whichever way the nut ends up turned (0.8 mm needed);
  - a 4.3 mm hole takes the jack's extended dielectric (IMS: 4.1 mm panel hole, dielectric 4 mm);
  - the flange's 12.7 mm hole square gets four 3.4 mm through-holes for M3 x 10 screws with nuts inside, the lower
    inner nut clamping the solder tag that grounds the cable's braid;
  - the four corner holes and their countersinks stay as in the main build.
The jack is drawn from IMS's drawing and product picture: flange 17.5 mm square, 2 mm thick, 3.1 mm holes on 12.7 mm;
5/8"-24 UNEF thread; 18.7 mm from the flange's back face to the front; 26 mm overall; behind the flange a 4 mm
dielectric (taken as 5 mm long) and a 1.3 mm solder pin. The front interface is approximate.
Box coordinates: x across (seen from outside), y up, z out; plate inner face z 1.4, outer face 4.4.
Writes, from this folder:
  ../files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl   the plate, outside face down, y mirrored like the other plates
  ../files/N-flange_gasket_TPU_1mm.stl                           a 1 mm gasket for under the flange
  ../models/                                                     the plate and the parts in box coordinates, for scene.html,
                                                                 and the jack on its own (IMS_198.62.2218.095_N_jack.stl)
Needs numpy, scipy, trimesh, rtree and manifold3d (pip install numpy scipy trimesh rtree manifold3d). Run: python3 plate.py"""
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
def chamfered(w, c, z0, z1, x=0, y=0):                # a square with 45 deg corner chamfers of leg c
    h = w / 2
    pts = [(h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c), (-h + c, -h)]
    return CrossSection([pts]).extrude(z1 - z0).translate((x, y, z0))
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def from_tm(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
def tm(m):
    k = m.to_mesh(); return trimesh.Trimesh(np.asarray(k.vert_properties)[:, :3], np.asarray(k.tri_verts))
def write(path, m, name='openworks top plate N flange'):
    t = tm(m) if isinstance(m, Manifold) else m
    V, F = np.asarray(t.vertices, float), np.asarray(t.faces)
    A, B, C = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    n = np.cross(B - A, C - A); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    with open(path, 'wb') as fh:
        fh.write(name.encode().ljust(80, b' ')); fh.write(struct.pack('<I', len(F)))
        for k in range(len(F)): fh.write(struct.pack('<12fH', *n[k], *A[k], *B[k], *C[k], 0))

Z0, OUTER = 1.4, 4.4
T = OUTER - Z0
SCREW_X, SCREW_Y, CSK_R = -35.01, 9.51, 2.955       # the box's corner screws and their countersinks, as in the main build
OLD_NX = -22.8                                      # the main build's N position
NX, NY = OLD_NX + 1.0, 0.0                          # 1 mm in, so every nut clears the box's corner-screw channel
FLANGE, SPACING, FL_T, FL_HOLE_R, FL_CH = 17.5, 12.7, 2.0, 1.55, 1.2   # IMS drawing; corner chamfer from the picture
FRONT, REAR_DIEL, REAR_ALL = 18.7, 5.0, 26.0 - 18.7  # flange back face to the front; dielectric; dielectric + pin
DIEL_R, PIN_R = 2.0, 0.65
HOLE_R = 2.15                                       # 4.3 mm for the 4 mm dielectric (IMS: 4.1 in metal)
THRU_R = 1.7                                        # M3 clearance
GASK_T = 1.0
OUTER_PAIR = [(NX - SPACING / 2, s * SPACING / 2) for s in (-1, 1)]   # through, nuts inside
INNER_PAIR = [(NX + SPACING / 2, s * SPACING / 2) for s in (-1, 1)]   # through, nuts inside; the lower one holds the tag

# ---------- the plate, in print coordinates (outside face at z 0, y mirrored; every new hole is symmetric in y) ----------
orig = from_tm(trimesh.load(SRC))
assert orig.status().name == 'NoError', orig.status()
p = orig + cyl(8.6, 0, T, OLD_NX, 0)                                # fill the old D-hole
p = p ^ rrect(77.9, 26.9, 4.0, -1, T + 1)                           # trim the fill to the plate outline
p = p - cyl(HOLE_R, -1, T + 1, NX, NY)
for x, y in OUTER_PAIR + INNER_PAIR: p = p - cyl(THRU_R, -1, T + 1, x, y, 48)
os.makedirs(FILES, exist_ok=True); os.makedirs(MODELS, exist_ok=True)
write(f'{FILES}/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl', p)

g = chamfered(FLANGE, FL_CH, 0, GASK_T) - cyl(HOLE_R, -1, 2)
for x in (-1, 1):
    for y in (-1, 1): g = g - cyl(1.6, -1, 2, x * SPACING / 2, y * SPACING / 2, 48)
write(f'{FILES}/N-flange_gasket_TPU_1mm.stl', g, 'N flange gasket 17.5 sq 1 mm TPU')

# ---------- box coordinates: turn the plate over (180 deg about x) and lift its outside face to z 4.4 ----------
pb = p.rotate((180, 0, 0)).translate((0, 0, OUTER))
write(f'{MODELS}/plate_N_flange.stl', pb)
ZG = OUTER + GASK_T                                  # the flange's back face, on the gasket
ZF = ZG + FL_T                                       # the flange's front face
ZE = ZG + FRONT                                      # the jack's front end
gasket = g.translate((NX, NY, OUTER))

# The jack, from the drawing (side view scaled from the 26 mm overall length): neck 12.2 mm across to 8.6 mm in front
# of the flange, the 5/8"-24 thread (rings at the 1.058 mm pitch) to 2.1 mm short of the front, then a plain lead ring.
ZT0, ZT1 = ZF + 8.6, ZE - 2.1
PITCH, MAJ, MIN = 25.4 / 24, 15.875 / 2, 15.875 / 2 - .6
body = chamfered(FLANGE, FL_CH, ZG, ZF, NX, NY)
for x in (-1, 1):
    for y in (-1, 1): body = body - cyl(FL_HOLE_R, ZG - 1, ZF + 1, NX + x * SPACING / 2, NY + y * SPACING / 2, 48)
body = body + cyl(6.1, ZF - .1, ZT0 + .1, NX, NY)
z = ZT0
while z < ZT1 - 1e-6:                                # thread: a V ring per pitch
    h = min(PITCH, ZT1 - z) / 2
    body = body + cyl(MIN, z, z + h, NX, NY, SEG, MAJ) + cyl(MAJ, z + h, z + 2 * h, NX, NY, SEG, MIN)
    z += PITCH
body = body + cyl(MIN, ZT1 - .05, ZT1 + .3, NX, NY) + cyl(7.65, ZT1 + .3, ZE - .6, NX, NY) + cyl(7.65, ZE - .6, ZE, NX, NY, SEG, 7.05)
# the N female interface, approximate: a chamfered mouth, the outer conductor's bore, the insulator and the slotted socket
body = body - cyl(5.0, ZE - .7, ZE + .1, NX, NY, SEG, 5.8) - cyl(5.0, ZE - 6.5, ZE - .6, NX, NY)
body = body - cyl(4.1, ZE - 9, ZE - 6.4, NX, NY)
ptfe = cyl(4.1, ZE - 9, ZE - 8.2, NX, NY) + cyl(DIEL_R, ZG - REAR_DIEL, ZG + .05, NX, NY, 48)    # front insulator; rear dielectric
sock = cyl(1.35, ZE - 8.2, ZE - 4.2, NX, NY, 48) - cyl(.85, ZE - 6, ZE - 4, NX, NY, 32)
for a in (0, 90):
    sock = sock - box(-.18, .18, -2, 2, ZE - 6, ZE - 4).rotate((0, 0, a)).translate((NX, NY, 0))
pin = sock + cyl(PIN_R, ZG - REAR_ALL + .3, ZG - REAR_DIEL + .05, NX, NY, 32) + cyl(.35, ZG - REAR_ALL, ZG - REAR_ALL + .3, NX, NY, 32, PIN_R)

def m3(x, y, L):                                     # M3 pan head with a cross recess, head on the flange
    s = cyl(2.75, ZF, ZF + 1.65, x, y, 48) + cyl(1.5, ZF - L, ZF, x, y, 32)
    for a in (0, 90): s = s - box(-.3, .3, -1.6, 1.6, ZF + 1.0, ZF + 2).rotate((0, 0, a)).translate((x, y, 0))
    return s
L_IN = 10.0                                          # flange 2 + gasket 1 + plate 3 + tag .5 + nut 2.4 = 8.9
screws = Manifold()
for x, y in OUTER_PAIR + INNER_PAIR: screws = screws + m3(x, y, L_IN)
TAG_T = .5
TX, TY = INNER_PAIR[0]                               # the lower inner screw (y -6.35)
def hexnut(x, y, z0, z1):
    return CrossSection.circle(5.5 / np.sqrt(3), 6).extrude(z1 - z0).rotate((0, 0, 30)).translate((x, y, z0)) - cyl(1.5, z0 - 1, z1 + 1, x, y, 24)
nuts = hexnut(TX, TY, Z0 - TAG_T - 2.4, Z0 - TAG_T)
for x, y in OUTER_PAIR + INNER_PAIR[1:]: nuts = nuts + hexnut(x, y, Z0 - 2.4, Z0)
# Solder tag: an M3 ring under the nut, its tab toward the pin, bent down into the box so the braid is soldered off the plastic.
d = np.array([NX - TX, NY - TY]); d /= np.linalg.norm(d); ang = np.degrees(np.arctan2(d[1], d[0]))
TAB_FLAT, TAB_DOWN = 4.6, 3.6
tag = cyl(3.1, Z0 - TAG_T, Z0, 0, 0, 48) + box(0, TAB_FLAT, -1.3, 1.3, Z0 - TAG_T, Z0) + box(TAB_FLAT - TAG_T, TAB_FLAT, -1.3, 1.3, Z0 - TAG_T - TAB_DOWN, Z0)
tag = tag - cyl(1.65, Z0 - 2, Z0 + 1, 0, 0, 32) - Manifold.cylinder(2, .55, .55, 24).rotate((0, 90, 0)).translate((TAB_FLAT - 1, 0, Z0 - TAG_T - TAB_DOWN + 1.4))
tag = tag.rotate((0, 0, ang)).translate((TX, TY, 0))
TAG_END = [TX + d[0] * (TAB_FLAT - TAG_T / 2), TY + d[1] * (TAB_FLAT - TAG_T / 2), Z0 - TAG_T - TAB_DOWN + 1.4]   # the solder hole

def csk6(x, y):                                      # the main build's #6 x 1/2" flat head, flush with the face
    s = cyl(1.75, OUTER - 1.6, OUTER, x, y, 48, 2.75) + cyl(1.75, OUTER - 12.7, OUTER - 1.6, x, y, 32)
    for a in (0, 90): s = s - box(-.3, .3, -1.8, 1.8, OUTER - .5, OUTER + 1).rotate((0, 0, a)).translate((x, y, 0))
    return s
boxscrews = Manifold()
for x in (-1, 1):
    for y in (-1, 1): boxscrews = boxscrews + csk6(x * -SCREW_X, y * SCREW_Y)

parts = {'gasket': gasket, 'jack': body, 'ptfe': ptfe, 'pin': pin, 'screws': screws, 'nuts': nuts,
         'tag': tag, 'boxscrews': boxscrews}
for f in os.listdir(MODELS):
    if (f.startswith('n_') or f.startswith('IMS_')) and f.endswith('.stl'): os.remove(os.path.join(MODELS, f))   # parts of earlier drafts
for k, m in parts.items(): write(f'{MODELS}/n_{k}.stl', m, 'openworks N flange ' + k)
# the jack on its own, in its own coordinates: axis on z, the flange's back face (the panel face) at z 0, the front at +z
write(f'{MODELS}/IMS_198.62.2218.095_N_jack.stl', (body + ptfe + pin).translate((-NX, -NY, -ZG)), 'IMS 198.62.2218.095 N jack (drawn)')
json.dump({'NX': NX, 'NY': NY, 'Z0': Z0, 'OUTER': OUTER, 'ZG': ZG, 'ZF': ZF, 'ZE': ZE, 'FLANGE': FLANGE, 'SPACING': SPACING,
           'SCREW_X': SCREW_X, 'SCREW_Y': SCREW_Y, 'OUTER_PAIR': OUTER_PAIR, 'INNER_PAIR': INNER_PAIR, 'HOLE_R': HOLE_R,
           'PIN_END': ZG - REAR_ALL, 'DIEL_END': ZG - REAR_DIEL, 'TAG_END': [round(v, 3) for v in TAG_END]},
          open(f'{MODELS}/dims.json', 'w'), indent=1)

# ---------- checks ----------
print('plate', p.status().name, 'genus', p.genus(), 'volume', round(p.volume(), 1), 'was', round(orig.volume(), 1),
      'print bounds', [round(v, 2) for v in p.bounding_box()])
print(f'flange x {NX - FLANGE / 2:.2f}..{NX + FLANGE / 2:.2f}, y +-{FLANGE / 2:.2f}; left countersinks reach x {SCREW_X + CSK_R:.2f},'
      f' {NX - FLANGE / 2 - (SCREW_X + CSK_R):.2f} mm short of the flange')
for x, y in OUTER_PAIR:
    print(f'outer hole ({x:.2f}, {y:+.2f}): to the plate edge {13.45 - abs(y) - THRU_R:.2f}, to the corner countersink'
          f' {np.hypot(x - SCREW_X, abs(y) - SCREW_Y) - THRU_R - CSK_R:.2f}, to the dielectric hole {np.hypot(x - NX, y) - THRU_R - HOLE_R:.2f}')
for x, y in INNER_PAIR:
    print(f'through-hole ({x:.2f}, {y:+.2f}): to the switch pocket (r 7.25) {np.hypot(x, y) - 7.25 - THRU_R:.2f}, to the dielectric hole'
          f' {np.hypot(x - NX, y) - THRU_R - HOLE_R:.2f}; nut corner to the switch body (x -6.41) {-6.41 - (x + 5.5 / np.sqrt(3)):.2f}')
print(f'tag solder hole at ({TAG_END[0]:.2f}, {TAG_END[1]:.2f}, {TAG_END[2]:.2f}); pin {ZG - REAR_ALL:.2f}..{ZG - REAR_DIEL:.2f};'
      f' dielectric out of the inside face by {Z0 - (ZG - REAR_DIEL):.2f} mm')
print(f'knob skirt (r 9.42 at x 0) to the jack thread (r {MAJ:.2f}) {-NX - MAJ - 9.42:.2f}, to the flange {-NX - FLANGE / 2 - 9.42:.2f}')
ext = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_extrusion_120mm.stl'))).translate((0, 0, -60))
bez = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_bezel.stl')))
def glb(n):
    sc = trimesh.load(os.path.join(HAMMOND, n + '.glb')); t = sc.to_geometry() if hasattr(sc, 'to_geometry') else sc
    return from_tm(trimesh.convex.convex_hull(t)).translate((0, 0, OUTER))   # hull: a conservative envelope
sw, usb, knob = glb('grayhill_56SD'), glb('cazn_E10').translate((22.8, 0, 0)), glb('kilo_DDS50')
def inter(a, b): return round((a ^ b).volume(), 3)
for k in ('jack', 'ptfe', 'pin', 'gasket', 'screws', 'nuts', 'tag'):
    print(f'overlap {k:8s} extrusion {inter(parts[k], ext):7.3f}  bezel {inter(parts[k], bez):7.3f}  plate {inter(parts[k], pb):7.3f}'
          f'  switch {inter(parts[k], sw):6.3f}  knob {inter(parts[k], knob):6.3f}  usb {inter(parts[k], usb):6.3f} mm3')
print('box screws vs plate', inter(boxscrews, pb), '(in their countersinks; the main build\'s plate:',
      inter(boxscrews, orig.rotate((180, 0, 0)).translate((0, 0, OUTER))), ')')
print('plate vs extrusion', inter(pb, ext), ' plate vs bezel', inter(pb, bez), '(the main build\'s plate:',
      inter(orig.rotate((180, 0, 0)).translate((0, 0, OUTER)), ext), inter(orig.rotate((180, 0, 0)).translate((0, 0, OUTER)), bez), ')')
# every nut, at every angle it might end up at, against the box (the lower outer one sits nearest its corner-screw channel)
worst = max((hexnut(x, y, Z0 - 2.4, Z0).rotate((0, 0, 0)).translate((-x, -y, 0)).rotate((0, 0, a)).translate((x, y, 0)) ^ ext).volume()
            for x, y in OUTER_PAIR + INNER_PAIR for a in range(0, 60, 5))
print(f'nuts turned 0..55 deg, worst overlap with the extrusion {worst:.3f} mm3')
# the TD.95 on this jack against the knob, mesh to mesh (its model starts at the bulkhead's thread; the IMS jack's front is higher)
from scipy.spatial import cKDTree
def mesh(n):
    sc = trimesh.load(os.path.join(HAMMOND, n + '.glb')); return sc.to_geometry() if hasattr(sc, 'to_geometry') else sc
ant, kn = mesh('taoglas_TD95'), mesh('kilo_DDS50')
pa, _ = trimesh.sample.sample_surface_even(ant, 200000, seed=1); pa = pa[pa[:, 2] < 40]
tree = cKDTree(trimesh.sample.sample_surface_even(kn, 60000, seed=1)[0])
lift = (ZE - OUTER) - 14.4                           # the main build's bulkhead front stands 14.4 above the face
print(f'antenna to knob: {tree.query(pa + [NX, 0, lift])[0].min():.2f} mm (main build {tree.query(pa + [OLD_NX, 0, 0])[0].min():.2f})')
