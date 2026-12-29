"""A3 vector drawing template. Page coordinates in mm, measured from top left."""
from math import cos, sin, pi, sqrt, hypot, asin
import os
from datetime import datetime, timezone
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from plates import PLATES, OUT, DATE, MODEL_REV, PRINT

W, H = 420, 297
THIN, MID, EDGE = .16, .25, .42
X, Y, Z = 124.5, 114, 324
FONTS = Path(os.getenv('OW_FONTS', '/System/Library/Fonts/Supplemental'))
for key, name, family in [('DIN', 'DIN Alternate Bold', 'DINAlternate-Bold'),
                          ('Narrow', 'Arial Narrow', 'ArialNarrow'),
                          ('Text', 'Arial', 'ArialMT')]:
    fontfile = FONTS / (name+'.ttf')
    if not fontfile.exists():
        from sheet_fonts import sheet_font
        # The companion sets contain the widest symbol coverage in each face.
        ref = 'sleds/OW-sleds.pdf' if key=='Text' else 'bottom-plates/OW-1455J-bottom-plates.pdf'
        fontfile = sheet_font(OUT.parent/ref, family)
    pdfmetrics.registerFont(TTFont(key, fontfile))


def path(pts, close=False):
    p = c.beginPath()
    p.moveTo(pts[0][0], H-pts[0][1])
    for x,y in pts[1:]:
        p.lineTo(x, H-y)
    if close:
        p.close()
    return p


def line(pts, width=THIN, dash=(), close=False, fill=None):
    c.setLineWidth(width)
    c.setDash(list(dash))
    if fill is not None:
        c.setFillGray(fill)
    c.drawPath(path(pts, close), stroke=int(width>0), fill=int(fill is not None))
    c.setFillGray(0)
    c.setDash()


def seg(x,y,u,v,w=THIN,dash=()):
    line([(x,y),(u,v)], w, dash)


def rect(x,y,w,h,pen=THIN,fill=None):
    line([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],pen,close=True,fill=fill)


def circle(x,y,r,pen=EDGE,dash=(),fill=None):
    c.setLineWidth(pen)
    c.setDash(list(dash))
    if fill is not None:
        c.setFillGray(fill)
    c.circle(x,H-y,r,stroke=int(pen>0), fill=int(fill is not None))
    c.setFillGray(0)
    c.setDash()


def txt(x,y,s,h=3.45,font='Narrow',a='left',ang=0,maxw=None,spacing=0):
    missing = {ch for ch in s if not pdfmetrics.getFont(font).face.charToGlyph.get(ord(ch))}
    if missing:
        raise ValueError(f'{font} lacks {missing}. Set OW_FONTS to the original TTF directory.')
    width=pdfmetrics.stringWidth(s,font,h) + max(0,len(s)-1)*spacing
    scale=min(1,maxw/width) if maxw and width else 1
    if scale < .83:
        print('Check label fit',round(scale,2),s)
    c.saveState()
    c.translate(x,H-y)
    c.rotate(ang)
    c.scale(scale,1)
    t=c.beginText(-width*{'left':0,'mid':.5,'right':1}[a],-h*.34)
    t.setFont(font,h)
    t.setCharSpace(spacing)
    t.textOut(s)
    c.drawText(t)
    c.restoreState()


def label(x,y,s,a='mid',maxw=None):
    txt(x,y,s,3.04,'DIN',a,maxw=maxw,spacing=.24)


def arrow(tip,tail,size=2.8):
    dx,dy=tail[0]-tip[0],tail[1]-tip[1]
    k=size/hypot(dx,dy)
    u,v=dx*k,dy*k
    x,y=tip
    line([tip,(x+u-v*.14,y+v+u*.14),(x+u+v*.14,y+v-u*.14)],0,close=True,fill=0)


def lead(p,q,x,s,a='left',size=3.45):
    line([p,q,(x,q[1])])
    arrow(p,q,2.4)
    txt(x+(1.15 if a=='left' else -1.15),q[1],s,size,'Narrow',a)


