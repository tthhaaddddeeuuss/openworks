"""1455J printed carrier and 1455N sheet carrier. Dimensions in millimetres."""
from math import sqrt, pi
import drawing as g
from drawing import (seg,line,lead,rect,circle,axis,arrow,dim,hatch,txt,label,arc,bore)
from bottom import port

# Printed sled in STL axes. View the board side from below the print.
# The on-paper ordinate is therefore Y = -y_STL.
FIXINGS=[(6,13),(8,-11),(60,-11),(60,11)]
TIES=[(x,y,3.6,1.8) for x in (8,38,68) for y in (-31.8,-27.4,27.4,31.8)]
SLOTS=TIES+[(68,9.5,8,9)]
WALL=[(.8,-22.6),(66,-22.6),(66,-21),(2.4,-21),(2.4,29),(.8,29)]
# Title, X pair, Y pair, through diameter. View the component side.
PATTERNS=[
    ('Pi 4',(22.5,71.5),(115.5,173.5),2.9),
    ('UPS   /   0°',(22.5,71.5),(17.5,75.5),2.9),
    ('UPS   /   180°',(22.5,71.5),(37.5,95.5),2.9),
    ('Power + data ties',(80,89),(105,169),3.2),
    ('Coax ties',(7,14),(136,190),3.2)]
DRILLS=[(x,y,d) for _,xs,ys,d in PATTERNS for x in xs for y in ys]


def outline(half=37):
    return [(0,-half),(96,-half),*arc(96,22.8,7.5,-pi/2,-3*pi/2),(96,half),(0,half)]


def box(x,y,w,h):
    return [(x+u*w/2,y+v*h/2) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]


def iso(long):
    # Use the cradle or populated side as the upper face. Trim all lines
    # inside openings to their visible mouths.
    s=1/3 if long else .5
    def uv(x,y,z):
        if long:
            x,y=y-109,49.45-x
        else:
            x-=48
        return 325+s*(x+y)*sqrt(3)/2,(38.5 if long else 37)+s*((x-y)/2-z)
    def proj(pts,z):
        return [uv(x,y,z) for x,y in pts]
    def cut(pts,top,bot=0,inner=None):
        mouth=proj(pts,top)
        g.c.saveState()
        g.c.clipPath(g.path(mouth,True),stroke=0,fill=0)
        if inner:
            line(proj(inner,.9),.16,close=True)
        line(proj(inner or pts,bot),.16,close=True)
        g.c.restoreState()
        line(mouth,.23,close=True)

    if long:
        p=[(49.45+x,109+y) for x,y in port(98.9,218,1.5)]
        line(proj(p,0),.28,close=True)
        for x,y in (min(p,key=lambda q: uv(*q,0)[0]),max(p,key=lambda q: uv(*q,0)[0])):
            line([uv(x,y,0),uv(x,y,1.6)],.22)
        line(proj(p,1.6),.26,close=True,fill=1)
        for x,y,d in DRILLS:
            cut(bore(x,y,d/2),1.6)
    else:
        line(proj(outline(),0),.25,close=True)
        for x,y in ((0,-37),(96,-37),(96,37),(96,15.3),(96,30.3)):
            line([uv(x,y,0),uv(x,y,1.5)],.25)
        line(proj(outline(),1.5),.26,close=True,fill=1)
        line(proj(outline(34.6),2),.23,close=True,fill=1)
        for x,y in FIXINGS:
            cut(bore(x,y,2.55),2,inner=bore(x,y,1.45))
        for data in SLOTS:
            cut(box(*data),2)
        for i in [3,0,1]:
            a,b=WALL[i:i+2]
            line(proj([a,b],2)+proj([b,a],10),.25,close=True,fill=1)
        line(proj(WALL,10),.25,close=True,fill=1)
    label(395,64,'ISOMETRIE   /   '+('1:3' if long else '1:2'),'right')


def mark(u,v,r):
    axis(u-r,v,u+r,v)
    axis(u,v-r,u,v+r)


def cut_marks(x,top,bottom):
    for y in (top,bottom):
        seg(x,y,x+8,y,.4)
        arrow((x,y),(x+8,y),3.5)
        txt(x+11.5,y,'A',3.65,'DIN','mid')


