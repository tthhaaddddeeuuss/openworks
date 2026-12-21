"""LoRa variant, top plate with two TNC flange jacks: a section through the box's end, seen from outside, showing the
flanges and their nuts against the box's profile, with the closest gaps (the nut drawn at its worst angle in the close-up).
Run plate.py first (it writes ../models/dims.json). Needs numpy, trimesh, shapely and matplotlib. Run: python3 section.py
Writes ../images/04-section.png."""
import os, json, numpy as np, trimesh
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Circle
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union, nearest_points
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
D = json.load(open(os.path.join(HERE, '..', 'models', 'dims.json')))
NX, FLANGE, SPACING, SX, SY = D['NX'], D['FLANGE'], D['SPACING'], D['SCREW_X'], D['SCREW_Y']
P, CH, AF = SPACING / 2, 1.3, 5.5
ext = trimesh.load(os.path.join(ROOT, 'assets', 'mockups', 'models', 'hammond1455J_extrusion_120mm.stl'))
k = ext.section(plane_origin=(0, 0, 0), plane_normal=(0, 0, 1))
E = unary_union(k.to_2D(to_2D=np.eye(4))[0].polygons_full)          # the profile, the same all along the box
def chamf(x):
    h = FLANGE / 2
    return Polygon([(x + a, b) for a, b in [(h - CH, -h), (h, -h + CH), (h, h - CH), (h - CH, h), (-h + CH, h), (-h, h - CH), (-h, -h + CH), (-h + CH, -h)]])
def hexa(x, y, a):
    r = AF / np.sqrt(3); return Polygon([(x + r * np.cos(np.radians(a + 60 * i)), y + r * np.sin(np.radians(a + 60 * i))) for i in range(6)])
NUTS = [(s * NX + x * P, y * P) for s in (-1, 1) for x in (-1, 1) for y in (-1, 1)]
gap_n, worst = min((E.distance(hexa(x, y, a)), (x, y, a)) for x, y in NUTS for a in range(60))
fl = [chamf(s * NX) for s in (-1, 1)]
gap_f = min(E.distance(f) for f in fl)

INK, ORANGE, METAL, METAL_E, BOX = '#1d1d1f', '#ff7a1a', '#d2d4d6', '#6b6e72', '#3a3a3e'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})
fig = plt.figure(figsize=(14, 8.6), dpi=200)
fig.text(.019, .955, 'Inside the box\'s end, seen from outside', fontsize=17, fontweight='bold', color=INK, va='top')
fig.text(.019, .905, 'A section across the box just inside its end, where the flanges and their nuts sit; the extrusion\'s profile is the same all along it.\n'
         f'The flanges, at x −{NX} and +{NX}, stand {gap_f:.1f} mm off the lips of the corner-screw channels; their M3 nuts {gap_n:.2f} mm at worst,\n'
         'whichever way they end up turned. The bezel\'s frame, under the plate, is further out (2.2 mm).', fontsize=11.5, color='#55535a', va='top', linespacing=1.45)

def draw(ax, nuts=True, flange=True, worst_nut=None):
    for g in getattr(E, 'geoms', [E]):
        ax.add_patch(MPoly(np.array(g.exterior.coords), closed=True, fc=BOX, ec='none'))
        for i in g.interiors: ax.add_patch(MPoly(np.array(i.coords), closed=True, fc='white', ec='none'))
    for x, y in NUTS if nuts else []:                # behind the flange: drawn first, the flange see-through over them
        hit = worst_nut is not None and (x, y) == worst_nut
        h = hexa(x, y, worst[2] if hit else 30)
        ax.add_patch(MPoly(np.array(h.exterior.coords), closed=True, fc='#8f949a', ec='#55585c', lw=.8, zorder=2))
        ax.add_patch(Circle((x, y), 1.5, fc='white', ec='#55585c', lw=.6, zorder=2))
    for s_, f in zip((-1, 1), fl):
        ax.add_patch(MPoly(np.array(f.exterior.coords), closed=True, fc=METAL, alpha=.55 if flange else .25, ec='none', zorder=3))
        ax.add_patch(MPoly(np.array(f.exterior.coords), closed=True, fc='none', ec='#45484c', lw=1.3 if flange else .6, ls='-' if flange else '--', zorder=4))
        ax.add_patch(Circle((s_ * NX, 0), 5.0, fc='#b9bcc0', ec=METAL_E, lw=.8, zorder=4))
        ax.add_patch(Circle((s_ * NX, 0), 1.55, fc='#9a9da2', ec=METAL_E, lw=.6, zorder=4))
    for sx in (-1, 1):
        for sy in (-1, 1): ax.add_patch(Circle((sx * SX, sy * SY), 1.75, fc='#111113', ec='none', zorder=4))
    ax.set_aspect('equal'); ax.axis('off')

