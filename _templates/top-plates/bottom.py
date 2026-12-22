"""1455J bottom plates. Positive depth runs from the outside into the case."""
from math import cos, sin, sqrt, pi
import drawing as g
from drawing import (X,Y,Z,EDGE,seg,line,lead,rect,circle,axis,arrow,dim,hatch,
                     txt,label,arc,bore)

DASH=(1.9,.85)
W,H=77.90,26.90


def port(w,h,r):
    return [p for i,(x,y) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))
            for p in arc(x*(w/2-r),y*(h/2-r),r,i*pi/2,(i+1)*pi/2,16)]


def hexagon(af):
    return [(af*cos(i*pi/3)/sqrt(3),af*sin(i*pi/3)/sqrt(3)) for i in range(6)]


def isometric(d):
    def features(xy,proj,cut_side):
        if cut_side:
            if d.cup:
                pts=hexagon(23.7)
                for i in (0,-1,-2):
                    a,b=pts[i],pts[i-1]
                    # Show only facets facing the observer.
                    if (a[0]+b[0])-(a[1]+b[1])>0:
                        line([xy(*a,3),xy(*a,17.4),xy(*b,17.4),xy(*b,3)],.27,close=True,fill=1)
            return

        def opening(rims,joins=()):
            mouth=proj(rims[0][0])
            g.c.saveState()
            g.c.clipPath(g.path(mouth,True),stroke=0,fill=0)
            for pts,z in rims[1:]:
                line(proj(pts,z),.2,close=True)
            for p,q in joins:
                line([p,q],.2)
            g.c.restoreState()
            line(mouth,.28,close=True)

        if d.cup:
            a,b=hexagon(21.8),hexagon(20.6)
            joins=[(xy(*p),xy(*q,.6)) for p,q in zip(a,b)]
            joins.extend((xy(*b[i],.6),xy(*b[i],14.4)) for i in (1,2,3))
            opening([(a,0),(b,.6),(b,14.4),(bore(0,0,8.05),14.4)],joins)
        if d.usb:
            w,h,r,_,pitch=d.usb
            pts=port(w,h,r)
            opening([(pts,0),(pts,2.2)])
            for x in (-pitch/2,pitch/2):
                rim=bore(x,0,1.4)
                opening([(bore(x,0,2.6),0),(rim,1.2),(rim,2.2)] if pitch==18.5 else [(rim,0),(rim,2.2)])
    g.iso(d,features)


def edges(d):
    if not d.cup:
        g.edge_views(d)
    if not d.usb and not d.cup:
        return
    # Deep cup uses 1:1 edge views. All other views use the standard base.
    views=[(X,57.5,0,-1),(X,159,0,1),(32,Y,1,-1),(217,Y,1,1)] if d.cup else [
           (X,57.5,0,-1),(X,163,0,1),(22,Y,1,-1),(223,Y,1,1)]
    for cx,cy,side,k in views:
        def uv(a,z):
            s=1 if d.cup else 2
            return (cx+k*s*z,cy-s*a) if side else (cx+s*a,cy+k*s*z)

        def plot(points,visible=False,close=False):
            line([uv(*p) for p in points],.36 if visible else .17,() if visible else (1.22,.72),close)

        if d.cup:
            e=H/2 if side else W/2
            m=.5 if side else 1/sqrt(3)
            b=m*23.7
            plot([(-e,0),(e,0),(e,3),(-e,3)],True,True)
            plot([(-b,3),(-b,17.4),(b,17.4),(b,3)],True)
            for a in ((0,) if side else (-b/2,b/2)):
                plot([(a,3),(a,17.4)],True)
            for sign in (-1,1):
                u=sign*m*20.6
                plot([(sign*m*21.8,0),(u,.6),(u,14.4),(sign*8.05,14.4),(sign*8.05,17.4)])
                v=sign*(9.51 if side else 35.01)
                for j in (-1,1):
                    plot([(v+j*3,0),(v+j*1.85,1.323),(v+j*1.85,3)])
        else:
            w,h,_,p,pitch=d.usb
            for sign in (-1,1):
                a=sign*(h if side else w)/2
                b=sign*(9.2 if side else p)/2
                plot([(a,0),(a,2.2),(b,2.2),(b,3)])
                for x in ((0,) if side else (-pitch/2,pitch/2)):
                    r=x+sign*1.4
                    plot([(x+sign*2.6,0),(r,1.2),(r,2.2)] if pitch==18.5 else [(r,0),(r,2.2)])


def faces(d):
    for rear in (False,True):
        g.face(d,rear)
        cx=Z if rear else X

        def profile(points,hidden=False):
            line([(cx+(-2 if rear else 2)*a,Y-2*b) for a,b in points],
                 .17 if hidden else .38,DASH if hidden else (),True)

        axis(cx,Y-30,cx,Y+30)
        if d.usb:
            w,h,r,p,pitch=d.usb
            profile(port(w,h,r))
            profile(port(p,9.2,1),not rear)
            for x in (cx-pitch,cx+pitch):
                circle(x,Y,2.8,.34)
                if pitch==18.5:
                    circle(x,Y,5.2,.17 if rear else .34,DASH if rear else ())
                axis(x,Y-8,x,Y+8)
        if d.cup:
            profile(hexagon(23.7),not rear)
            profile(hexagon(21.8),rear)
            profile(hexagon(20.6),rear)
            circle(cx,Y,16.1,.37)