def dim(x1,x2,y,y1,y2,s,rot=False,out=0,pen=THIN,clear=False):
    # Local horizontal dimension, rotated clockwise for vertical measurements.
    def m(x,y):
        return (y,x) if rot else (x,y)
    for x,b in ((x1,y1),(x2,y2)):
        if b is not None:
            sign=1 if y>b else -1
            line([m(x,b+sign*.9),m(x,y+sign*1.6)],pen)
    ext=4 if x2-x1<9 else 0
    p,q=m(x1,y),m(x2,y)
    line([m(x1-ext,y),m(x2+ext,y)],pen)
    arrow(p,m(x1-1,y) if ext else q)
    arrow(q,m(x2+1,y) if ext else p)
    at=(x1+x2)/2 if not out else (x1 if out<0 else x2)+out
    if clear:
        length=pdfmetrics.stringWidth(s,'Text',3.42)
        rect(y-4.4,at-length/2-.65,3.72,length+1.3,0,1)
    txt(*m(at,y-2.55),s,3.42,'Text','mid',90 if rot else 0)


def axis(x,y,x1,y1):
    seg(x,y,x1,y1,.15,(6,1.05,1,1.05))


def frame():
    rect(9,9,402,279,.48)
    for i in range(12):
        x=9+33.5*i
        for y,dy in [(9,-1),(288,1)]:
            txt(x+16.75,y+dy*3.65,str(12-i),3.05,'DIN','mid')
            if i:
                seg(x,y,x,y+dy*5.7,.18)
    for i,k in enumerate('HGFEDCBA'):
        y=9+279*i/8
        for x,dx in [(9,-1),(411,1)]:
            txt(x+dx*3.6,y+279/16,k,3.05,'DIN','mid')
            if i:
                seg(x,y,x+dx*5.7,y,.18)
    for x,dx in [(9,-1),(411,1)]:
        for y,dy in [(9,-1),(288,1)]:
            seg(x,y,x+dx*5,y+dy*5,.22)
        seg(x-3*dx,H/2,x+dx*6.4,H/2,.5)
    for y,dy in [(9,-1),(288,1)]:
        seg(W/2,y-3*dy,W/2,y+dy*6.4,.5)


def notes(columns,purpose,process,mounting):
    for (x,w),(title,body) in zip(columns, [
            ('VERWENDUNG   /   INTENDED USE',purpose),
            ('FERTIGUNG   /   PROCESS',process),
            ('MONTAGE   /   ASSEMBLY',mounting)]):
        label(x,17,title,'left',w)
        seg(x,20.7,x+w-2,20.7,.18)
        for k,s in enumerate(body):
            txt(x,25+k*4.85,s,3.52,'Narrow',maxw=w-1)


def header(d):
    process = (('6061-T6 aluminium, 3.00 thick. Bead blast and', 'black anodise. Break sharp edges 0.20 maximum.',
                'Inspect the USB-C opening after finishing.') if d.cnc else
                (('STL for print trials. Place the outer face down.', 'Use the STEP for nominal geometry. Confirm the',
                  'material and finish before ordering parts.') if d.tracker else PRINT))
    if d.stock:
        process=('Modify the supplied aluminium panel. Align the', 'template on the outside, drill pilots, open the holes',
                 'and file both flats. Deburr both faces.')
    columns = [(16,66),(86,66),(156,66)] if d.full_size else [(16,74),(96,74),(176,77)]
    notes(columns,d.purpose,process,d.mounting)
    # All sheets use third-angle projection.
    label(16,54.5,'OBEN   /   TOP','left',27)
    label(16,166,'UNTEN   /   BOTTOM','left',28)
    label(16,79,'LEFT','left')
    label(226,79,'RIGHT')
    label(214 if d.full_size else 225,54.5,'2:1')
    label(324,73,'INNEN   /   INSIDE     /     X REVERSED')
    label(52.5,149.5,'AUSSEN   /   OUTSIDE',maxw=35)
    if d.full_size:
        label(404,16,'ISOMETRIE   /   1:1','right')
        full_size(d)
    else:
        x,y=(402,43) if d.number=='114' else (395,64)
        label(x,y,'ISOMETRIE   /   1:1','right')


def arc(x,y,r,a,b,n=48):
    return [(x+r*cos(a+(b-a)*i/n),y+r*sin(a+(b-a)*i/n)) for i in range(n+1)]


def outline(d):
    w,h,_=d.size
    a,b=w/2-4,h/2-4
    p=[]
    for i,(x,y) in enumerate([(a,b),(-a,b),(-a,-b),(a,-b)]):
        p.extend(arc(x,y,4,i*pi/2,(i+1)*pi/2,24))
    return p


