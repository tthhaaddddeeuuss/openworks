"""Read back the plotted views and compare key features with the 1455J sources.
This checks this family of files only. It is not a general STEP parser.
"""
from dataclasses import replace
import math
import re
import struct
import pdfplumber
from plates import PLATES, OUT, ROOT


def close(got, expected, tolerance=.006):
    return len(got)==len(expected) and all(abs(a-b)<=tolerance for a,b in zip(got,expected))


def require(condition, note):
    if not condition:
        raise ValueError(note)


def holes(d):
    for f in d.stations:
        yield f.x, 0, f.bore, f.height
        if f.square:
            for i in (-1, 1):
                for j in (-1, 1):
                    yield f.x+i*f.square/2, j*f.square/2, f.bolt, 0
    for i in (-1, 1):
        for j in (-1, 1):
            yield i*35.01, j*9.51, 3.5 if d.stock else 3.7, 0


def mesh(d, source):
    data=(ROOT/source).read_bytes()
    n=struct.unpack_from('<I',data,80)[0]
    require(len(data)==84+50*n, 'STL size')
    points=set()
    for tri in struct.iter_unpack('<12x9f2x',data[84:]):
        for i in (0,3,6):
            x,y,z=tri[i:i+3]
            points.add((x,-y,z))
    require(close([max(u)-min(u) for u in zip(*points)],d.size), 'Plate envelope')

    def ring(x,y,r,z,flat=0):
        rim=[v for u,v,w in points if abs(w-z)<.001 and abs(math.hypot(u-x,v-y)-r)<.006]
        require(len(rim)>18 and abs(max(rim)-y-(flat or r))<.035,
                f'Check ring at {x}, {y}, radius {r}, depth {z}, flat {flat}')

    for x,y,b,h in holes(d):
        if abs(x)>34:
            ring(x,y,3,0)
            ring(x,y,b/2,3)
            ring(x,y,b/2,1.323 if d.tracker or d.number=='114' else 1.32)
        else:
            ring(x,y,b/2,0,h-b/2 if h else 0)
    for f in d.stations:
        if f.recess:
            r,depth=f.recess
            ring(f.x,0,r/2,3-depth)
            ring(f.x,0,r/2,3)
    if d.marked:
        for r in (.6,1.2):
            ring(d.stations[1].x-3.49189,10.74694,r,.6)


def step(d):
    raw=(ROOT/d.model).read_text()
    entities=dict(re.findall(r'#(\d+)\s*=\s*(.*?);',raw,re.S))
    points={}
    for k,v in entities.items():
        if v.startswith('CARTESIAN_POINT'):
            xyz=tuple(map(float,v.split('(')[2].split(')')[0].split(',')))
            if len(xyz)==3:
                points[k]=xyz
    surfaces=[]
    cones=[]
    for v in entities.values():
        if v.startswith(('CYLINDRICAL_SURFACE','CONICAL_SURFACE')):
            ref=re.search(r'#(\d+)',v)[1]
            point=re.search(r'#(\d+)',entities[ref])[1]
            x,y,z=points[point]
            values=list(map(float,v.rstrip(')').split(',')[2:]))
            if len(values)==1:
                surfaces.append((x,y,values[0]*2))
            else:
                cones.append(math.degrees(values[1])*2)
    require(close(cones,[82]*4),'STEP countersink angle')
    for x,y,b,h in holes(d):
        require(any(close(s,(x,y,b)) for s in surfaces),f'STEP bore {x} {y} {b}')
        if h:
            a=math.sqrt((b/2)**2-(h-b/2)**2)
            for sign in (-1,1):
                target=x+a*sign,h-b/2,3 if d.cnc else 0
                require(any(close(p,target) for p in points.values()), f'STEP flat {target}')
    if d.cnc:
        require((0,0,14.5) in surfaces, 'CNC rear pocket')


def shapes(page):
    return [tuple(o[k]*25.4/72 for k in ('x0','top','width','height'))
            for o in page.curves+page.rects]


