"""Read back the six companion sheets, the two sets and the actual build files."""
import math
import re
import struct
import pdfplumber
from check import close, require, shapes
from parts import ROOT, OUT, PARTS, BOOKS, HALOW, REV
from sleds import DRILLS, FIXINGS, SLOTS, WALL


class Mesh:
    def __init__(self,d,extent):
        data=(ROOT/d.model).read_bytes()
        if data.startswith(b'solid sled'):
            pts={tuple(map(float,line.split()[1:])) for line in data.splitlines() if b'vertex' in line}
        else:
            require(len(data)==84+50*struct.unpack_from('<I',data,80)[0],'Binary STL length')
            pts={tri[i:i+3] for tri in struct.iter_unpack('<12x9f2x',data[84:]) for i in (0,3,6)}
        self.points=pts
        require(close([max(c)-min(c) for c in zip(*pts)],extent),d.code+' STL envelope')

    def at(self,x,y,z):
        require(any(close(p,(x,y,z)) for p in self.points),f'STL point {x}, {y}, {z}')

    def ring(self,x,y,z,r):
        rim=[(u,v) for u,v,w in self.points if abs(w-z)<.004 and abs(math.hypot(u-x,v-y)-r)<.004]
        require(len(rim)>=24 and close([max(c)-min(c) for c in zip(*rim)],(2*r,2*r),.015),
                f'STL ring {x}, {y}, {z}, radius {r}')

    def rounded(self,w,h,r,z):
        for i in (-1,1):
            for j in (-1,1):
                self.at(i*w/2,j*(h/2-r),z)
                self.at(i*(w/2-r),j*h/2,z)
                a=r*(1-1/math.sqrt(2))
                self.at(i*(w/2-a),j*(h/2-a),z)


def plate_source(d):
    m=Mesh(d,(77.90,26.90,17.4 if d.cup else 3))
    for x in (-35.01,35.01):
        for y in (-9.51,9.51):
            for z,r in ((0,3),(1.32,1.85),(3,1.85)):
                m.ring(x,y,z,r)
    for z in (0,3):
        m.rounded(77.9,26.9,4,z)
    if d.usb:
        w,h,r,p,pitch=d.usb
        for z in (0,2.2):
            m.rounded(w,h,r,z)
        for z in (2.2,3):
            m.rounded(p,9.2,1,z)
        for x in (-pitch/2,pitch/2):
            m.ring(x,0,2.2,1.4)
            m.ring(x,0,0,2.6 if pitch==18.5 else 1.4)
            if pitch==18.5:
                m.ring(x,0,1.2,1.4)
    if d.cup:
        for af,z in ((21.8,0),(20.6,.6),(20.6,14.4),(23.7,3),(23.7,17.4)):
            for i in range(6):
                a=i*math.pi/3
                m.at(af*math.cos(a)/math.sqrt(3),af*math.sin(a)/math.sqrt(3),z)
        for z in (14.4,17.4):
            m.ring(0,0,z,8.05)


def rak_source(d):
    m=Mesh(d,(96,74,10))
    for x,y in FIXINGS:
        for z,r in [(0,1.45),(.9,1.45),(2,2.55)]:
            m.ring(x,y,z,r)
    for z in (0,2):
        for x,y,w,h in SLOTS:
            for i in (-1,1):
                for j in (-1,1):
                    m.at(x+i*w/2,y+j*h/2,z)
        for x,y in [(96,15.3),(88.5,22.8),(96,30.3)]:
            m.at(x,y,z)
    for x,y in WALL:
        for z in (2,10):
            m.at(x,y,z)
    for x in (0,96):
        for s in (-1,1):
            for y,z in [(37,0),(37,1.5),(34.6,1.5),(34.6,2)]:
                m.at(x,s*y,z)