def bore(x,y,r,flat=None):
    theta=asin(min(1,flat/r)) if flat else pi/2
    return arc(x,y,r,pi-theta,2*pi+theta,148)


def screws():
    return [(s*35.01,t*9.51) for s in (-1,1) for t in (-1,1)]


def bolts(f):
    if f.square:
        for x in (-1,1):
            for y in (-1,1):
                yield f.x+x*f.square/2,y*f.square/2


def stroke():
    return [(2.78820,9.71383),(3.45394,9.49752),(4.19558,11.78005),(3.52984,11.99636)]


def face(d,inside):
    cx,m=(Z,-2) if inside else (X,2)
    uv=lambda x,y:(cx+m*x,Y-2*y)
    w,h,_=d.size
    x0=cx-w
    c.setLineWidth(EDGE)
    c.roundRect(x0,H-Y-h,2*w,2*h,8,stroke=1,fill=0)
    axis(x0-3,Y,x0+2*w+3,Y)
    for x,y in screws():
        u,v=uv(x,y)
        circle(u,v,5.715 if d.stock else 6,.19 if inside else .36,(1.6,.85) if inside else ())
        circle(u,v,3.5 if d.stock else 3.7,.36)
        axis(u-7.9,v,u+7.9,v)
        axis(u,v-7.9,u,v+7.9)
    for k,f in enumerate(d.stations):
        u,v=uv(f.x,0)
        if f.height:
            line([uv(x,y) for x,y in bore(f.x,0,f.bore/2,f.flat)],.38,close=True)
        else:
            circle(u,v,f.bore,.38)
        if f.recess:
            circle(u,v,f.recess[0],.36 if inside else .18,() if inside else (2.1,1))
        r=max(f.bore, f.recess[0] if f.recess else 0)
        axis(u,v-r-3,u,v+r+3)
        for x,y in bolts(f):
            p,q=uv(x,y)
            circle(p,q,f.bolt,.34)
            axis(p-f.bolt-1.6,q,p+f.bolt+1.6,q)
            axis(p,q-f.bolt-1.6,p,q+f.bolt+1.6)
    if d.marked:
        u,v=uv(d.stations[1].x-3.49189,10.74694)
        pen,dash=(.16,(1,.6)) if inside else (.30,())
        for r in (1.2,2.4):
            circle(u,v,r,pen,dash)
        line([uv(d.stations[1].x+x,y) for x,y in stroke()],pen,dash,True)


def edge_views(d):
    # Z depth is measured inward from the marked face. In third angle the
    # marked surface is nearest to the principal view on each folded edge.
    w,h,t=d.size
    for cx,cy,k,side in [(X,54.5,-1,False),(X,166,1,False),
                         (19, Y,-1,True),(226,Y,1,True)]:
        def uv(a,z):
            b=k*(2*z-t)
            return (cx+b,cy-2*a) if side else (cx+2*a,cy+b)
        end=h/2 if side else w/2
        seen=set()
        def hidden(pt,qt):
            p,q=uv(*pt),uv(*qt)
            key=tuple(round(v,3) for v in p+q)
            if key not in seen:
                seen.add(key)
                line([p,q],.17,(1.25,.78))
        for sign in (-1,1):
            centre=sign*(9.51 if side else 35.01)
            for s in (-1,1):
                head,hole,depth=(2.8575,1.75,1.274) if d.stock else (3,1.85,1.323)
                hidden((centre+s*head,0),(centre+s*hole,depth))
                hidden((centre+s*hole,depth),(centre+s*hole,t))
        for f in d.stations:
            for s in (-1,1):
                a=(f.flat if s==1 else -f.bore/2) if side else f.x+s*f.bore/2
                z=t-(f.recess[1] if f.recess else 0)
                hidden((a,0),(a,z))
                if f.recess:
                    b=(0 if side else f.x)+s*f.recess[0]/2
                    hidden((a,z),(b,z))
                    hidden((b,z),(b,t))
            for x,y in bolts(f):
                for s in (-1,1):
                    a=(y if side else x)+s*f.bolt/2
                    hidden((a,0),(a,t))
        if d.marked:
            for low,high in ([(9.547,11.947),(10.147,11.347),(9.498,11.996)] if side
                             else [(-4.692,-2.292),(-4.092,-2.892),(2.788,4.196)]):
                if not side:
                    low+=d.stations[1].x
                    high+=d.stations[1].x
                hidden((low,0),(low,.6))
                hidden((low,.6),(high,.6))
                hidden((high,0),(high,.6))
        line([uv(-end,0),uv(end,0),uv(end,t),uv(-end,t)],EDGE,close=True)