def dimensions(d):
    label(395,64,'ISOMETRIE   /   1:1','right')
    label(16,54.5,'OBEN   /   TOP'+('   1:1' if d.cup else ''),'left')
    label(16,164 if d.cup else 166,'UNTEN   /   BOTTOM'+('   1:1' if d.cup else ''),'left',45 if d.cup else 28)
    label(16,79,'LEFT'+('   1:1' if d.cup else ''),'left')
    label(226,79,'RIGHT'+('   1:1' if d.cup else ''))
    label(224,54.5,'2:1   /   FACES' if d.cup else '2:1')
    label(Z,73,'INNEN   /   INSIDE     /     X REVERSED')
    label(59,149.5,'AUSSEN   /   OUTSIDE',maxw=35)
    dim(X-W,X+W,64,92.9,92.9,'77.90')
    dim(X-70.02,X+70.02,72,93,93,'70.02')
    dim(Y-H,Y+H,38 if d.cup else 30,X-70,X-70,'26.90',True)
    dim(Y-19.02,Y+19.02,69 if d.cup else 38,X-70.02,X-70.02,'19.02',True,clear=True)
    for x in (X-(84 if not d.cup else 84.5),X+82.6):
        seg(x,Y+10,x,Y,.44)
        arrow((x,Y),(x,Y+10),3.7)
        txt(x,Y+13.5,'A',3.65,'DIN','mid')
    lead((X+W-2.34,Y+H-2.34),(X+82,148),X+86,'4× R4.00')
    label(Z,157,'4× Ø3.70 THRU     /     X ±35.01     Y ±9.51')
    if d.usb:
        w,h,r,p,pitch=d.usb
        dim(X-pitch,X+pitch,80,Y-7,Y-7,f'{pitch:.2f}')
        dim(Z-p,Z+p,81,Y-9,Y-9,f'{p:.2f}')
        dim(Y-9.2,Y+9.2,Z+p+10,Z+p,Z+p,'9.20',True,clear=True)
        lead((Z-p+.59,Y+8.61),(Z-p-9,148),Z-p-12,'R1.00   /   0.80 DEEP','right')
        lead((X+pitch+2,Y+2),(X+pitch+12,149),X+pitch+15,'2× Ø2.80 THRU')
    elif d.cup:
        dim(Y-20.6,Y+20.6,X-39,X-12,X-12,'20.60 AF',True,clear=True)
        dim(Y-23.7,Y+23.7,Z+42,Z+14,Z+14,'23.70 AF',True,clear=True)
        lead((X+12.59,Y-21.8),(X+25,80),X+30,'0.60 × 45°')
        lead((Z-11.39,Y-11.39),(Z-31,81),Z-34,'Ø16.10','right')
        dim(Z-23.7*2/sqrt(3),Z+23.7*2/sqrt(3),148,Y+1,Y+1,'27.37 REF')
    else:
        lead((Z-74.26,Y-23.26),(Z-61,81),Z-56,'4× Ø6.00 × 82°   /   FAR SIDE')
        label(Z,148,'BLE ANTENNA   /   BOND TO THIS FACE')
        dim(X-70.02,X,80,93,86,'35.01')


def flat_section(d):
    if not d.usb:
        g.section(d)
        return
    label(X,180,'SCHNITT  A-A   /   SECTION   2:1')
    w,_,_,p,pitch=d.usb
    sink=pitch==18.5
    for s in (-1,1):
        a,b=X+s*W,X+s*p
        u,v=X+s*(pitch+2.8),X+s*(pitch-2.8)
        m,n=(X+s*(pitch+5.2),X+s*(pitch-5.2)) if sink else (u,v)
        t=X+s*w
        hatch([(a,192),(m,192),(u,194.4),(u,196.4),(b,196.4),(b,198),(a,198)])
        hatch([(n,192),(t,192),(t,196.4),(v,196.4),(v,194.4)])
        seg(m,192,n,192,.25)
        if sink:
            seg(u,194.4,v,194.4,.22)
        axis(X+s*pitch,187,X+s*pitch,202)
    seg(X-w,192,X+w,192,.24)
    seg(X-p,196.4,X+p,196.4,.24)
    seg(X-p,198,X+p,198,.24)
    dim(X-p,X+p,208,198,198,f'{p:.2f}')
    dim(192,198,212,X+W,X+W,'3.00',True,-10)
    txt(X-W,187,'OUTSIDE',2.88,'DIN')
    txt(X-W,203.5,'INSIDE',2.88,'DIN')
    lead((X+p-2,196.4),(X+p+11,208),X+p+15,'0.80 DEEP')