def rak_faces():
    for back in (False,True):
        def uv(x,y):
            return (364-x if back else 63+x,114+y)
        line([uv(*p) for p in outline()],.4,close=True)
        for y in (-34.6,34.6):
            line([uv(0,y),uv(96,y)],.34 if back else .16,() if back else (1.8,.85))
        line([uv(*p) for p in WALL],.35 if back else .17,() if back else (1.8,.85),True)
        for x,y,w,h in SLOTS:
            u,v=uv(x,y)
            rect(u-w/2,v-h/2,w,h,.28)
        for x,y in FIXINGS:
            u,v=uv(x,y)
            circle(u,v,2.55,.33 if back else .17,() if back else (1.5,.7))
            circle(u,v,1.45,.31)
            mark(u,v,4)
        axis(*uv(-3,0),*uv(99,0))
        u,v=uv(96,22.8)
        mark(u,v,3)
    label(135,162,'PLATINENSEITE   /   BOARD SIDE     1:1')
    label(316,157,'AKKUSEITE   /   CELL SIDE     1:1     /     X REVERSED')
    dim(63,159,68,77,77,'96.00')
    dim(77,151,46,63,63,'74.00',True)
    dim(103,127,55,71,69,'24.00',True)
    dim(71,123,98,103,103,'52.00')
    cut_marks(101,73,155)
    axis(101,73,101,93)
    axis(101,100,101,134)
    axis(101,140,101,155)
    lead((153.697,131.497),(163,120),165,'R7.50')
    dim(114,136.8,179,159,159,'22.80',True,clear=True)
    label(212,82,'BEZUG   /   DATUM','left')
    for i,s in enumerate(['Board view, notch right.','X = 0 at the left edge.','Y = 0 at mid-width.','Positive Y points up.']):
        txt(212,89+5*i,s)
    lead((68,128),(77,137.5),83,'X 6.00   /   Y -13.00')
    dim(298,363.2,69,91.4,91.4,'65.20')
    dim(91.4,143,376,363.2,363.2,'51.60',True)
    dim(85.7,87.5,259,294.2,294.2,'1.80',True,12)
    lead((308,93),(318,102),321,'1.60 WALL')
    lead((295,128),(309,135),312,'8 × 9  LEAD SLOT')
    label(316,165,'WALL LIMITS   /   X 0.80 TO 66.00     Y -29.00 TO +22.60')


def rak_edges():
    for side,k,cx,cy in [(False,-1,63,57),(False,1,63,171),
                         (True,-1,31,114),(True,1,189,114)]:
        def uv(a,z):
            return (cx+k*z,cy+a) if side else (cx+a,cy+k*z)
        def plot(pts,hidden=False,close=False):
            line([uv(*p) for p in pts],.16 if hidden else .34,(1.25,.78) if hidden else (),close)
        if side:
            plot([(-37,0),(37,0),(37,1.5),(34.6,1.5),(34.6,2),(-34.6,2),
                  (-34.6,1.5),(-37,1.5)],close=True)
            plot([(-22.6,2),(-22.6,10),(29,10),(29,2)])
            plot([(-21,2),(-21,10)],k<0)
            for y in (15.3,30.3):
                plot([(y,0),(y,2)],k<0)
        else:
            plot([(0,0),(96,0),(96,2),(0,2)],close=True)
            plot([(0,1.5),(96,1.5)])
            plot([(.8,2),(.8,10),(66,10),(66,2)])
            plot([(2.4,2),(2.4,10)],k<0)
            plot([(88.5,0),(88.5,2)],True)
        for a in set(p[int(side)] for p in FIXINGS):
            for j in (-1,1):
                plot([(a+1.45*j,0),(a+1.45*j,.9),(a+2.55*j,2)],True)
        for a,r in set((p[int(side)],p[2+int(side)]/2) for p in SLOTS):
            for j in (-1,1):
                plot([(a+j*r,0),(a+j*r,2)],True)
    for x,y,s in [(16,52,'OBEN   /   TOP'),(16,177,'UNTEN   /   BOTTOM'),
                  (16,71,'LEFT'),(187,71,'RIGHT')]:
        label(x,y,s,'left')
    dim(47,57,169,129,159,'10.00',True)