def full_size(d):
    # Physical size on A3. This inset and its bar can also be printed as a
    # selection at 100% on smaller paper. Through holes are alignment targets.
    x,y=273,35
    w,h,_=d.size
    label(x,16,'1:1   /   OUTSIDE     /     PRINT AT 100%')
    c.setLineWidth(.2)
    c.roundRect(x-w/2,H-y-h/2,w,h,4,stroke=1,fill=0)
    for f in d.stations:
        pts=bore(f.x,0,f.bore/2,f.flat if f.height else None)
        line([(x+u,y-v) for u,v in pts],.2,close=True)
        for u,v in bolts(f):
            circle(x+u,y-v,f.bolt/2,.16)
            seg(x+u-.85,y-v,x+u+.85,y-v,.12)
            seg(x+u,y-v-.85,x+u,y-v+.85,.12)
    for u,v in screws():
        circle(x+u,y-v,1.75 if d.stock else 1.85,.16)
    for u,v in screws()+[(f.x,0) for f in d.stations]:
        length=1.15 if v else 1.85
        seg(x+u-length,y-v,x+u+length,y-v,.12)
        seg(x+u,y-v-length,x+u,y-v+length,.12)
    seg(x-50,57,x+50,57,.20)
    for k in range(-5,6):
        u=x+10*k
        seg(u,57,u,53.8 if k%5==0 else 55.35,.2)
    for k,s in ((-50,'0'),(0,'50'),(50,'100 mm')):
        txt(x+k,60.8,s,2.95,'DIN','mid')


def iso(d, extra=None):
    # Isometric projection of the two faces, with the back contours clipped
    # to the front openings. No hidden edges are drawn in this view.
    def xy(x,y,z=0):
        return (362 if d.full_size else 325)+(x+y)*sqrt(3)/2,38+(x-y)/2+z
    def proj(points,z=0):
        return [xy(u,v,z) for u,v in points]
    t=d.size[2]
    p=outline(d)
    if extra:
        extra(xy,proj,cut_side=True)
    line(proj(p,t),.30,close=True,fill=1)
    for i in (12,62):
        line([xy(*p[i]),xy(*p[i],t)],.3)
    line(proj(p),.32,close=True,fill=1)

    def cut(x,y,r,flat=None,back=None,z=t,cs=False):
        pts=bore(x,y,r,flat)
        mouth=proj(pts)
        c.saveState()
        c.clipPath(path(mouth,True),stroke=0,fill=0)
        if cs:
            line(proj(bore(x,y,back),1.274 if d.stock else 1.323),.19,close=True)
        line(proj(bore(x,y,back or r,flat if not back else None),z),.19,close=True)
        if flat:
            for pt in (pts[0],pts[-1]):
                line([xy(*pt),xy(*pt,z)],.18)
        c.restoreState()
        line(mouth,.25,close=True)
    if extra:
        extra(xy,proj,cut_side=False)
    for x,y in screws():
        cut(x,y,2.8575 if d.stock else 3,back=1.75 if d.stock else 1.85,cs=True)
    for f in d.stations:
        cut(f.x,0,f.bore/2,f.flat if f.height else None,z=t-f.recess[1] if f.recess else t)
        for x,y in bolts(f):
            cut(x,y,f.bolt/2)
    if d.marked:
        for r in (.6,1.2):
            line(proj(bore(d.stations[1].x-3.49189,10.74694,r)),.18,close=True)
        line(proj([(d.stations[1].x+x,y) for x,y in stroke()]),.18,close=True)


