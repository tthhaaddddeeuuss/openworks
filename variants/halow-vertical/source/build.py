"""OpenWorks HaLow vertical sled, A. Millimetres, no external packages.
XY origin at the frame's lower left, components toward +Z. Individual manufacturing
files use local lower left. Change dimensions here and recheck with verify.py.
"""
import math
from pathlib import Path
from dataclasses import dataclass
from mesh import save_mesh

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'files'
WIDTH, LENGTH, THICK = 74., 228., 1.6
CX, UPS_Y, PI_Y = 34., 16., 121.   # PCB centre X, south edges
REAR, DROP, TRAY_T = 8., 5., 2.    # rear wall to frame underside, spacer, stock
BATT_POST, PI_POST, HAT_POST = 24., 4., 11.
BORE, SINK = 2.9, 5.2              # 90 deg countersink from back of lower plates
TX, TY = CX-28, UPS_Y-15
HOLES = [(x,y) for x in (-24.5,24.5) for y in (3.5,61.5)]

@dataclass
class Plate:
    name: str
    w: float
    h: float
    t: float
    bolts: list
    ties: tuple = ()
    window: tuple = ()
    sink: bool = False
    def cuts(self):
        return [(x,y,BORE) for x,y in self.bolts] + [(x,y,3.2) for x,y in self.ties]
    def outline(self):
        return (0.,0.,self.w,self.h,1.5)

bridges = [(CX+dx,UPS_Y+dy) for dx in (-19,19) for dy in (-9,94)]
pi = [(CX+x,PI_Y+y) for x,y in HOLES]
ups = [(CX+x,UPS_Y+y) for x,y in HOLES]
frame = Plate('frame', WIDTH,LENGTH,THICK,bridges+pi,
              ((60,112),(67,112),(8,219),(15,219),(51,219),(58,219)),
              (CX-29,UPS_Y-3,58,91,2.5))
tray = Plate('tray',56,115,TRAY_T,[(x-TX,y-TY) for x,y in bridges+ups],sink=True)
gauge = Plate('gauge',WIDTH,20,THICK,[(CX-19,10),(CX+19,10)])
foot = Plate('gauge-foot',56,20,TRAY_T,[(9,10),(47,10)],sink=True)
plates = (frame,tray,gauge,foot)

def corners(rect):
    x,y,w,h,r=rect
    return [(x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)]

def dxf(part):
    # Closed, bulged polylines keep true radii. Countersink sizes are a secondary
    # operation, never extra concentric through-cuts. Import 1 unit = 1 mm.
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
    if part.window:
        rounded(part.window,'WINDOW')
    rounded(part.outline(),'PROFILE')
    pair(0,'ENDSEC'); pair(0,'EOF')
    (OUT/(part.name+'.dxf')).write_text('\n'.join(lines)+'\n')

def template():
    doc=['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
         '<rect width="210" height="297" fill="white"/>',
         '<g fill="#182939" font-family="Helvetica,Arial,sans-serif" font-size="3.3">',
         '<text x="16" y="13" font-size="5" font-weight="bold">OPENWORKS   /   HaLow vertical   •   A</text>',
         '<text x="16" y="20">Print A4 at 100%   ·   Check both scales   ·   All parts viewed from the component side</text>']
    for p,x,y,label in [(frame,16,30,'01   FRAME  /  1.6'),(tray,117,30,'02   TRAY  /  2.0'),
                        (gauge,108,170,'03   GAUGE  /  1.6'),(foot,117,211,'04   GAUGE FOOT  /  2.0')]:
        doc += [f'<text x="{x}" y="{y-2}" font-weight="bold">{label}</text>',
                f'<g transform="translate({x} {y+p.h}) scale(1 -1)" fill="none" stroke="#132c40" stroke-width=".15">']
        for box in (p.outline(),p.window):
            if box:
                a,b,w,h,r=box
                doc.append(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="{r}"/>')
        for a,b,d in p.cuts():
            doc.append(f'<circle cx="{a}" cy="{b}" r="{d/2}"/><path d="M{a-1},{b}h2 M{a},{b-1}v2"/>')
            if p.sink:
                doc.append(f'<circle cx="{a}" cy="{b}" r="{SINK/2}" stroke="#b35121" stroke-dasharray=".6 .5"/>')
        doc.append('</g>')
    doc+=['<path stroke="#15293c" stroke-width=".2" d="M16 273v4m0 -2h50m0 -2v4 M97 30h4m-2 0v50m-2 0h4"/>',
          '<text x="32" y="272">50 mm</text><text x="0" y="0" transform="translate(103 47)rotate(90)">50 mm</text>',
          '<text x="108" y="241">Dashed circles mark back countersinks.</text>',
          '<text x="108" y="247">Ø2.9 through, then Ø5.2 × 90° from rear.</text>',
          '<text x="108" y="255">Frame has six larger Ø3.2 tie holes.</text>',
          '<text x="108" y="265">The top edge faces the antenna.</text>',
          '<text x="108" y="271">Check both PCB patterns before cutting.</text>',
          '<text x="16" y="287">Fit template only   /   Use the DXFs for machining   /   Dimensions in mm</text></g></svg>']
    (OUT/'template.svg').write_text('\n'.join(doc)+'\n')

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    for p in plates:
        dxf(p)
        save_mesh(p,corners,SINK,OUT/(p.name+'.stl'))
    template()