def cup_section():
    label(55,174,'SCHNITT  A-A   /   SECTION   2:1')
    a,b,e=[f*2/sqrt(3) for f in (21.8,20.6,23.7)]
    for s in (-1,1):
        hatch([(X+s*u,180+v) for u,v in
               [(W,0),(a,0),(b,1.2),(b,28.8),(16.1,28.8),(16.1,34.8),(e,34.8),(e,6),(W,6)]])
    for y,r in [(180,a),(181.2,b),(208.8,b),(214.8,16.1)]:
        seg(X-r,y,X+r,y,.22)
    axis(X,178,X,218)
    dim(180,186,212,X+W,X+W,'3.00',True,10)
    dim(180,208.8,170,X+a,X+b,'14.40',True,clear=True)
    dim(180,214.8,185,X+a,X+e,'17.40',True,clear=True)
    dim(208.8,214.8,79,X-b,X-e,'3.00',True,-11)
    txt(X-W,191,'INSIDE',2.88,'DIN')


def detail(d):
    if d.usb:
        w,h,r,_,pitch=d.usb
        m=3 if pitch>20 else 4
        x,y=354,190
        label(357,166,f'USB-C   /   OUTSIDE   {m}:1')
        line([(x+m*u,y-m*v) for u,v in port(w,h,r)],.36,close=True)
        axis(x-46,y,x+46,y)
        for u in (x-m*pitch/2,x+m*pitch/2):
            circle(u,y,m*1.4,.32)
            if pitch==18.5:
                circle(u,y,m*2.6,.34)
            axis(u,y-13,u,y+13)
        a,b=m*w/2,m*h/2
        dim(x-a,x+a,173,y-b+m*r,y-b+m*r,f'{w:.2f}')
        dim(y-b,y+b,x+12,x+6,x+6,f'{h:.2f}',True,clear=True)
        lead((x-a+.293*r*m,y+b-.293*r*m),(x-a-6,207),x-a-8,f'R{r:.2f}','right')
        label(357,215,'2× Ø5.20 × 90°   /   M2.5' if m==4 else 'PLAIN HOLES   /   BUTTON HEADS')
    elif d.cup:
        label(357,166,'WELL   /   ACROSS FLATS   2:1')
        for s in (-1,1):
            hatch([(355+s*u,177+v) for u,v in [(33,0),(21.8,0),(20.6,1.2),(20.6,28.8),
                                               (16.1,28.8),(16.1,34.8),(23.7,34.8),(23.7,6),(33,6)]])
        for y,r in [(177,21.8),(178.2,20.6),(205.8,20.6),(211.8,16.1)]:
            seg(355-r,y,355+r,y,.22)
        axis(355,174,355,214)
        dim(331.3,334.4,194,191,191,'1.55',out=-10)
        label(355,217,'SECTION THROUGH OPPOSITE FLATS')
    else:
        label(357,166,'CORNER   /   OUTSIDE   5:1')
        x,y=360,195
        line([(331,y-20),*arc(x,y,20,-pi/2,0),(380,210)],.39)
        for r in (15,9.25):
            circle(x+.3,y-.3,r,.35)
        axis(337,y-.3,384,y-.3)
        axis(x+.3,172,x+.3,211)
        dim(x+.3,380,215,209,210,'3.94')
        dim(y-20,y-.3,391,360,382,'3.94',True)
        lead((x+14.14,y-14.14),(383,171),387,'R4.00')


def plate(d,schedule):
    isometric(d)
    faces(d)
    edges(d)
    dimensions(d)
    if d.cup:
        cup_section()
    else:
        flat_section(d)
    g.countersink()
    detail(d)
    rows=[('Case screws','±35.01','±9.51','4× Ø3.70','Outside Ø6.00 × 82°','Hammond bezel')]
    if d.usb:
        w,h,r,p,pitch=d.usb
        rows.extend([('USB-C nose','0.00','0.00',f'{w:.2f} × {h:.2f}  R{r:.2f}',f'Rear {p:.2f} × 9.20 × 0.80','Flange and gasket'),
                     ('Port screws',f'±{pitch/2:.2f}','0.00','2× Ø2.80','Outside Ø5.20 × 90°' if pitch==18.5 else 'Plain through holes',
                      'Flat heads' if pitch==18.5 else 'Button heads')])
    elif d.cup:
        rows.extend([('Hex well','0.00','0.00','20.60 AF × 14.40','Mouth 21.80 AF','Captive nut'),
                     ('Floor bore','0.00','0.00','Ø16.10','Round through 3.00 floor','CAZN socket')])
    else:
        rows.extend([('Plate body','0.00','0.00','77.90 × 26.90','3.00 thick, 4× R4.00','Bezel seat'),
                     ('Antenna','-','-','Unbroken face','Inside, adhesive mount','BLE radio link')])
    schedule(d,'GEOMETRIE   /   FEATURES','OUTSIDE     /     ORIGIN AT PLATE CENTRE     /     +Y UP',
             [('FEATURE',35),('X',22),('Y',22),('SIZE',40),('PROFILE',54),('FUNCTION',42)],rows,
             'AF = ACROSS FLATS     /     DEPTH FROM OUTSIDE' if d.cup else 'NOMINAL DIMENSIONS     /     CHECK PRINT BEFORE ASSEMBLY')