def dimensions(d):
    # Chain and envelope dimensions to a common outside-face origin.
    w,h,t=d.size
    dim(X-w,X+w,64,92.9,92.9,f'{w:.2f}')
    dim(X-70.02,X+70.02,72,93,93,'70.02')
    mid=X+2*d.stations[1].x
    for f in (d.stations[0],d.stations[-1]):
        x=X+2*f.x
        dim(min(mid,x),max(mid,x),80,96,96,f'{abs(x-mid)/2:.2f}')
    dim(Y-h,Y+h,30,X-70,X-70,f'{h:.2f}',True)
    dim(Y-19.02,Y+19.02,38,X-70.02,X-70.02,'19.02',True)

    for x in (X-82.6,X+82.6):
        seg(x,Y+10,x,Y,.44)
        arrow((x,Y),(x,Y+10),3.7)
        txt(x,Y+13.5,'A',3.65,'DIN','mid')
    # The station numbers reference the coordinate schedule.
    for i,f in enumerate(d.stations):
        u=X+2*f.x
        seg(u, Y+max(f.bore,f.recess[0] if f.recess else 0)+3, u,146,.16)
        circle(u,149.5,3.55,.25,fill=1)
        txt(u,149.5,str(i+1),3.45,'DIN','mid')
    lead((X+w-2.34,Y+h-2.34),(X+82,148),X+86,'AS SUPPLIED' if d.stock else '4× R4.00')
    # The back view is horizontally reversed. Show each bore leader and
    # the height from the opposite tangent for all anti-rotation flats.
    for i,f in enumerate(d.stations):
        x=Z-2*f.x
        r=f.recess[0] if f.recess else f.bore
        bore_note='Ø%.2f'%r
        if d.cnc and i==2:
            bore_note+=' +0.05/0'
        if f.recess:
            bore_note+=' × %.2f DP'%f.recess[1]
        a=(.72 if i!=2 else -.72) if f.height else (.3 if f.square else .62)
        u=x+(6 if f.square else (13.5 if a>0 else -13.5))
        if d.number=='114' or (d.number=='211' and f.square):
            a,u=.24,x+9
        lead((x+r*a,Y-r*sqrt(1-a*a)),(u,81.3),u-3 if a>0 else u+3,
             bore_note,'right' if a>0 else 'left',3.35)
        if f.height:
            offset=sqrt(f.bore**2-(f.flat*2)**2)
            s=f'{f.height:.2f}'+(' +0.05/0' if d.cnc and i==2 else '')
            side=1 if i==2 else -1
            base=x+side*(f.bore+(7.6 if side>0 else 4.7))
            dim(Y-2*f.flat,Y+f.bore,base,x+side*offset,x,s,True,clear=True)
        elif f.square:
            dx=f.square
            if d.number in ('114','211'):
                # Leave the space next to the case screw seats clear.
                dim(x-dx,x+dx,147.2,Y+dx,Y+dx,f'{f.square:.2f} SQ')
                continue
            dim(x-dx,x+dx,147.2,Y+dx,Y+dx,f'{f.square:.2f}')
            dim(Y-dx,Y+dx,x+(-1 if i==2 else 1)*(dx+7),x+(-1 if i==2 else 1)*dx,
                x+(-1 if i==2 else 1)*dx,f'{f.square:.2f}',True,clear=True)
    fixing='4× Ø3.50 EXISTING' if d.stock else '4× Ø3.70 THRU'
    label(Z,157,fixing+'     /     X ±35.01     Y ±9.51')


def hatch(pts):
    c.saveState()
    c.clipPath(path(pts,True),stroke=0,fill=0)
    x0,y0=map(min,zip(*pts))
    x1,y1=map(max,zip(*pts))
    for k in range(int((x0-y1)/2.3)-2,int((x1-y0)/2.3)+2):
        seg(k*2.3+y0,y0,k*2.3+y1,y1,.15)
    c.restoreState()
    line(pts,.36,close=True)


