"""Screw heads against the connector's nose cut-out, to scale: front view and a section through the screw axis.
Right-hand screw only (x 6.6..16.4 mm), box coordinates as in plate.py. Writes screw_heads.html
(render.cjs saves it as ../images/07-screw-heads.png). Needs manifold3d."""
import os
import math
from manifold3d import CrossSection, JoinType

S = 24.0                       # px per mm
X0, X1 = 6.6, 16.4             # mm shown
FY = 5.0                       # front view y +-5
SZ0, SZ1 = -1.6, 6.0           # section z range
PW, GAP, LEFT = 258, 12, 26
TOPF, TOPS = 184, 454          # top of front view and of section, px
C = 11.75                      # screw axis
NOSE_W, NOSE_H, NOSE_R = 18.5, 5.0, 1.0
CUT_W, CUT_H, CUT_R = 18.8, 5.3, 1.15

def rr(w, h, r, x=0, y=0):
    return CrossSection.square((w - 2 * r, h - 2 * r), True).offset(r, JoinType.Round, circular_segments=64).translate((x, y))
def rect(x0, x1, y0, y1): return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))
def circ(r, x=0, y=0): return CrossSection.circle(r, 72).translate((x, y))
def poly(pts):
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if a > 0 else pts[::-1]])
WIN = rect(X0, X1, -FY, FY)

def path(cs, kind, ox):
    d = []
    for p in cs.to_polygons():
        pts = [(ox + (x - X0) * S, (TOPF + (FY - y) * S) if kind == 'f' else (TOPS + (SZ1 - y) * S)) for x, y in p]
        d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z')
    return ' '.join(d)
def el(cs, kind, ox, fill, stroke='none', sw=0, extra=''):
    if cs.is_empty(): return ''
    return f'<path d="{path(cs, kind, ox)}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'

PLATE, PLATE_D, SECT, ZINC, ZINC_S, DARK, GASK, RED, OK, WARN = '#d4d4da', '#bcbcc4', '#8e8e97', '#eef0f2', '#8d9197', '#1d1d1f', '#3b6ea5', '#e0302a', '#2f9a4a', '#e07b00'

def hexagon(r, x, y): return poly([(x + r * math.cos(a), y + r * math.sin(a)) for a in [i * math.pi / 3 + math.pi / 6 for i in range(6)]])
def cross(x, y, l=1.3, w=.36): return rect(x - l, x + l, y - w / 2, y + w / 2) + rect(x - w / 2, x + w / 2, y - l, y + l)

OPTS = [
 dict(key='csk', name='Now: countersunk, 90°', sub='M2.5, seat Ø5.2 mm', head='csk', cut_r=2.6, bad=True,
      verdict='Cuts 0.25 mm into the opening', notes=['The seat reaches 9.15 mm out;', 'the cut-out starts at 9.4 mm.']),
 dict(key='flat', name='Smallest countersunk', sub='#2-56 flat head, 82°, Ø4.37', head='csk82', cut_r=2.25, bad=True,
      verdict='Leaves a 0.1 mm wall', notes=['Too thin to print; it splits', 'when the screw is tightened.']),
 dict(key='cb', name='Socket head, counterbored', sub='#2-56, head Ø3.56 × 2.18 mm', head='cb', cut_r=1.95, bad=True,
      verdict='0.4 mm wall, no floor', notes=['The head is as tall as the plate', 'is thick over the pocket, 2.2 mm.']),
 dict(key='face', name='Button head on the face', sub='#2-56 Ø4.17 × 1.17 (M2.5 Ø4.5 × 1.5)', head='btn', cut_r=None, bad=False, pick=True,
      verdict='Nothing cut; 2.2 mm under it', notes=['Heads stand 1.2 mm proud, the', 'nose stays flush: Amphenol\'s way.']),
 dict(key='recess', name='Button heads in a recess', sub='Recess 1.2 mm deep, 31.9 × 8.4 mm', head='btn_r', cut_r=None, bad=False,
      verdict='Heads flush; nose 1.2 mm in', notes=['A thick cable plug can stop on', 'the recess edge before it seats.']),
]
BR, BH = 4.17 / 2, 1.17          # #2-56 button head
REC_R, REC_D = 4.2, 1.2