def halow_source(d):
    m=Mesh(d,(98.9,218,1.6))
    for x,y,b in DRILLS:
        for z in (0,1.6):
            m.ring(x,y,z,b/2)
    raw=(ROOT/HALOW/'sled.dxf').read_text()
    bores=re.findall(r'CIRCLE\n8\nDRILL\n10\n(.*?)\n20\n(.*?)\n40\n(.*?)\n',raw)
    require(sorted((float(x),float(y),2*float(r)) for x,y,r in bores)==sorted(DRILLS),'DXF drill list')
    profile=re.findall(r'VERTEX\n8\nPROFILE\n10\n(.*?)\n20\n(.*?)\n42\n(.*?)\n',raw)
    require(len(profile)==8 and '70\n1\n0\nVERTEX' in raw,'Closed DXF profile')
    expected=[(97.4,0),(98.9,1.5),(98.9,216.5),(97.4,218),(1.5,218),(0,216.5),(0,1.5),(1.5,0)]
    for i,((x,y,b),p) in enumerate(zip(profile,expected)):
        require(close((float(x),float(y),float(b)),(*p,0 if i%2 else math.tan(math.pi/8))),'R1.5 corner')
        for z in (0,1.6):
            m.at(*p,z)


def pdf_view(d,page):
    require(close((page.width*25.4/72,page.height*25.4/72),(420,297)),'Sheet size')
    paths=shapes(page)

    def box(*args):
        require(any(close(p,args,.012) for p in paths),f'{d.code} PDF profile {args}')

    def hole(u,v,b):
        box(u-b/2,v-b/2,b,b)

    content=''.join(c['text'] for c in page.chars)
    for s in [d.code,REV,'3RD ANGLE','INTENDED USE','PROCESS','ASSEMBLY','INSPECTION','SECTION','ISOMETRIE',*d.issue.split('   /   ')]:
        require(s in content,'Missing PDF text '+s)
    require('(cid:' not in content and '\x00' not in content,'Missing glyph')
    if d.group=='bottom-plates':
        for cx in (124.5,324):
            box(cx-77.9,87.1,155.8,53.8)
            for x in (cx-70.02,cx+70.02):
                for y in (114-19.02,114+19.02):
                    hole(x,y,7.40)
                    hole(x,y,12)
            if d.usb:
                w,h,r,p,pitch=d.usb
                box(cx-w,114-h,2*w,2*h)
                box(cx-p,104.8,2*p,18.4)
                for x in (cx-pitch,cx+pitch):
                    hole(x,114,5.6)
                    if pitch==18.5:
                        hole(x,114,10.4)
            if d.cup:
                hole(cx,114,32.2)
                for af in (20.6,21.8,23.7):
                    k=2*af/math.sqrt(3)
                    box(cx-k,114-af,2*k,2*af)
        if d.cup:
            for y in (54.5,159):
                box(85.55,y,77.9,3)
            for x in (29,217):
                box(x,100.55,3,26.9)
        else:
            for y in (51.5,163):
                box(46.6,y,155.8,6)
            for x in (16,223):
                box(x,87.1,6,53.8)
    elif d.code=='OW-1455J-401':
        for x0,k in ((63,1),(364,-1)):
            box(min(x0,x0+k*96),77,96,74)
            box(min(x0+k*.8,x0+k*66),91.4,65.2,51.6)
            for x,y in FIXINGS:
                for b in (2.9,5.1):
                    hole(x0+k*x,114+y,b)
            for x,y,w,h in SLOTS:
                box(x0+k*x-w/2,114+y-h/2,w,h)
        for x in (29,189):
            box(x,77,2,74)
        for y in (55,171):
            box(63,y,96,2)
    else:
        box(47,75,218,98.9)
        box(292,83,109,49.45)
        for x,y,b in DRILLS:
            hole(47+y,75+x,b)
            hole(401-y/2,83+x/2,b/2)
        for x in (18,279):
            box(x,75,1.6,98.9)
        for y in (45,188):
            box(47,y,218,1.6)
    return content


if __name__=='__main__':
    for group,book in BOOKS.items():
        parts=[d for d in PARTS if d.group==group]
        with pdfplumber.open(OUT/group/book) as combined:
            require(len(parts)==len(combined.pages),'Book length')
            for d,page in zip(parts,combined.pages):
                if group=='bottom-plates':
                    plate_source(d)
                elif d.code=='OW-1455J-401':
                    rak_source(d)
                else:
                    halow_source(d)
                with pdfplumber.open(d.path) as pdf:
                    require(len(pdf.pages)==1,'Single sheet')
                    require(pdf_view(d,pdf.pages[0])==pdf_view(d,page),'Book content')
                print(d.code,'checked')
