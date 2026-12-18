"""Locking MUSBR-M1CB (now) vs non-locking MUSBR-M5C1 (vertical): the whole bottom plate and a close-up of one screw, to scale.
Cut-outs and hole spacing from Amphenol's recommended panel cut-outs: locking 19.05 x 5.55, holes 23.50 apart;
non-locking 10.55 x 5.55 R1.25, 2 holes 2.80, 18.50 apart. Writes compare_nonlocking.html (render.cjs saves it as ../images/06-locking-vs-non-locking.png). Needs manifold3d."""
import os
from manifold3d import CrossSection, JoinType

def rr(w, h, r, x=0, y=0):
    r = min(r, w / 2 - 1e-3, h / 2 - 1e-3)
    return CrossSection.square((w - 2 * r, h - 2 * r), True).offset(r, JoinType.Round, circular_segments=64).translate((x, y))
def rect(x0, x1, y0, y1): return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))
def circ(r, x=0, y=0): return CrossSection.circle(r, 72).translate((x, y))
def cross(x, y, l, w): return rect(x - l, x + l, y - w / 2, y + w / 2) + rect(x - w / 2, x + w / 2, y - l, y + l)

PLATE, NOSE, NOSE_S, GAP, SEAT, HEAD, RED, OK = '#d4d4da', '#eef0f2', '#8d9197', '#3a3a3e', '#c3c3ca', '#1d1d1f', '#e0302a', '#2f9a4a'

def mk(fx, fy, s, x0, y1):
    def path(cs):
        out = []
        for p in cs.to_polygons():
            out.append('M' + ' L'.join(f'{fx + (x - x0) * s:.2f},{fy + (y1 - y) * s:.2f}' for x, y in p) + ' Z')
        return ' '.join(out)
    def el(cs, fill, stroke='none', sw=0):
        return '' if cs.is_empty() else f'<path d="{path(cs)}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
    return el

V = {
 'lock': dict(name='Now: locking MUSBR-M1CB', sub='Nose 18.5 × 5 mm, screws 23.5 mm apart', nose=(18.5, 5.0, 1.0), cut=(18.8, 5.3, 1.15),
              sx=11.75, locks=True),
 'nl':   dict(name='Non-locking MUSBR-M5C1, vertical', sub='Nose about 10 × 5 mm, screws 18.5 mm apart', nose=(10.0, 5.0, 1.0), cut=(10.55, 5.55, 1.25),
              sx=9.25, locks=False),
}
CSK = 2.6                         # M2.5 90 deg countersink, dia 5.2

def plate_face(el, v, full):
    s = []
    base = rr(77.9, 26.9, 4.0)
    for cx in (-35.01, 35.01):
        for cy in (-9.51, 9.51):
            base = base - circ(1.85, cx, cy)
    s.append(el(base, PLATE, '#a4a4ac', .8) if full else el(base, PLATE))
    if full:
        for cx in (-35.01, 35.01):
            for cy in (-9.51, 9.51):
                s.append(el(circ(3.4, cx, cy) - circ(1.85, cx, cy), '#c9c9cf'))
    w, h, r = v['cut']
    s.append(el(rr(w, h, r), GAP))
    nw, nh, nr = v['nose']
    nose = rr(nw, nh, nr) - rr(8.34, 2.56, 1.28)
    if v['locks']:
        nose = nose - circ(.8, -7.5, 0) - circ(.8, 7.5, 0)
    s.append(el(nose, NOSE, NOSE_S, .7))
    s.append(el(rr(8.34, 2.56, 1.28) - rr(6.6, .7, .35), '#55575c'))
    s.append(el(rr(6.6, .7, .35), '#b9a25a'))
    if v['locks']:
        for x in (-7.5, 7.5): s.append(el(circ(.8, x, 0), '#55575c'))
    for sx in (-v['sx'], v['sx']):
        s.append(el(circ(CSK, sx, 0), SEAT, '#9a9aa2', .6))
        s.append(el(circ(2.35, sx, 0), HEAD))
        s.append(el(cross(sx, 0, 1.25, .36), '#000'))
    over = (circ(CSK, -v['sx'], 0) + circ(CSK, v['sx'], 0)) ^ rr(w, h, r)
    if not over.is_empty(): s.append(el(over, RED, RED, 1))
    return '\n'.join(s)