def section(d):
    label(X,180,'SCHNITT  A-A   /   SECTION   2:1')
    w,_,t=d.size
    y0,y1=195-t,195+t
    a=[(X-w,y1),(X-w,y0)]
    for f in d.stations:
        x=X+2*f.x
        r=f.bore
        a.append((x-r,y0))
        b=[(x+r,y0)]
        if f.recess:
            rw,h=f.recess[0],f.recess[1]*2
            a.extend([(x-r,y1-h),(x-rw,y1-h),(x-rw,y1)])
            b.extend([(x+r,y1-h),(x+rw,y1-h),(x+rw,y1)])
        else:
            a.append((x-r,y1))
            b.append((x+r,y1))
        hatch(a)
        a=b[::-1]
        axis(x,y0-3,x,y1+4)
        if r<5:
            lead((x+r,y1-2),(x+r+5,206),x+r+8,'Ø%.2f'%r)
        else:
            dim(x-r,x+r,207,y1 if not f.recess else y1-2*f.recess[1],
                y1 if not f.recess else y1-2*f.recess[1],'Ø%.2f'%r)
        # Back walls of the cutouts in full section.
        seg(x-r,y0,x+r,y0,MID)
        if f.recess:
            seg(x-r,y1-2*f.recess[1],x+r,y1-2*f.recess[1],MID)
            seg(x-f.recess[0],y1,x+f.recess[0],y1,MID)
        else:
            seg(x-r,y1,x+r,y1,MID)
    hatch(a+[(X+w,y0),(X+w,y1)])
    dim(y0,y1,212,X+w,X+w,f'{t:.2f}',True,-10)
    txt(X-w,187,'OUTSIDE',2.88,'DIN')
    txt(X-w,203.5,'INSIDE',2.88,'DIN')


def stock_detail(f,x,label_text):
    y=191
    r=f.bore
    b=f.flat*2
    label(x,166,label_text)
    line([(x+u,y-v) for u,v in bore(0,0,r,b)],.38,close=True)
    axis(x-r-3,y,x+r+3,y)
    axis(x,y-b-3,x,y+r+2)
    dim(x-r,x+r,214,y,y,'Ø%.2f'%f.bore)
    dim(y-b,y+r,x+r+9,x+sqrt(r*r-b*b),x,'%.2f'%f.height,True)


def countersink():
    x,y=269,185
    label(x,166,'4×   /   COUNTERSINK   5:1')
    for k in (-1,1):
        a,b,e=x+k*15,x+k*9.25,x+k*21
        hatch([(a,y),(e,y),(e,y+15),(b,y+15),(b,y+6.615)])
    seg(x-15,y,x+15,y,.25)
    seg(x-9.25,y+6.615,x+9.25,y+6.615,.21)
    seg(x-9.25,y+15,x+9.25,y+15,.21)
    axis(x,y-4,x,y+19)
    dim(x-15,x+15,y-8,y,y,'Ø6.00')
    dim(x-9.25,x+9.25,y+23,y+15,y+15,'Ø3.70')
    rect(x-3.5,y+1.5,7,3.85,0,1)
    txt(x,y+3.45,'82°',3.45,'Text','mid')
    label(x,215,'OUTSIDE   /   #6 FLAT HEAD')


def feature(d):
    x,y=357,185
    if d.number=='211':
        # Detail the new round SMA opening and four fixing holes.
        f=d.stations[2]
        x,y=351,190
        label(357,166,'3   /   SMA FLANGE   3:1')
        r=f.square*1.5
        circle(x,y,f.bore*1.5,.36)
        axis(x-12,y,x+12,y)
        axis(x,y-12,x,y+12)
        for u,v in bolts(f):
            a,b=x+3*(u-f.x),y-3*v
            circle(a,b,1.5*f.bolt,.34)
            axis(a-6,b,a+6,b)
            axis(a,b-6,a,b+6)
        dim(x-r,x+r,213,y+r,y+r,'%.2f'%f.square)
        dim(y-r,y+r,x+24,x+r,x+r,'%.2f'%f.square,True)
        lead((x-r-3,y-r-2.7),(x-22,y-18),x-25,'4× Ø%.2f'%f.bolt,'right',3.3)
    elif d.tracker:
        label(x,166,'3   /   SMA FLAT   5:1')
        cx=x-6
        line([(cx+u,y+6-v) for u,v in bore(0,0,16.25,13.75)],.39,close=True)
        axis(cx-19,y+6,cx+20,y+6)
        axis(cx,y-11,cx,y+25)
        dim(cx-16.25,cx+16.25,214,y+6,y+6,'Ø6.50')
        dim(y-7.75,y+6,cx+24,cx+8.66,cx,'2.75',True)
    else:
        f=d.stations[0] if d.number=='113' else d.stations[1]
        w,r,dep=f.recess[0]*2,f.bore*2,f.recess[1]*4
        label(x,166,('2×   /   TNC SEAT' if d.number=='113' else '2   /   SWITCH POCKET')+'   4:1')
        for k in (-1,1):
            a,b,e=x+k*r,x+k*w,x+k*(w+6)
            hatch([(a,y),(e,y),(e,y+12),(b,y+12),(b,y+12-dep),(a,y+12-dep)])
        seg(x-r,y+12-dep,x+r,y+12-dep,.26)
        seg(x-r,y,x+r,y,MID)
        seg(x-w,y+12,x+w,y+12,MID)
        axis(x,y-4,x,y+16)
        dim(x-r,x+r,y-8,y,y,'Ø%.2f'%f.bore)
        dim(x-w,x+w,207,y+12,y+12,'Ø%.2f'%f.recess[0])
        dim(y+12-dep,y+12,x+w+12,x+w,x+w,'%.2f'%f.recess[1],True,-10)
        label(x,215,'INSIDE   /   RECESS DEPTH')