ax = fig.add_axes([.02, .20, .60, .58]); draw(ax); ax.set_xlim(-41, 41); ax.set_ylim(-18, 15)
ax.text(0, 0, 'switch', ha='center', va='center', color='#77757c', fontsize=10)
for s_ in (-1, 1): ax.text(s_ * NX, -14.6, f'TNC flange at x {"−" if s_ < 0 else "+"}{NX},\nits four nuts behind it', ha='center', va='top', color=INK, fontsize=10.5)
# close-ups of the corner that comes nearest, a lower outer one (the profile's lower lips stand further in)
SIDE = 1 if worst[0] > 0 else -1
cx, cy, w, h = SIDE * (NX + 8.0), -7.4, 10, 4.66
ax.add_patch(plt.Rectangle((cx - w / 2, cy - h / 2), w, h, fc='none', ec=ORANGE, lw=1.6, zorder=6))
def close(rect, label, geom, **kw):
    az = fig.add_axes(rect); draw(az, **kw); az.set_xlim(cx - w / 2, cx + w / 2); az.set_ylim(cy - h / 2, cy + h / 2)
    az.add_patch(plt.Rectangle((cx - w / 2, cy - h / 2), w, h, fc='none', ec=ORANGE, lw=3, zorder=7, clip_on=False))
    if geom.geom_type == 'Polygon' and kw.get('worst_nut'):
        az.add_patch(MPoly(np.array(geom.exterior.coords), closed=True, fc='none', ec=ORANGE, lw=2, zorder=5))
    a, b = nearest_points(geom, E)
    az.plot([a.x, b.x], [a.y, b.y], color=ORANGE, lw=4, solid_capstyle='round', zorder=8)
    az.text(.03, .94, label, transform=az.transAxes, ha='left', va='top', fontsize=12, color=INK, zorder=9,
            bbox=dict(fc='white', ec='none', alpha=.95, pad=4))
close([.655, .53, .325, .25], f'Flange to the channel\'s lip: {gap_f:.2f} mm', fl[(SIDE + 1) // 2], nuts=False)
close([.655, .225, .325, .25], f'Nut, at its worst angle: {gap_n:.2f} mm', hexa(*worst), flange=False, worst_nut=worst[:2])
fig.text(.655, .2, f'Close-ups of the orange frame: the {"right" if SIDE > 0 else "left"} jack\'s lower outer corner,\n'
         'which comes nearest (the left jack\'s is the same). Above, the\n'
         'flange alone; below, the nut alone, turned to its worst angle.\n'
         'Black: the box\'s corner screws.', fontsize=10, color='#55535a', va='top', linespacing=1.4)
fig.text(.019, .025, 'Section of the Hammond 1455J extrusion. The TNC jacks are drawn from IMS\'s drawing of the K-2601 cable assembly; the flange\'s holes'
         ' (3.1 mm on 12.7 mm) are assumed.', fontsize=9.5, color='#77757c')
out = os.path.join(HERE, '..', 'images', '04-section.png')
fig.savefig(out, dpi=200, facecolor='white'); print(out, f'flange {gap_f:.2f}, nut {gap_n:.2f} at {worst}', [round(min(E.distance(hexa(x, y, a)) for x, y in NUTS if x * s > 0 for a in range(60)), 3) for s in (-1, 1)])
