"""LoRa variant, top plate with a 4-hole square-flange N jack: the top end plate, and the parts for the 3D views.
Starts from the main build's printed top plate (assets/files/lora/) and changes only the antenna end:
  - the old N D-hole (x -22.8) is filled;
  - the N jack moves to x = SCREW_X + SPACING/2 (-25.89 for a 1" flange with 0.718" hole spacing), so the flange's two
    outer holes sit over the box's own two corner screws, which go through flange and plate into the extrusion;
  - those two corner holes lose their countersinks (pan heads now bear on the flange), 3.68 mm through as before;
  - a round 13 mm hole takes the jack's rear body and cable;
  - two 4.0 mm holes take M3 x 3 mm heat-set inserts, under the flange's inner pair of holes.
Box coordinates: x across (seen from outside), y up, z out; plate inner face z 1.4, outer face 4.4.
Writes, from this folder:
  ../files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl   the plate, outside face down, y mirrored like the other plates
  ../files/N-flange_gasket_TPU_1mm.stl                           a 1 mm gasket for under the flange
  ../models/                                                     the plate and the parts in box coordinates, for scene.html
Needs numpy, trimesh, rtree and manifold3d (pip install numpy trimesh rtree manifold3d). Run: python3 plate.py"""
import os, json, struct, numpy as np, trimesh
from manifold3d import Manifold, Mesh, CrossSection, JoinType
HERE = os.path.dirname(os.path.abspath(__file__))
MODELS, FILES = os.path.join(HERE, '..', 'models'), os.path.join(HERE, '..', 'files')
ROOT = os.path.join(HERE, '..', '..', '..')
SRC = os.path.join(ROOT, 'assets', 'files', 'lora', 'hammond1455J_endplate_D_top_LORA-PWR-USB.stl')
HAMMOND = os.path.join(ROOT, 'assets', 'mockups', 'models')
SEG = 96

def cyl(r, z0, z1, x=0, y=0, seg=SEG): return Manifold.cylinder(z1 - z0, r, r, seg).translate((x, y, z0))
def rrect(w, h, r, z0, z1, x=0, y=0):
    cs = CrossSection.square((w - 2 * r, h - 2 * r), True).offset(r, JoinType.Round, 2.0, 48)
    return cs.extrude(z1 - z0).translate((x, y, z0))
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
SCREW_X, SCREW_Y, SCREW_R = -35.01, 9.51, 1.84      # the box's corner screws, as in the main build's plates
OLD_NX = -22.8
FLANGE, SPACING, FL_T = 25.4, 18.24, 2.0            # 1.000" square, 0.718" hole spacing, ~2 mm thick (N 4-hole standard)
NX, NY = SCREW_X + SPACING / 2, 0.0
HOLE_R = 6.5                                        # rear body and cable
INS_R, INS_L = 2.0, 3.0                             # M3 short heat-set insert: 4.0 mm hole, 3 mm long
INS = [(NX + SPACING / 2, s * SPACING / 2) for s in (-1, 1)]
GASK_T = 1.0
DRILL_R = 2.25                                      # flange's outer pair opened to 4.5 mm for the #6 screws
NUT_FRONT = 15.0                                    # flange face to the end of the jack's 5/8"-24 thread (approx.)

# ---------- the plate, in print coordinates (outside face at z 0, y mirrored) ----------
orig = from_tm(trimesh.load(SRC))
assert orig.status().name == 'NoError', orig.status()
p = orig + cyl(8.6, 0, T, OLD_NX, 0)                                # fill the old D-hole
for sy in (-1, 1): p = p + cyl(3.1, 0, 1.5, SCREW_X, sy * SCREW_Y)  # fill the two left countersinks
p = p ^ rrect(77.9, 26.9, 4.0, -1, T + 1)                           # trim the fills to the plate outline
for sy in (-1, 1): p = p - cyl(SCREW_R, -1, T + 1, SCREW_X, sy * SCREW_Y)
p = p - cyl(HOLE_R, -1, T + 1, NX, NY)
for x, y in INS: p = p - cyl(INS_R, -1, T + 1, x, y)
os.makedirs(FILES, exist_ok=True); os.makedirs(MODELS, exist_ok=True)
write(f'{FILES}/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl', p)

g = rrect(FLANGE, FLANGE, 1.0, 0, GASK_T) - cyl(HOLE_R, -1, 2)
for sx in (-1, 1):
    for sy in (-1, 1): g = g - cyl(DRILL_R if sx < 0 else 1.7, -1, 2, sx * SPACING / 2, sy * SPACING / 2)
write(f'{FILES}/N-flange_gasket_TPU_1mm.stl', g, 'N flange gasket 25.4 sq 1 mm TPU')

# ---------- box coordinates: turn the plate over (180 deg about x) and lift its outside face to z 4.4 ----------
pb = p.rotate((180, 0, 0)).translate((0, 0, OUTER))
write(f'{MODELS}/plate_N_flange.stl', pb)
ZG = OUTER + GASK_T                                  # flange seat
ZF = ZG + FL_T                                       # flange front
gasket = g.translate((NX, NY, OUTER))
fl = rrect(FLANGE, FLANGE, 1.2, ZG, ZF, NX, NY)
for sx in (-1, 1):
    for sy in (-1, 1): fl = fl - cyl(DRILL_R if sx < 0 else 1.65, ZG - 1, ZF + 1, NX + sx * SPACING / 2, sy * SPACING / 2)