def panel(i, o):
    ox = LEFT + i * (PW + GAP) + (PW - (X1 - X0) * S) / 2
    px0 = LEFT + i * (PW + GAP)
    s = []
    rec = o['key'] == 'recess'
    # ---------- front view ----------
    face = WIN
    s.append(el(face, 'f', ox, PLATE))
    if rec:
        ob = (circ(REC_R, C, 0) + circ(REC_R, -C, 0) + rect(-C, C, -REC_R, REC_R)) ^ WIN
        s.append(el(ob, 'f', ox, PLATE_D, '#a4a4ac', .9))
    cut = rr(CUT_W, CUT_H, CUT_R) ^ WIN
    s.append(el(cut, 'f', ox, '#3a3a3e'))
    nose = rr(NOSE_W, NOSE_H, NOSE_R) ^ WIN
    s.append(el(nose - circ(.8, 7.5, 0), 'f', ox, ZINC, ZINC_S, .8))
    s.append(el(circ(.8, 7.5, 0), 'f', ox, '#55575c'))
    h = o['head']
    if h in ('csk', 'csk82', 'cb'):
        seat = circ(o['cut_r'], C, 0)
        s.append(el(seat, 'f', ox, '#cfcfd5', '#9a9aa2', .8))
        head_r = {'csk': 2.5, 'csk82': 2.185, 'cb': 1.78}[h]
        s.append(el(circ(head_r, C, 0), 'f', ox, DARK))
        s.append(el(cross(C, 0) if h != 'cb' else hexagon(.73, C, 0), 'f', ox, '#000'))
    else:
        s.append(el(circ(BR, C, 0), 'f', ox, DARK))
        s.append(el(circ(BR - .35, C, 0), 'f', ox, '#3a3a3e'))
        s.append(el(hexagon(.73, C, 0), 'f', ox, '#000'))
    # thin wall or overlap, highlighted
    if o['cut_r']:
        seat = circ(o['cut_r'], C, 0)
        over = seat ^ rr(CUT_W, CUT_H, CUT_R)
        if not over.is_empty():
            s.append(el(over, 'f', ox, RED, RED, 1.2))
        else:
            wall = rect(CUT_W / 2, C - o['cut_r'], -1.4, 1.4)
            s.append(el(wall, 'f', ox, WARN, WARN, 1))
    # dimension: cut-out edge to whatever is nearest
    edge = C - (o['cut_r'] if o['cut_r'] else BR)
    gap = edge - CUT_W / 2
    yd = -3.9
    xa, xb = ox + (CUT_W / 2 - X0) * S, ox + (edge - X0) * S
    yy = TOPF + (FY - yd) * S
    col = RED if gap < 0 else (WARN if o['bad'] else OK)
    s.append(f'<line x1="{xa:.1f}" y1="{TOPF + (FY + 2.65) * S:.1f}" x2="{xa:.1f}" y2="{yy + 6:.1f}" stroke="{col}" stroke-width="1"/>')
    s.append(f'<line x1="{xb:.1f}" y1="{TOPF + (FY + (0 if o["cut_r"] else 0)) * S:.1f}" x2="{xb:.1f}" y2="{yy + 6:.1f}" stroke="{col}" stroke-width="1" stroke-dasharray="3 2"/>')
    lbl = (f'{gap:+.2f} mm' if gap < 0 else f'{gap:.2f} mm') if o['cut_r'] else f'{gap:.2f} mm, no cut'
    s.append(f'<text x="{max(xa, xb) + 6:.1f}" y="{yy + 4:.1f}" font-size="12.5" font-weight="600" fill="{col}">{lbl}</text>')
    s.append(f'<rect x="{ox:.1f}" y="{TOPF}" width="{(X1 - X0) * S:.1f}" height="{2 * FY * S:.1f}" fill="none" stroke="#c9c8cd"/>')
    # ---------- section through the screw axis (y = 0) ----------
    sh = -1.2 if rec else 0.0          # connector moves 1.2 mm in with the recess version
    ZI, ZO = 1.4, 4.4
    secwin = rect(X0, X1, SZ0, SZ1)
    plate = rect(X0, X1, ZI, ZO)
    if rec:
        plate = plate + rect(X0, 16.25, 1.0, ZI)                       # 0.4 mm boss inside, under the gasket
        plate = plate - rect(X0, C + REC_R, ZO - REC_D, ZO + 1)       # the recess
    else:
        plate = plate - rect(X0, 14.45, ZI - 1, 2.2)                   # 0.8 mm pocket
    plate = plate - rect(X0, CUT_W / 2, 0, 9) - rect(C - 1.4, C + 1.4, 0, 9)
    if h == 'csk':
        plate = plate - poly([(C - 2.6, ZO + .5), (C - 2.6, ZO), (C - 1.3, ZO - 1.3), (C + 1.3, ZO - 1.3), (C + 2.6, ZO), (C + 2.6, ZO + .5)])
    elif h == 'csk82':
        dz = (2.25 - 1.4) / math.tan(math.radians(41))
        plate = plate - poly([(C - 2.25, ZO + .5), (C - 2.25, ZO), (C - 1.4, ZO - dz), (C + 1.4, ZO - dz), (C + 2.25, ZO), (C + 2.25, ZO + .5)])
    elif h == 'cb':
        plate = plate - rect(C - 1.95, C + 1.95, 2.2, ZO + 1)
    s.append(el(plate ^ secwin, 's', ox, SECT, '#7c7c84', .9))
    # connector: nose, flange, body; gasket; screw
    gz = 2.2 + sh
    zinc = rect(X0, NOSE_W / 2, gz - .5, gz + 2.2) + rect(X0, 14.25, gz - 2.5, gz - .5) + rect(X0, 13.75, SZ0 - 1, gz - 2.5)
    zinc = zinc - rect(C - .89, C + .89, SZ0 - 1, gz)
    s.append(el(zinc ^ secwin, 's', ox, ZINC, ZINC_S, .8))
    gk = rect(NOSE_W / 2, 14.05, gz - .5, gz) - rect(C - 1.3, C + 1.3, gz - 1, gz + 1)
    s.append(el(gk, 's', ox, GASK))
    if h in ('csk', 'csk82'):
        r0, rt, z_top = (1.25, 2.5, ZO - .02) if h == 'csk' else (1.09, 2.185, ZO - .02)
        dz = (rt - r0) / (math.tan(math.radians(45 if h == 'csk' else 41)))
        scr = poly([(C - rt, z_top), (C + rt, z_top), (C + r0, z_top - dz), (C + r0, SZ0 - 1), (C - r0, SZ0 - 1), (C - r0, z_top - dz)])
        scr = scr - rect(C - .2, C + .2, z_top - .6, z_top + 1)
    elif h == 'cb':
        scr = rect(C - 1.78, C + 1.78, 2.2, 2.2 + 2.18) + rect(C - 1.09, C + 1.09, SZ0 - 1, 2.3)
        scr = scr - rect(C - .64, C + .64, 2.2 + 2.18 - 1.0, 9)
    else:
        zb = (ZO - REC_D) if rec else ZO
        cap = [(C + BR * math.cos(t), zb + .25 + (BH - .25) * math.sin(t)) for t in [k * math.pi / 24 for k in range(25)]]
        scr = poly([(C - BR, zb)] + [(C + BR, zb)] + cap) + rect(C - 1.09, C + 1.09, SZ0 - 1, zb + .1)
        scr = scr - rect(C - .64, C + .64, zb + BH - .7, 9)
    s.append(el(scr ^ secwin, 's', ox, DARK))
    # outer face line and labels
    yf = TOPS + (SZ1 - ZO) * S
    s.append(f'<line x1="{ox - 4:.1f}" y1="{yf:.1f}" x2="{ox + (X1 - X0) * S + 4:.1f}" y2="{yf:.1f}" stroke="#ff7a1a" stroke-width="1.2" stroke-dasharray="5 4"/>')
    s.append(f'<rect x="{ox:.1f}" y="{TOPS}" width="{(X1 - X0) * S:.1f}" height="{(SZ1 - SZ0) * S:.1f}" fill="none" stroke="#c9c8cd"/>')
    # header and verdict
    tag = ''
    if o.get('pick'): s.insert(0, f'<rect x="{px0}" y="95" width="104" height="17" rx="8.5" fill="#ff7a1a"/><text x="{px0 + 52}" y="107.5" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" letter-spacing=".04em">RECOMMENDED</text>')
    s.insert(0, f'<text x="{px0}" y="{129}" font-size="15.5" font-weight="600">{i + 1}. {o["name"]}</text>'
                f'<text x="{px0}" y="{149}" font-size="12.5" fill="#55535a">{tag}{o["sub"]}</text>')
    vc = RED if o['bad'] else OK
    mark = '✗' if o['bad'] else '✓'
    yv = TOPS + (SZ1 - SZ0) * S + 32
    s.append(f'<text x="{px0}" y="{yv}" font-size="14" font-weight="600" fill="{vc}">{mark} {o["verdict"]}</text>')
    for k, n in enumerate(o['notes']):
        s.append(f'<text x="{px0}" y="{yv + 22 + k * 18}" font-size="13" fill="#3a383f">{n}</text>')
    return '\n'.join(s)