svg = []
PW = 647
for i, (k, v) in enumerate(V.items()):
    px = 26 + i * (PW + 54)
    svg.append(f'<text x="{px}" y="118" font-size="16" font-weight="600">{v["name"]}</text>'
               f'<text x="{px}" y="139" font-size="13" fill="#55535a">{v["sub"]}</text>')
    if k == 'nl':
        svg.append(f'<rect x="{px + 286}" y="104" width="76" height="17" rx="8.5" fill="#ff7a1a"/><text x="{px + 324}" y="116.5" font-size="11" font-weight="700" fill="#fff" text-anchor="middle" letter-spacing=".04em">MY PICK</text>')
    # whole plate, 8.3 px/mm
    s = 8.3
    el = mk(px, 158, s, -38.95, 13.45)
    svg.append(plate_face(el, v, True))
    # close-up of the right-hand screw, 26 px/mm, x 3..15.4, y -5.2..5.2
    zs, zx0, zx1, zy = 26, 3.0, 15.4, 5.2
    zx, zy0 = px, 420
    el2 = mk(zx, zy0, zs, zx0, zy)
    clip = rect(zx0, zx1, -zy, zy)
    body = plate_face(el2, v, False)
    svg.append(f'<clipPath id="c{i}"><rect x="{zx}" y="{zy0}" width="{(zx1 - zx0) * zs}" height="{2 * zy * zs}"/></clipPath>'
               f'<g clip-path="url(#c{i})">{body}</g><rect x="{zx}" y="{zy0}" width="{(zx1 - zx0) * zs:.1f}" height="{2 * zy * zs:.1f}" fill="none" stroke="#c9c8cd"/>')
    # where the close-up is on the whole plate
    bx0, by0 = px + (zx0 + 38.95) * s, 158 + (13.45 - zy) * s
    svg.append(f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{(zx1 - zx0) * s:.1f}" height="{2 * zy * s:.1f}" fill="none" stroke="#ff7a1a" stroke-width="1.4"/>')
    # dimension: cut-out edge to countersink edge
    ce = v['cut'][0] / 2
    se = v['sx'] - CSK
    gap = se - ce
    X = lambda x: zx + (x - zx0) * zs
    yd = zy0 + (zy + 3.6) * zs
    col = RED if gap < 0 else OK
    svg.append(f'<line x1="{X(ce):.1f}" y1="{zy0 + (zy + v["cut"][1] / 2 - .3) * zs:.1f}" x2="{X(ce):.1f}" y2="{yd + 5:.1f}" stroke="{col}" stroke-width="1.1"/>'
               f'<line x1="{X(se):.1f}" y1="{zy0 + (zy + 1.4) * zs:.1f}" x2="{X(se):.1f}" y2="{yd + 5:.1f}" stroke="{col}" stroke-width="1.1" stroke-dasharray="3 2"/>'
               f'<text x="{max(X(ce), X(se)) + 7:.1f}" y="{yd + 4:.1f}" font-size="14" font-weight="700" fill="{col}">{gap:+.2f} mm</text>')
    # facts beside the close-up
    tx = zx + (zx1 - zx0) * zs + 22
    facts = {
     'lock': [('<tspan fill="#e0302a" font-weight="600">✗ The countersink cuts into the opening</tspan>', 0),
              ('Screw to cut-out edge: 2.35 mm', 0), ('Countersink radius: 2.6 mm', 0),
              ('Button heads work, but stand 1.2 mm proud', 0), ('Screw-lock cable: yes', 0)],
     'nl':   [('<tspan fill="#2f9a4a" font-weight="600">✓ Countersunk heads fit again</tspan>', 0),
              ('Screw to cut-out edge: 3.98 mm', 0), ('M2.5 countersink leaves a 1.38 mm wall', 0),
              ('Heads flush, nose flush: one flat face', 0), ('Any USB-C cable; no screw-lock', 0)]}[k]
    for j, (t, _) in enumerate(facts):
        svg.append(f'<text x="{tx:.1f}" y="{zy0 + 22 + j * 27}" font-size="14" fill="#3a383f">{t}</text>')
    svg.append(f'<text x="{tx:.1f}" y="{zy0 + 22 + 5 * 27 + 6}" font-size="12" fill="#77757c">{"Cut-out 18.8 × 5.3 mm (Amphenol: 19.05 × 5.55)" if k == "lock" else "Cut-out 10.55 × 5.55 mm, R1.25, as Amphenol"}</text>')

html = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Locking vs non-locking MUSBR</title>
<style>html,body{{margin:0;background:#fff;font:15px/1.35 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1d1d1f}}
#ttl{{position:absolute;left:26px;top:18px;font-size:21px;font-weight:600}}#sub{{position:absolute;left:26px;top:48px;font-size:14px;color:#55535a;max-width:1340px}}
svg{{position:absolute;left:0;top:0}}svg text{{font-family:system-ui,-apple-system,"Segoe UI",sans-serif}}
#ft{{position:absolute;left:26px;bottom:14px;font-size:12px;color:#77757c;max-width:1340px}}</style></head><body>
<div id="ttl">Non-locking Amphenol: the screws move clear of the nose</div>
<div id="sub">Bottom plate seen from outside, to scale. Without the two lock-screw holes the nose shrinks from 18.5 to about 10 mm wide, so Amphenol puts the panel screws 18.5 mm apart instead of 23.5, and a countersink no longer reaches the opening.</div>
<svg width="1400" height="760" viewBox="0 0 1400 760">
{"".join(svg)}
</svg>
<div id="ft">Cut-outs and screw spacing from Amphenol's recommended panel cut-outs (drawings P-MUSBR-M1CB / M5CB and P-MUSBR-M5C1-X0). The non-locking nose is drawn 0.55 mm smaller than its cut-out, as on the locking part; its exact outline, the flange and the depth behind the plate need the STEP.</div>
<script>window.READY=true</script></body></html>'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'compare_nonlocking.html'), 'w').write(html)
print('ok')