def printed_view(d,page):
    # PDF geometry is in points. Convert to mm on paper and independently
    # compare the two 2:1 faces, four edge views and screw patterns.
    fonts={c['fontname'].split('+')[-1] for c in page.chars}
    require(fonts=={'DINAlternate-Bold','ArialNarrow','ArialMT'}, f'{d.code} drawing fonts')
    boxes=shapes(page)
    def box(*args):
        require(any(close(b,args,.012) for b in boxes),f'{d.code} PDF profile {args}')
    w,h,t=d.size
    require(close((page.width*25.4/72,page.height*25.4/72),(420,297)), 'A3')
    for cx,m in ((124.5,2),(324,-2)):
        box(cx-w,114-h,2*w,2*h)
        for x,y,b,flat in holes(d):
            height=flat if flat else b
            box(cx+m*x-b,114-2*y-2*height+b,2*b,2*height)
            if abs(x)>34:
                cs=5.715 if d.stock else 6
                box(cx+m*x-cs,114-2*y-cs,2*cs,2*cs)
        for f in d.stations:
            if f.recess:
                r=f.recess[0]
                box(cx+m*f.x-r,114-r,2*r,2*r)
    for y in (54.5,166):
        box(124.5-w,y-t,2*w,2*t)
    for x in (19,226):
        box(x-t,114-h,2*t,2*h)
    text=''.join(v['text'] for v in page.chars)
    for s in [d.code,'AUSSEN','INSIDE','OPENING SCHEDULE','3RD ANGLE','INTENDED USE','SECTION']:
        require(s in text, f'Missing label {s}')
    require('(cid:' not in text and '\x00' not in text, 'Missing glyph')
    if d.full_size:
        # Measure the actual-size inset separately from the principal views.
        box(273-w/2,35-h/2,w,h)
        for x,y,b,flat in holes(d):
            height=flat if flat else b
            box(273+x-b/2,35-y-height+b/2,b,height)
        require(any(close([edge[k]*25.4/72 for k in ('x0','top','width','height')],
                          (223,57,100,0)) for edge in page.lines),'100 mm bar')
    if d.cnc:
        require(text.count('+0.05/0')>=2, 'CNC USB tolerances')


def stock(d):
    # The supplied panel is uncut. Measure the original seats and envelope
    # in box coordinates. Its 1.524 model thickness is nominally 1.5 mm.
    data=(ROOT/d.model).read_bytes()
    pts={tri[i:i+3] for tri in struct.iter_unpack('<12x9f2x',data[84:]) for i in (0,3,6)}
    spans=[max(v)-min(v) for v in zip(*pts)]
    require(close(spans,(78,27,1.524)), 'Supplied panel size')
    for x,y,b,_ in holes(d):
        if abs(x)<34:
            continue
        for z,r in ((1.4,b/2),(2.924,5.715/2)):
            count=sum(abs(w-z)<.001 and abs(math.hypot(u-x,v-y)-r)<.004 for u,v,w in pts)
            require(count>=30, f'Supplied seat at {x}, {y}')
    for f,expected in zip(d.stations,[(-22.8,16.3,15.25),(0,6.6,0),(22.8,15.8,15)]):
        require(close((f.x,f.bore,f.height),expected),'Stock drilling dimensions')


def connector_guide():
    from connectors import D, LORA, TRACKER, NAME, TOP, ROW, SCALE, target
    mesh(D['SV'],D['SV'].model)
    with pdfplumber.open(OUT/NAME) as doc:
        require(len(doc.pages)==1,'Single connector sheet')
        page=doc.pages[0]
        require(close([page.width*25.4/72,page.height*25.4/72],[420,297]),'Connector sheet A3')
        fonts={c['fontname'].split('+')[-1] for c in page.chars}
        require(fonts=={'DINAlternate-Bold','ArialNarrow'},'Connector sheet fonts')
        boxes=shapes(page)
        links={a['uri'] for a in page.hyperlinks}
        for cx,rows in [(43,LORA),(244,TRACKER)]:
            for i,(key,*_) in enumerate(rows):
                d=D[key]
                cy=TOP+i*ROW+11.8
                require(target(key) in links,'Connector link '+key)
                w,h,_=d.size
                for x,y,b,height in [(0,0,w,h),*holes(d)]:
                    height=height or b
                    box=(cx+SCALE*(x-b/2),cy+SCALE*(-y+b/2-height),SCALE*b,SCALE*height)
                    if b==w:
                        box=(cx-SCALE*w/2,cy-SCALE*h/2,SCALE*w,SCALE*h)
                    require(any(close(v,box,.012) for v in boxes),f'{key} profile at {x},{y}')
        ticks=sum(close([v['width']*25.4/72,v['height']*25.4/72],[3.3,2.7])
                  for v in page.curves)
        require(ticks==19,'18 preferred RF positions and one legend mark')
        print(NAME,'checked')


if __name__=='__main__':
    connector_guide()
    with pdfplumber.open(OUT/'OW-1455J-top-plates.pdf') as book:
        require(len(book.pages)==len(PLATES),'Sheet count')
        for d,combined in zip(PLATES,book.pages):
            if d.stock:
                stock(d)
            elif d.cnc or d.tracker:
                step(d)
                if d.tracker:
                    mesh(d,d.model.replace('.step','.stl'))
            else:
                mesh(d,d.model)
                if d.number=='114':
                    step(replace(d,model=d.model.replace('.stl','.step')))
                    a,b,c=d.stations
                    require(close((a.x,b.x,c.x),(-21,2.75,26.5)), 'Tracker flange positions')
                    require(close((b.x-a.x,c.x-b.x),(23.75,23.75)), 'Rotary spacing')
            with pdfplumber.open(d.path) as pdf:
                require(len(pdf.pages)==1,'Single sheet')
                printed_view(d,pdf.pages[0])
                printed_view(d,combined)
            print(d.code,'checked')
