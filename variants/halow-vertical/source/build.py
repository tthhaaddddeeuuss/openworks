"""HaLow Rev B. mm, antenna +Y, components +Z, sled lower left (0,0).
Generate the manufacturing files and common scene datums with Python 3.9+.
"""
import json
import math
from pathlib import Path
from dataclasses import dataclass
from mesh import save_mesh

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'files'
WIDTH, LENGTH, THICK = 98.9, 218., 1.6
CX, UPS_Y, PI_Y = 47., 14., 112.
HOLES = [(x,y) for x in (-24.5,24.5) for y in (3.5,61.5)]
BATT_POST, PI_POST, HAT_POST = 25., 5., 11.
BORE = 2.9

@dataclass
class Plate:
    name: str
    w: float
    h: float
    t: float
    bolts: list
    ties: tuple = ()
    def cuts(self):
        return [(x,y,BORE) for x,y in self.bolts] + [(x,y,3.2) for x,y in self.ties]
    def outline(self):
        return (0.,0.,self.w,self.h,1.5)

pi = [(CX+x,PI_Y+y) for x,y in HOLES]
ups = [(CX+x,UPS_Y+y) for x,y in HOLES]
turned = [(CX-x,UPS_Y+85-y) for x,y in HOLES]
ties = [(x,y) for x in (80,89) for y in (105,169)] + [(x,y) for x in (7,14) for y in (136,190)]
sled = Plate('sled',WIDTH,LENGTH,THICK,pi+ups+turned,ties)
gauge = Plate('gauge',WIDTH,20,THICK,[(CX-24.5,10),(CX+24.5,10)])

def dimensions():
    return dict(width=WIDTH, length=LENGTH, sheet=THICK, centre=CX,
                piY=PI_Y, upsY=UPS_Y, pi=pi, ups=ups, turned=turned, ties=ties,
                piPost=PI_POST, upsPost=BATT_POST, hatPost=HAT_POST)

def corners(rect):
    x,y,w,h,r=rect
    return [(x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)]

def dxf(part):
    # Closed, bulged polylines keep true radii. Import 1 unit = 1 mm.
    lines=[]
    def pair(code,v):
        lines.extend([str(code),str(v)])
    def item(name,layer):
        pair(0,name)
        pair(8,layer)
    def rounded(rect,layer):
        item('POLYLINE',layer)
        pair(66,1)
        pair(70,1)
        for cx,cy,a in corners(rect):
            for start in [True,False]:
                b=math.radians(a+(0 if start else 90))
                item('VERTEX',layer)
                pair(10,round(cx+rect[4]*math.cos(b),6))
                pair(20,round(cy+rect[4]*math.sin(b),6))
                pair(42,0.414213562373095 if start else 0)
        item('SEQEND',layer)
    pair(0,'SECTION'); pair(2,'HEADER')
    pair(9,'$ACADVER'); pair(1,'AC1009')
    pair(9,'$MEASUREMENT'); pair(70,1)
    pair(0,'ENDSEC'); pair(0,'SECTION'); pair(2,'ENTITIES')
    for x,y,d in part.cuts():
        item('CIRCLE','DRILL')
        pair(10,x); pair(20,y); pair(40,d/2)
    rounded(part.outline(),'PROFILE')
    pair(0,'ENDSEC'); pair(0,'EOF')
    (OUT/(part.name+'.dxf')).write_text('\n'.join(lines)+'\n')

def template():
    doc=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
         '<rect width="210" height="297" fill="white"/>',
         '<g fill="#1d1d1f" font-family="Helvetica,Arial,sans-serif" font-size="3.3">',
         '<text x="15" y="14" font-size="5" font-weight="bold">HaLow sled for the Hammond 1455N2201BK</text>',
         '<text x="15" y="21">Rev B   ·   A4 at 100%   ·   Component side up   ·   Check both 50 mm scales before use</text>']
    for p,x,y in [(sled,15,32),(gauge,15,263)]:
        doc.append(f'<g transform="translate({x} {y+p.h}) scale(1 -1)" fill="none" stroke="#1d1d1f" stroke-width=".15">')
        doc.append(f'<rect width="{p.w}" height="{p.h}" rx="1.5"/>')
        if p is sled:
            for a in [PI_Y,UPS_Y]:
                doc.append(f'<rect x="{CX-28}" y="{a}" width="56" height="85" rx="3" stroke="#77757c" stroke-dasharray="2 1"/>')
        for a,b,d in p.cuts():
            col='#d65d00' if p is sled and (a,b) in turned else '#1d1d1f'
            doc.append(f'<circle cx="{a}" cy="{b}" r="{d/2}" stroke="{col}"/><path d="M{a-1},{b}h2 M{a},{b-1}v2"/>')
        doc.append('</g>')
    def label(x,y,s,bold=False):
        weight=700 if bold else 400
        doc.append(f'<text x="{x}" y="{y}" font-weight="{weight}">{s}</text>')
    label(15,30,'Antenna end',True)
    label(15,260,'Slot gauge   ·   98.9 × 20 × 1.6',True)
    label(52,95,'Pi 4 Model B',True)
    label(49,196,'UPS HAT (D)',True)
    label(126,39,'One flat sled',True)
    for i,line in enumerate(['98.9 × 218 × 1.6 mm','Bare G10 or unclad FR-4','','Dashed lines show the PCBs.','Only cut the solid outline','and the 20 circles.','','12 × Ø2.9 for M2.5 hardware','Use the four Pi holes and one','set of four UPS holes. Orange','marks the rotated UPS set.','','8 × Ø3.2 for cable ties','No countersinks.','','Place the actual boards on this','sheet before cutting. The Pi USB','and Ethernet face the top.']):
        label(126,49+i*5.4,line)
    doc.append('<path stroke="#1d1d1f" stroke-width=".2" d="M128 174v4m0 -2h50m0 -2v4 M128 193h4m-2 0v50m-2 0h4"/>')
    label(145,173,'50 mm')
    label(133,219,'50 mm')
    label(126,269,'For a trial fit only.',True)
    label(126,275,'Use the DXFs for machining.')
    (OUT/'template.svg').write_text('\n'.join(doc+['</g></svg>'])+'\n')

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    (ROOT/'models').mkdir(exist_ok=True)
    for p in (sled,gauge):
        dxf(p)
        save_mesh(p,corners,OUT/(p.name+'.stl'))
    template()
    (ROOT/'models/dims.json').write_text(json.dumps(dimensions(), indent=2)+'\n')
