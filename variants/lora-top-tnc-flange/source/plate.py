"""LoRa variant, top plate with two 4-hole square-flange TNC jacks (IMS K-2601) either side of the power switch and knob:
the top end plate and the parts for the 3D views. The cable and its U.FL end are left out.
Starts from the main build's printed top plate (assets/files/lora/) and changes only its two ends:
  - the N D-hole (x -22.8) and the USB-C D-hole (x +22.8) are filled;
  - each jack goes in from inside, 1.3 mm nearer the middle than the old holes (x -21.5 and +21.5), so that its flange
    clears the lip of the box's corner-screw channel by 1.0 mm and the nuts behind it by 0.47 mm whichever way they end up
    turned (at +-22.0 a nut turned the wrong way would all but touch);
  - an 11.6 mm hole takes the jack's 11.0 mm shoulder and 7/16"-28 thread, with a 12.4 mm counterbore 2 mm deep on the
    inside face for the O-ring, which is squeezed 0.3 mm into it;
  - four 3.4 mm holes per jack on the flange's 12.7 mm square, for M3 x 10 pan heads from outside and nuts behind the flange;
  - the four corner holes, their countersinks and the switch's hole stay as in the main build.
The jack is the TNC flange cable jack of IMS's K-2601 cable assembly (4636.02.2319.045, O-ring AGK-2952), measured from the
side view of IMS's drawing od_K-2601, which is at 2:1 (its thread measures 11.13 mm across: 7/16"-28 is 11.11):
from the flange's front face, a 9 x 2 mm O-ring on a 2 mm groove, an 11.0 mm shoulder 2 mm long, a 9.65 mm body to 10.1,
the 7/16"-28 thread to 15.0, a 9.65 mm nose to the front at 17.0; the flange 17.5 mm square (corner chamfers 1.3) and
2.7 mm thick; behind it a 10.0 mm body 3.3 mm long and the cable's crimp ferrule, 3.5 mm for 2.9 then 3.1 mm for 7.0.
The flange's holes are not dimensioned; 3.1 mm on a 12.7 mm square is assumed, as on IMS's other 17.5 mm flanges.
The mating interface inside the front is approximate. IMS's drawing gives no panel cut-out: check it before ordering.
Box coordinates: x across (seen from outside), y up, z out; plate inner face z 1.4, outer face 4.4.
Writes, from this folder:
  ../files/hammond1455J_endplate_top_TNC-PWR-TNC.stl   the plate, outside face down, y mirrored like the other plates
  ../models/                                         the plate and the parts, for scene.html: the jack's parts in the jack's
                                                     own x, y (axis at 0, 0) and the box's z, placed at x +-21.5 by the scene;
                                                     and the jack on its own (IMS_4636.02.2319.045_TNC_jack.stl)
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
def revolve(rz, seg=SEG):                            # a solid of revolution about z from an (r, z) outline
    return Manifold.revolve(CrossSection([rz]), seg)
def box(x0, x1, y0, y1, z0, z1): return Manifold.cube((x1 - x0, y1 - y0, z1 - z0)).translate((x0, y0, z0))
def from_tm(t): return Manifold(Mesh(vert_properties=np.asarray(t.vertices, np.float32), tri_verts=np.asarray(t.faces, np.uint32)))
def tm(m):
    k = m.to_mesh(); return trimesh.Trimesh(np.asarray(k.vert_properties)[:, :3], np.asarray(k.tri_verts))
def write(path, m, name='openworks top plate TNC flange'):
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
NX = OLD_X - 1.3                                    # the jacks at -21.5 and +21.5
SIDES = (-1, 1)
# the jack, from the flange's front face (local z 0) forward and back
FLANGE, SPACING, FL_T, FL_HOLE_R, FL_CH = 17.5, 12.7, 2.7, 1.55, 1.3
OR_ID, OR_CS = 9.0, 2.0                              # the O-ring, free
SHOULDER_R, BODY_R, MAJ, NOSE = 5.5, 4.825, 11.11 / 2, 17.0
PITCH, MIN = 25.4 / 28, 11.11 / 2 - .5
REAR_R, REAR_L = 5.0, 3.3
HOLE_R, CB_R, CB_D = 5.8, 6.2, 2.0                  # the panel hole, the O-ring's counterbore and its depth
THRU_R = 1.7                                        # M3 clearance
PAIRS = [(x * SPACING / 2, y * SPACING / 2) for x in (-1, 1) for y in (-1, 1)]

# ---------- the plate, in print coordinates (outside face at z 0, y mirrored; every new hole is symmetric in y) ----------
orig = from_tm(trimesh.load(SRC))
assert orig.status().name == 'NoError', orig.status()
p = orig
for s in SIDES: p = p + cyl(8.6, 0, T, s * OLD_X, 0)                # fill the two D-holes
p = p ^ rrect(77.9, 26.9, 4.0, -1, T + 1)                          # trim the fill to the plate outline
for s in SIDES:
    p = p - cyl(HOLE_R, -1, T + 1, s * NX, 0) - cyl(CB_R, T - CB_D, T + 1, s * NX, 0)
    for x, y in PAIRS: p = p - cyl(THRU_R, -1, T + 1, s * NX + x, y, 48)
os.makedirs(FILES, exist_ok=True); os.makedirs(MODELS, exist_ok=True)
write(f'{FILES}/hammond1455J_endplate_top_TNC-PWR-TNC.stl', p)

# ---------- box coordinates: turn the plate over (180 deg about x) and lift its outside face to z 4.4 ----------
pb = p.rotate((180, 0, 0)).translate((0, 0, OUTER))
write(f'{MODELS}/plate_TNC.stl', pb)

# The jack in its own frame: axis on z, flange's front face at z 0, the front at +17.0.
c = .25
outline = [(.7, -15.9), (1.55, -15.9), (1.55, -8.9), (1.75, -8.9), (1.75, -6.0 - REAR_L + 3.3),   # ferrule
           (REAR_R - .3, -FL_T - REAR_L), (REAR_R, -FL_T - REAR_L + .3), (REAR_R, -FL_T + .05),   # rear body
           (OR_ID / 2, -FL_T + .05), (OR_ID / 2, OR_CS),                                             # through the flange, O-ring groove
           (SHOULDER_R - c, OR_CS), (SHOULDER_R, OR_CS + c), (SHOULDER_R, 4.0 - c), (SHOULDER_R - c, 4.0),
           (BODY_R, 4.0), (BODY_R, 10.1), (MIN, 10.1), (MIN, 15.0), (BODY_R, 15.0),                 # body, thread core
           (BODY_R, NOSE - .3), (BODY_R - .3, NOSE), (4.1, NOSE), (4.1, 8.0), (0, 8.0), (0, -14.0), (.7, -14.0)]
body = revolve(outline)
z = 10.1
while z < 15.0 - 1e-6:                               # thread: a V ring per pitch
    h = min(PITCH, 15.0 - z) / 2
    body = body + cyl(MIN, z, z + h, 0, 0, SEG, MAJ) + cyl(MAJ, z + h, z + 2 * h, 0, 0, SEG, MIN)
    z += PITCH
cham = revolve([(0, 9.9), (MIN - .05, 9.9), (MAJ + .1, 10.1 + .65), (MAJ + .1, 15.0 - .65), (MIN - .05, 15.2), (0, 15.2)])
body = (body - box(-7, 7, -7, 7, 10.1, 15.0)) + ((body ^ box(-7, 7, -7, 7, 10.1, 15.0)) ^ cham)   # 45 deg ends on the thread
fl = chamfered(FLANGE, FL_CH, -FL_T, 0)
for x, y in PAIRS: fl = fl - cyl(FL_HOLE_R, -FL_T - 1, 1, x, y, 48)
body = body + (fl - cyl(OR_ID / 2 - .01, -FL_T - 1, 1))
# the mating end, approximate: PTFE standing in the 8.2 mm bore to 1.2 mm short of the front, the socket in its 1.7 mm hole
ptfe = cyl(3.05, 8.0, NOSE - 1.2) - cyl(.85, NOSE - 5.2, NOSE)
pin = cyl(.85, NOSE - 5.2, NOSE - 4.4, 0, 0, 32) - cyl(.45, NOSE - 6, NOSE, 0, 0, 24)
ring_free = revolve([(OR_ID / 2 + OR_CS / 2 + OR_CS / 2 * np.cos(a), OR_CS / 2 + OR_CS / 2 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 40, endpoint=False)])
SQ = (2 * CB_R - OR_ID) / 4                          # squeezed into the counterbore: 0.85 mm across, 1 mm along
ring = revolve([(OR_ID / 2 + SQ + SQ * np.cos(a), OR_CS / 2 + OR_CS / 2 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 40, endpoint=False)])
write(f'{MODELS}/IMS_4636.02.2319.045_TNC_jack.stl', body + ptfe + pin + ring_free, 'IMS 4636.02.2319.045 TNC jack (drawn)')

# In the box: the flange's front face on the plate's inner face.
ZF = Z0
def place(m): return m.translate((0, 0, ZF))
jack, ptfe_b, pin_b, oring = place(body), place(ptfe), place(pin), place(ring)
def m3(x, y, L):                                     # M3 pan head with a cross recess, head on the plate's face
    s = cyl(2.75, OUTER, OUTER + 1.65, x, y, 48) + cyl(1.5, OUTER - L, OUTER, x, y, 32)
    for a in (0, 90): s = s - box(-.3, .3, -1.6, 1.6, OUTER + 1.0, OUTER + 2).rotate((0, 0, a)).translate((x, y, 0))
    return s
L_SCREW = 10.0                                       # plate 3 + flange 2.7 + nut 2.4 = 8.1
def hexnut(x, y, z0, z1, a=30):
    return CrossSection.circle(5.5 / np.sqrt(3), 6).extrude(z1 - z0).rotate((0, 0, a)).translate((x, y, z0)) - cyl(1.5, z0 - 1, z1 + 1, x, y, 24)
ZN = ZF - FL_T                                       # the flange's back face: the nuts sit on it
screws, nuts = Manifold(), Manifold()
for x, y in PAIRS: screws = screws + m3(x, y, L_SCREW); nuts = nuts + hexnut(x, y, ZN - 2.4, ZN)
def csk6(x, y):                                      # the main build's #6 x 1/2" flat head, flush with the face
    s = cyl(1.75, OUTER - 1.6, OUTER, x, y, 48, 2.75) + cyl(1.75, OUTER - 12.7, OUTER - 1.6, x, y, 32)
    for a in (0, 90): s = s - box(-.3, .3, -1.8, 1.8, OUTER - .5, OUTER + 1).rotate((0, 0, a)).translate((x, y, 0))
    return s
boxscrews = Manifold()
for x in (-1, 1):
    for y in (-1, 1): boxscrews = boxscrews + csk6(x * SCREW_X, y * SCREW_Y)

parts = {'jack': jack, 'ptfe': ptfe_b, 'pin': pin_b, 'oring': oring, 'screws': screws, 'nuts': nuts}
for f in os.listdir(MODELS):
    if (f.startswith('tnc_') or f.startswith('IMS_')) and f.endswith('.stl') and 'IMS_4636' not in f: os.remove(os.path.join(MODELS, f))
for k, m in parts.items(): write(f'{MODELS}/tnc_{k}.stl', m, 'openworks TNC flange ' + k)
write(f'{MODELS}/tnc_boxscrews.stl', boxscrews, 'openworks box screws')
# a 6 mm slice of the box's end, capped, for the view from inside
ext = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_extrusion_120mm.stl'))).translate((0, 0, -60))
write(f'{MODELS}/tnc_box_end.stl', ext ^ box(-45, 45, -20, 20, -6, 1), 'Hammond 1455J extrusion, last 6 mm')
json.dump({'NX': NX, 'Z0': Z0, 'OUTER': OUTER, 'ZF': ZF, 'ZN': ZN, 'FRONT': ZF + NOSE, 'FL_T': FL_T, 'FLANGE': FLANGE,
           'SPACING': SPACING, 'SCREW_X': SCREW_X, 'SCREW_Y': SCREW_Y, 'REAR_END': ZF - 15.9, 'THREAD': [ZF + 10.1, ZF + 15.0],
           'SHOULDER': [ZF + OR_CS, ZF + 4.0]}, open(f'{MODELS}/dims.json', 'w'), indent=1)

# ---------- checks ----------
print('plate', p.status().name, 'genus', p.genus(), 'volume', round(p.volume(), 1), 'was', round(orig.volume(), 1),
      'print bounds', [round(v, 2) for v in p.bounding_box()])
bez = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_bezel.stl')))
def glb(n):
    sc = trimesh.load(os.path.join(HAMMOND, n + '.glb')); t = sc.to_geometry() if hasattr(sc, 'to_geometry') else sc
    return t
sw_t, knob_t = glb('grayhill_56SD'), glb('kilo_DDS50')
sw, knob = [from_tm(trimesh.convex.convex_hull(t)).translate((0, 0, OUTER)) for t in (sw_t, knob_t)]   # hulls: conservative
def inter(a, b): return round((a ^ b).volume(), 3)
for s in SIDES:
    for k, m in parts.items():
        m = m.translate((s * NX, 0, 0))
        print(f'{"left " if s < 0 else "right"} {k:7s} overlap: extrusion {inter(m, ext):6.3f}  bezel {inter(m, bez):6.3f}  plate {inter(m, pb):6.3f}'
              f'  switch {inter(m, sw):6.3f}  knob {inter(m, knob):6.3f} mm3')
print('box screws vs plate', inter(boxscrews, pb), '(the main build\'s plate:', inter(boxscrews, orig.rotate((180, 0, 0)).translate((0, 0, OUTER))), ')')
print('plate vs extrusion', inter(pb, ext), ' plate vs bezel', inter(pb, bez))
worst = max((hexnut(0, 0, ZN - 2.4, ZN, a).translate((s * NX + x, y, 0)) ^ ext).volume() for s in SIDES for x, y in PAIRS for a in range(0, 60, 5))
print(f'nuts turned 0..55 deg, worst overlap with the extrusion {worst:.3f} mm3')
# clearances: to the box and bezel in 2D (the extrusion's profile is the same all along; the bezel's frame, z 0..1.4, holds
# the plate), to the switch and knob mesh to mesh
from shapely.geometry import Polygon
from shapely.ops import unary_union
from scipy.spatial import cKDTree
def section(m, z):
    k = tm(m).section(plane_origin=(0, 0, z), plane_normal=(0, 0, 1))
    return unary_union(k.to_2D(to_2D=np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, -z], [0, 0, 0, 1]]))[0].polygons_full)
E, B = section(ext, -3.0), section(bez, .7)
def poly(xy): return Polygon(xy)
def chamf2d(x):
    h, c = FLANGE / 2, FL_CH
    return poly([(x + a, b) for a, b in [(h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c), (-h + c, -h)]])
def hex2d(x, y, a, af=5.5):
    r = af / np.sqrt(3); return poly([(x + r * np.cos(np.radians(a + 60 * k)), y + r * np.sin(np.radians(a + 60 * k))) for k in range(6)])
for s in SIDES:
    print(f'{"left " if s < 0 else "right"} flange to the box {E.distance(chamf2d(s * NX)):.2f}, to the bezel {B.distance(chamf2d(s * NX)):.2f} mm;'
          f' nuts at their worst angle to the box {min(E.distance(hex2d(s * NX + x, y, a)) for x, y in PAIRS for a in range(60)):.2f} mm;'
          f' screws to the box {min(E.distance(poly(np.c_[s * NX + x + 1.5 * np.cos(np.linspace(0, 6.28, 48)), y + 1.5 * np.sin(np.linspace(0, 6.28, 48))])) for x, y in PAIRS):.2f} mm')
def pts(m, n=60000): return trimesh.sample.sample_surface_even(tm(m), n, seed=1)[0]
kn_tree, sw_tree = cKDTree(trimesh.sample.sample_surface_even(knob_t, 60000, seed=1)[0] + [0, 0, OUTER]), \
                   cKDTree(trimesh.sample.sample_surface_even(sw_t, 60000, seed=1)[0] + [0, 0, OUTER])
for k in ('jack', 'screws', 'nuts'):
    q = pts(parts[k].translate((-NX, 0, 0)))
    print(f'{k:6s} to the knob {kn_tree.query(q)[0].min():.2f}, to the switch {sw_tree.query(q)[0].min():.2f} mm')
print(f'thread (r {MAJ:.2f}) to the knob skirt (r 9.42): {NX - MAJ - 9.42:.2f} mm; a TNC plug\'s coupling nut, 14.3-15.9 across:'
      f' {NX - 15.9 / 2 - 9.42:.2f}-{NX - 14.3 / 2 - 9.42:.2f} mm')
print(f'outer screw head (r 2.75) to the corner countersink: {np.hypot(SCREW_X - NX - SPACING / 2, SCREW_Y - SPACING / 2) - 2.75 - CSK_R:.2f};'
      f' counterbore to the screw holes: {np.hypot(SPACING / 2, SPACING / 2) - CB_R - THRU_R:.2f}; inner screw holes to the switch hole'
      f' pocket (r 7.25): {np.hypot(NX - SPACING / 2, SPACING / 2) - 7.25 - THRU_R:.2f} mm')
print(f'front of the jack {NOSE - T:.1f} mm out of the face (knob top 18.48); inside, {Z0 - (ZF - 15.9):.1f} mm behind the plate')