def schedule(d):
    # Small labels and rules use the same hierarchy across the drawing set.
    xs=[9,21,59,80,103,127,166,224]
    def row(y,cells,head=False):
        for a,b,s in zip(xs,xs[1:],cells):
            txt((a+b)/2,y,s,2.95 if head else 3.42,'DIN' if head else 'Narrow','mid',maxw=b-a-2)
    seg(9,222,411,222,.43)
    label(13,226.25,'BOHRBILD   /   OPENING SCHEDULE','left')
    txt(220,226.25,'OUTSIDE ORIGIN AT PLATE CENTRE    /    ALL STATIONS ON Y = 0',2.94,'Narrow','right')
    for y in [230,237,245,253,261]:
        seg(9,y,224,y,.26 if y in (230,237,261) else THIN)
    for x in xs[1:-1]:
        seg(x,230,x,261)
    row(233.5,['POS.', 'INTERFACE', 'X', 'BORE Ø', 'FLAT H', 'FUNCTION', 'REAR RECESS / FIXING'],True)
    for i,f in enumerate(d.stations):
        note='Through'
        if f.square:
            note='4× Ø%.2f on %.2f square'%(f.bolt, f.square)
        elif f.recess:
            note='Ø%.2f × %.2f deep'%f.recess
        elif f.height:
            note='Flat towards +Y'
        row(241+i*8,[str(i+1),f.name,('%+.2f'%f.x if f.x else '0.00'),'%.2f'%f.bore,
            '%.2f'%f.height if f.height else '-',f.note,note])
    label(13,265.4,'PRÜFHINWEISE   /   INSPECTION','left')
    txt(220,265.4,'H = LOWER TANGENT TO FLAT     /     BORES THROUGH UNLESS SHOWN',2.85,'Narrow','right')
    for i,s in enumerate(d.checks):
        txt(13,271.3+i*5.65,f'0{i+1}',3.16,'DIN')
        txt(21.3,271.3+i*5.65,s,3.54,'Narrow',maxw=199)