def rak_section():
    # A-A through the middle row of four tie slots. The cradle faces up.
    label(112,188,'SCHNITT  A-A   /   SECTION   2:1     /     CELL SIDE UP')
    def uv(y,z):
        return 112+2*y,215-2*z
    spans=[(-37,-32.7),(-30.9,-28.3),(-26.5,26.5),(28.3,30.9),(32.7,37)]
    for a,b in spans:
        profile=[(a,0),(b,0)]
        if b==37:
            profile.extend([(37,1.5),(34.6,1.5)])
        profile.append((min(b,34.6),2))
        if a<0<b:
            profile.extend([(-21,2),(-21,10),(-22.6,10),(-22.6,2)])
        profile.append((max(a,-34.6),2))
        if a==-37:
            profile.extend([(-34.6,1.5),(-37,1.5)])
        hatch([uv(*p) for p in profile])
    for y in (-31.8,-27.4,27.4,31.8):
        for z in (0,2):
            line([uv(y-.9,z),uv(y+.9,z)],.22)
    dim(195,211,54,66.8,66.8,'8.00',True)
    dim(211,215,198,181.2,186,'2.00',True,-10)
    txt(112,201,'OPEN CRADLE',3.05,'DIN','mid')
    # Enlarged transverse section of one tongue.
    label(266,179,'2×   /   GUIDE TONGUE   5:1')
    hatch([(247,207),(284,207),(284,199.5),(272,199.5),(272,197),(247,197)])
    dim(272,284,190,197,199.5,'2.40')
    dim(199.5,207,294,284,284,'1.50',True,-10)
    label(266,215,'DECK WIDTH   /   69.20')
    label(356,179,'4×   /   COUNTERSINK   5:1')
    for s in (-1,1):
        hatch([(356+s*12.75,195),(356+s*22,195),(356+s*22,205),
               (356+s*7.25,205),(356+s*7.25,200.5)])
    for r,y in [(12.75,195),(7.25,200.5),(7.25,205)]:
        seg(356-r,y,356+r,y,.22)
    dim(343.25,368.75,188,195,195,'Ø5.10')
    dim(348.75,363.25,215,205,205,'Ø2.90')
    txt(356,197.8,'90°',3.25,'Text','mid')
    txt(383,200,'CELL SIDE',3.04,'DIN')


def rak(d,schedule):
    rak_faces()
    rak_edges()
    rak_section()
    schedule(d,'BOHRBILD   /   BOARD SIDE','ORIGIN AT LEFT EDGE ON CENTRELINE     /     +X RIGHT     +Y UP',
             [('FEATURE',39),('X',44),('Y',43),('THROUGH',35),('DETAIL',54)],
             [('RAK19007   /   1 + 2','6.00   /   8.00','-13.00   /   +11.00','2× Ø2.90','Paired in order, 90° seats'),
              ('RAK19007   /   3 + 4','60.00','±11.00','2× Ø2.90','Ø5.10 seats on cell side'),
              ('Cable ties','8.00, 38.00, 68.00','±27.40, ±31.80','12× 3.60 × 1.80','All combinations'),
              ('Battery lead','68.00','-9.50','8.00 × 9.00','Slot centre')],
             'DIMENSIONS AT SLOT CENTRES     /     WIDTH ALONG X')


def halow_faces():
    # Rotate the component face clockwise on A3. The lower left corner
    # of the upright template is at the top left on this sheet.
    for back in (False,True):
        s=.5 if back else 1
        def uv(x,y):
            return (401-s*y,83+s*x) if back else (47+y,75+x)
        line([uv(49.45+x,109+y) for x,y in port(98.9,218,1.5)],.4,close=True)
        for x,y,b in DRILLS:
            u,v=uv(x,y)
            circle(u,v,s*b/2,.27 if back else .34)
            mark(u,v,1.7 if back else 3.2)
    label(346.5,73,'RÜCKSEITE   /   REAR   1:2     /     Y REVERSED')
    label(346.5,140,'12× Ø2.90     /     8× Ø3.20     /     THROUGH')
    dim(47,265,59,76,76,'218.00 ±0.20')
    dim(75,173.9,30,48,48,'98.90 ±0.10',True)
    dim(97.5,146.5,39,64.5,64.5,'49.00',True)
    dim(47+115.5,47+173.5,67,97.5,97.5,'58.00')
    cut_marks(220.5,71,178)
    for x,s in [(64.5,'2'),(84.5,'3'),(122.5,'2'),(142.5,'3'),(162.5,'1'),(220.5,'1')]:
        axis(x,101,x,143)
        circle(x,108,3.12,.2,fill=1)
        txt(x,108,s,3.3,'DIN','mid')
    for y in (97.5,146.5):
        axis(61,y,224,y)
    # Thin phantom outlines indicate board positions, not machining.
    for x,t in ((61,'UPS HAT (D)'),(159,'PI 4 + RADIO')):
        line([(x,94),(x+85,94),(x+85,150),(x,150)],.15,(7,1,1,1,1,1),True)
        label(x+42.5,122,t)
    dim(146,159,85,94,94,'13.00')
    lead((264.56,173.46),(258,180),254,'4× R1.50','right')
    lead((153.13,156.13),(161,164),164,'4   /   POWER + DATA')
    lead((184.43,82.72),(193,87),196,'5   /   COAX')
    label(78,180,'BAUTEILSEITE   /   COMPONENTS   1:1')
    label(197,180,'ANTENNA END')
    seg(213,180,215,180)
    arrow((218,180),(213,180),3)
    txt(43,70,'0',3.3,'DIN')
    seg(47,70,62,70)
    arrow((62,70),(47,70))
    txt(67,70,'+Y',3.1,'DIN','mid')
    seg(44,75,44,86)
    arrow((44,86),(44,75))
    txt(44,89,'+X',3.1,'DIN','mid')