jack = fl + cyl(7.94, ZF, ZF + NUT_FRONT, NX, NY) - cyl(5.8, ZF + NUT_FRONT - 9, ZF + NUT_FRONT + 1, NX, NY)
pin = cyl(5.8, ZF + NUT_FRONT - 9, ZF + NUT_FRONT - 8.5, NX, NY) + cyl(.8, ZF + NUT_FRONT - 8.5, ZF + NUT_FRONT - 3, NX, NY)
rear = cyl(4.6, Z0 - 11, ZG, NX, NY) + cyl(1.6, Z0 - 15, Z0 - 11, NX, NY)
inserts = cyl(INS_R, Z0, OUTER, *INS[0], 24) - cyl(1.25, Z0 - 1, OUTER + 1, *INS[0], 24)
inserts = inserts + (cyl(INS_R, Z0, OUTER, *INS[1], 24) - cyl(1.25, Z0 - 1, OUTER + 1, *INS[1], 24))
L6 = 15.9                                            # #6 x 5/8" pan head, into the box's corner screw channel
s6 = [cyl(3.3, ZF, ZF + 2.4, SCREW_X, sy * SCREW_Y, 48) + cyl(1.75, ZF - L6, ZF, SCREW_X, sy * SCREW_Y, 32) for sy in (-1, 1)]
m3 = [cyl(2.75, ZF, ZF + 1.65, x, y, 48) + cyl(1.5, ZF - 6, ZF, x, y, 32) for x, y in INS]
parts = {'gasket': gasket, 'jack': jack, 'pin': pin, 'rear': rear, 'inserts': inserts,
         'screw6': s6[0] + s6[1], 'screwM3': m3[0] + m3[1]}
for k, m in parts.items(): write(f'{MODELS}/n_{k}.stl', m, 'openworks N flange ' + k)
json.dump({'NX': NX, 'NY': NY, 'Z0': Z0, 'OUTER': OUTER, 'ZG': ZG, 'ZF': ZF, 'FLANGE': FLANGE, 'SPACING': SPACING, 'NUT_FRONT': NUT_FRONT,
           'SCREW_X': SCREW_X, 'SCREW_Y': SCREW_Y, 'INS': INS, 'HOLE_R': HOLE_R}, open(f'{MODELS}/dims.json', 'w'), indent=1)

# ---------- checks ----------
print('plate', p.status().name, 'genus', p.genus(), '(9 through-holes)', 'volume', round(p.volume(), 1), 'was', round(orig.volume(), 1),
      'print bounds', [round(v, 2) for v in p.bounding_box()])
print(f'N jack x {NX:.2f} (was {OLD_NX}); flange x {NX - FLANGE / 2:.2f}..{NX + FLANGE / 2:.2f}, y +-{FLANGE / 2:.1f}; plate x -38.95..38.95, y +-13.45')
dy = SCREW_Y - SPACING / 2
print(f'flange outer holes vs the box screws: {dy:.2f} mm apart in y -> a #6 (3.5 mm) needs a {2 * (1.75 + dy):.2f} mm hole; drilled {2 * DRILL_R} mm')
for x, y in INS:
    print(f'insert ({x:.2f}, {y:+.2f}): wall to plate edge {13.45 - abs(y) - INS_R:.2f}, to the 13 mm hole {np.hypot(x - NX, y - NY) - HOLE_R - INS_R:.2f},'
          f' to the switch pocket (r 7.25) {np.hypot(x, y) - 7.25 - INS_R:.2f}')
print(f'knob skirt (r 9.42 at x 0) to the antenna body (r 11.4): {-NX - 11.4 - 9.42:.2f} mm, was {-OLD_NX - 11.4 - 9.42:.2f}')
corner = np.hypot(abs(NX) + FLANGE / 2 - 34.95, FLANGE / 2 - 9.45) - 4.0
print(f'flange corners stand {corner:.2f} mm past the plate\'s 4 mm corner radius (over the bezel rim, above it)')
ext = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_extrusion_120mm.stl'))).translate((0, 0, -60))
bez = from_tm(trimesh.load(os.path.join(HAMMOND, 'hammond1455J_bezel.stl')))
def inter(a, b): return round((a ^ b).volume(), 3)
for k in ('jack', 'rear', 'inserts', 'screwM3', 'gasket'):
    print(f'overlap {k:8s} with extrusion {inter(parts[k], ext):7.3f}  bezel {inter(parts[k], bez):7.3f}  plate {inter(parts[k], pb):7.3f} mm3')
print(f'overlap screw6   with extrusion {inter(parts["screw6"], ext):7.3f} (its thread in the corner channel)  bezel {inter(parts["screw6"], bez):7.3f}  plate {inter(parts["screw6"], pb):7.3f}')
print('plate vs extrusion', inter(pb, ext), ' plate vs bezel', inter(pb, bez), '(the main build\'s plate:',
      inter(orig.rotate((180, 0, 0)).translate((0, 0, OUTER)), ext), inter(orig.rotate((180, 0, 0)).translate((0, 0, OUTER)), bez), ')')