def identity(d, *, enclosure='HAMMOND  1455J1201BK', scale='2:1', material=None,
             finish=None, kind='DECKPLATTE', date=DATE, revision=MODEL_REV,
             instruction=None, fields=None):
    seg(224,222,224,288,.44)
    for y in (234,248,272):
        seg(224,y,411,y,.35)
    for x,y,z in [(297,222,248),(343,222,248),(365,222,234),(388,222,234),
                  (365,234,248),(297,248,272),(264,272,288),(297,272,288),
                  (366,272,288),(385,272,288)]:
        seg(x,y,x,z,.24)
    def cell(x,y,w,title,value,size=3.55):
        txt(x+2.6,y+2.65,title,2.38,'Narrow',maxw=w-4)
        txt(x+2.6,y+8.1,value,size,'DIN',maxw=w-4)
    cell(224,222,73,'GEHÄUSE   /   ENCLOSURE',enclosure,3.9)
    cell(297,222,46,'EINHEIT   /   UNITS','mm')
    cell(343,222,22,'SCALE',scale)
    cell(365,222,23,'FORMAT','A3')
    cell(388,222,23,'SHEET','1 / 1')
    if material is None:
        material='6061-T6' if d.cnc else ('OPEN   /   PROTOTYPE' if d.tracker else ('ALUMINIUM' if d.stock else 'ASA   /   PETG'))
    if finish is None:
        finish='BLACK ANODISED' if d.cnc else ('TO CONFIRM' if d.tracker else ('AS SUPPLIED' if d.stock else 'BLACK'))
    if fields:
        for x,w,(title,value) in zip((224,297,343,365),(73,46,22,46),fields):
            cell(x,234,w,title,value)
    else:
        cell(224,234,73,'WERKSTOFF   /   MATERIAL',material)
        cell(297,234,46,'OBERFLÄCHE   /   FINISH',finish)
        cell(343,234,22,'QTY','1')
        txt(367.5,236.7,'PROJECTION',2.38)
        txt(367.5,242.6,'3RD ANGLE',3.1,'DIN',maxw=15.8 if d.code=='OW-1455J-114' else None)
        circle(388.5,241,3.65,.28)
        circle(388.5,241,1.95,.28)
        line([(395,239),(404,237.35),(404,244.65),(395,243)],.28,close=True)
        axis(383.4,241,406,241)
        axis(388.5,236.4,388.5,245.6)
    txt(228,253,'openworks',8.4,'DIN',spacing=-.17)
    txt(228,261.4,'FUNKTECHNIK    /    RADIO SYSTEMS',2.95,'DIN',spacing=.19)
    notice='ACTUAL SIZE ONLY IN THE 1:1 OUTLINE' if d.full_size else 'REFERENCE DRAWING     /     DO NOT SCALE'
    if d.cnc:
        notice='USE WITH REV D CNC STEP     /     DO NOT SCALE'
    txt(228,267.4,instruction or notice,2.9,'Narrow',spacing=.08)
    txt(300,251.1,'BENENNUNG   /   PART NAME',2.45)
    txt(300,258.2,d.title,6,'DIN',maxw=106)
    txt(300,266.4,kind+'   /   '+d.detail.upper(),3.6,'DIN',spacing=.15)
    cell(224,272,40,'AUSGABE   /   DATE',date,3.62)
    cell(264,272,33,'SOURCE   /   GIT',revision,3.45)
    txt(300,274.8,'ZEICHNUNGSNUMMER   /   DRAWING NO.',2.6)
    txt(300,282.7,d.code,6.1,'DIN',spacing=.21)
    cell(366,272,19,'INDEX','03' if d.code=='OW-1455J-114' else
         '02' if d.cnc or d.code in ('OW-1455J-103','OW-1455J-201') else '01',4)
    txt(387,275,'STATUS',2.42)
    for i,s in enumerate(d.issue.split('   /   ')):
        txt(387,279.9+i*4.6,s,3.0,'DIN',maxw=22)


def draw(d,canvas_):
    global c
    c=canvas_
    c.saveState()
    c.scale(mm,mm)
    c.setLineCap(0)
    c.setLineJoin(1)
    frame()
    header(d)
    iso(d)
    face(d,False)
    face(d,True)
    edge_views(d)
    dimensions(d)
    section(d)
    if d.stock:
        stock_detail(d.stations[0],268,'1   /   N FLAT   2:1')
        stock_detail(d.stations[2],357,'3   /   USB-C FLAT   2:1')
    else:
        countersink()
        feature(d)
    schedule(d)
    identity(d,date=d.date,revision=d.revision)
    c.restoreState()
    c.showPage()


def document(target,plates,*,render=draw,group='1455J top plates',
             subject='Top plate interfaces and sections for the Hammond 1455J1201BK enclosure'):
    pdf=canvas.Canvas(str(target),pagesize=(W*mm,H*mm),invariant=1,pageCompression=1)
    pdf.setTitle('OpenWorks  |  '+(group if len(plates)>1 else plates[0].code+'  /  '+plates[0].title))
    pdf.setCreator('OpenWorks  /  Plate drawings')
    pdf.setSubject(subject)
    pdf.setAuthor('OpenWorks')
    for d in plates:
        pdf.bookmarkPage(d.code)
        pdf.addOutlineEntry(d.code+'   '+d.title+'   '+d.issue,d.code)
        render(d,pdf)
    pdf.save()


if __name__ == '__main__':
    stamp = datetime.fromisoformat(DATE).replace(tzinfo=timezone.utc)
    os.environ['SOURCE_DATE_EPOCH'] = str(int(stamp.timestamp()))
    OUT.mkdir(exist_ok=True,parents=True)
    for plate in PLATES:
        document(plate.path,[plate])
    document(OUT / 'OW-1455J-top-plates.pdf',PLATES)