body = '\n'.join(panel(i, o) for i, o in enumerate(OPTS))
lx = LEFT
legend = (f'<text x="{lx}" y="{TOPF - 10}" font-size="12" fill="#77757c">Seen from outside, right-hand screw (the other side is a mirror image)</text>'
          f'<text x="{lx}" y="{TOPS - 10}" font-size="12" fill="#77757c">Section through the screw, outside face up (dashed: the plate\'s outer face)</text>')
html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Screw heads for the MUSBR plate</title>
<style>html,body{{margin:0;background:#fff;font:15px/1.35 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1d1d1f}}
#ttl{{position:absolute;left:26px;top:18px;font-size:21px;font-weight:600}}#sub{{position:absolute;left:26px;top:48px;font-size:14px;color:#55535a;max-width:1340px}}
svg{{position:absolute;left:0;top:0}}svg text{{font-family:system-ui,-apple-system,"Segoe UI",sans-serif}}
#ft{{position:absolute;left:26px;bottom:14px;font-size:12px;color:#77757c}}</style></head><body>
<div id="ttl">Which screw head fits beside the nose</div>
<div id="sub">The screws sit 11.75 mm from the centre and the nose cut-out ends at 9.4 mm, so there is only 2.35 mm from each screw's axis to the cut-out. Any head sunk into the plate needs more than that. All drawn to scale, 24 px per mm.</div>
<svg width="1400" height="800" viewBox="0 0 1400 800">{legend}
{body}
<g font-size="12" fill="#3a383f">
 <rect x="{lx}" y="752" width="12" height="12" fill="{SECT}" stroke="#7c7c84"/><text x="{lx + 18}" y="762">printed plate</text>
 <rect x="{lx + 120}" y="752" width="12" height="12" fill="{ZINC}" stroke="{ZINC_S}"/><text x="{lx + 138}" y="762">connector (zinc)</text>
 <rect x="{lx + 262}" y="752" width="12" height="12" fill="{GASK}"/><text x="{lx + 280}" y="762">gasket</text>
 <rect x="{lx + 350}" y="752" width="12" height="12" fill="{DARK}"/><text x="{lx + 368}" y="762">screw</text>
 <rect x="{lx + 430}" y="752" width="12" height="12" fill="{RED}"/><text x="{lx + 448}" y="762">seat cuts into the nose opening</text>
 <rect x="{lx + 660}" y="752" width="12" height="12" fill="{WARN}"/><text x="{lx + 678}" y="762">wall too thin to print</text>
</g></svg>
<div id="ft">Head sizes from distributor listings (ASME B18.3 #2-56; ISO 7380-style M2.5, which ISO 7380-1 itself does not cover). Connector outline from Amphenol's STEP.</div>
<script>window.READY=true</script></body></html>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screw_heads.html'), 'w').write(html)
print('ok')