def halow_edges():
    for side,x,y in [(False,47,45),(False,47,188),(True,18,75),(True,279,75)]:
        def uv(a,z):
            return (x+z,y+a) if side else (x+a,y+z)
        n=98.90 if side else 218
        line([uv(0,0),uv(n,0),uv(n,1.6),uv(0,1.6)],.36,close=True)
        for a,b in set((p[0 if side else 1],p[2]) for p in DRILLS):
            for j in (-1,1):
                line([uv(a+j*b/2,0),uv(a+j*b/2,1.6)],.16,(.65,.3))
    for x,y,t in [(16,46,'OBEN   /   TOP'),(16,189,'UNTEN   /   BOTTOM'),(14,68,'LEFT'),(274,68,'RIGHT')]:
        label(x,y,t,'left')


def halow_section():
    label(146,199,'SCHNITT  A-A   /   SECTION   2:1     /     REAR FACE UP')
    for a,b in [(0,21.05),(23.95,70.05),(72.95,98.9)]:
        x,u=47+2*a,47+2*b
        hatch([(x,207),(u,207),(u,210.2),(x,210.2)])
    for x in (92,190):
        for y in (207,210.2):
            seg(x-2.9,y,x+2.9,y,.22)
        axis(x,204,x,215)
    dim(207,210.2,273,244.8,244.8,'1.60 ±0.10',True,-10)
    label(346,150,'BEFESTIGUNG   /   FIXINGS     5:1')
    for x,b,t in ((316,2.9,'12×   /   1 + 2 + 3'),(378,3.2,'8×   /   4 + 5')):
        r=2.5*b
        circle(x,174,r,.36)
        mark(x,174,r+2.5)
        dim(x-r,x+r,159,174,174,f'Ø{b:.2f}')
        for k in (-1,1):
            a,c=x+k*r,x+k*18
            hatch([(a,192),(c,192),(c,200),(a,200)])
        for y in (192,200):
            seg(x-r,y,x+r,y,.22)
        axis(x,189,x,203)
        label(x,209,t)
    label(346,216,'PLAIN BORES   /   DEBURR BOTH FACES')


def halow(d,schedule):
    halow_faces()
    halow_edges()
    halow_section()
    def positions(pair):
        return '   /   '.join(f'{v:.2f}' for v in pair)
    schedule(d,'BOHRBILD   /   DRILL PATTERN','COMPONENT FACE     /     ORIGIN AT 0     /     +X DOWN     +Y RIGHT',
             [('POS.',14),('GROUP',42),('X',45),('Y',48),('THROUGH',30),('USE',36)],
             [(k,t,positions(xs),positions(ys),f'4× Ø{b:.2f}',note)
              for k,(t,xs,ys,b),note in zip('12345',PATTERNS,
                  ['Pi spacers','Standard','Alternative','USB leads','RF lead'])],
             'ALL X AND Y COMBINATIONS     /     BOARD OUTLINES FOR REFERENCE')


def sled(d,schedule):
    long=d.code.startswith('OW-1455N')
    iso(long)
    (halow if long else rak)(d,schedule)
