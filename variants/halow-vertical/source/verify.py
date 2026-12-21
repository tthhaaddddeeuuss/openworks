"""Re-read files from disk, independent of generator. Run without -O."""
from collections import Counter, defaultdict
from pathlib import Path
from math import dist, pi, isclose
import sys
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parents[1]
OUT = BASE/'files'
if not __debug__:
    sys.exit('Run without -O')

def grid(xs,ys,d=2.9):
    return [(x,y,d) for x in xs for y in ys]

# Local coordinates derived separately from board edge datums.
pi_mount=grid([9.5,58.5],[124.5,182.5])
ups_mount=grid([3.5,52.5],[18.5,76.5])
join=grid([15,53],[7,110])
ties=grid([60,67],[112],3.2)+grid([8,15,51,58],[219],3.2)
sizes={'frame':(74,228,1.6,pi_mount+join+ties),'tray':(56,115,2,ups_mount+grid([9,47],[6,109])),
       'gauge':(74,20,1.6,grid([15,53],[10])),'gauge-foot':(56,20,2,grid([9,47],[10]))}

def dxf(name,w,h,holes):
    data=(OUT/(name+'.dxf')).read_text().splitlines()
    assert len(data)%2==0 and data[-1]=='EOF'
    records=[]
    for code,value in zip(data[::2],data[1::2]):
        if int(code)==0:
            records.append({0:value})
        else:
            records[-1][int(code)]=value
    circles=[]
    profiles={}
    for s in records:
        if s[0]=='CIRCLE':
            circles.append((float(s[10]),float(s[20]),2*float(s[40])))
        if s[0]=='POLYLINE':
            assert s[70]=='1'
            profiles[s[8]]=[]
        if s[0]=='VERTEX':
            profiles[s[8]].append(tuple(float(s[i]) for i in (10,20,42)))
    assert sorted(circles)==sorted(holes)
    expected={'PROFILE':(0,0,w,h,1.5)}
    if name=='frame':
        expected['WINDOW']=(5,13,63,104,2.5)
    assert profiles.keys()==expected.keys()
    for key,(a,b,c,d,r) in expected.items():
        vertices=profiles[key]
        pts=[(c-r,b),(c,b+r),(c,d-r),(c-r,d),(a+r,d),(a,d-r),(a,b+r),(a+r,b)]
        assert len(vertices)==8
        for i,(x,y,bulge) in enumerate(vertices):
            assert (x,y)==pts[i] and abs(bulge-(0 if i%2 else 2**.5-1))<1e-10
    return circles

def inspect(name,w,h,t,holes):
    raw=(OUT/(name+'.stl')).read_text().splitlines()
    assert raw[0]=='solid '+name and raw[-1]=='endsolid '+name
    n=(len(raw)-2)//7
    assert len(raw)==2+7*n
    edges=Counter()
    adj=defaultdict(set)
    vol=0.
    for i in range(1,len(raw)-1,7):
        assert raw[i].startswith('facet normal ') and raw[i+1].strip()=='outer loop'
        assert raw[i+5].strip()=='endloop' and raw[i+6].strip()=='endfacet'
        assert all(row.strip().startswith('vertex ') for row in raw[i+2:i+5])
        face=tuple(float(v) for row in [raw[i]]+raw[i+2:i+5] for v in row.split()[-3:])
        a,b,c=face[3:6],face[6:9],face[9:12]
        for u,v in ((a,b),(b,c),(c,a)):
            assert dist(u,v)>1e-6
            edges[u,v]+=1
            adj[u].add(v)
        cross=lambda u,v: [u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)]
        dot=lambda u,v: sum(x*y for x,y in zip(u,v))
        sub=lambda u,v: [x-y for x,y in zip(u,v)]
        assert dot(cross(sub(b,a),sub(c,a)),face[:3])>1e-8
        vol+=dot(a,cross(b,c))/6
    assert all(cnt==1 and edges[b,a]==1 for (a,b),cnt in edges.items())
    todo=[a]; seen=set()
    while todo:
        v=todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(adj[v]-seen)
    assert seen==set(adj)
    assert len(adj)-len(edges)//2+n==2-2*(len(holes)+(name=='frame'))
    for axis,limit in zip(zip(*adj),(w,h,t)):
        assert abs(min(axis))<1e-6 and abs(max(axis)-limit)<1e-5
    ideal=(w*h-(4-pi)*1.5**2)*t
    if name=='frame':
        ideal-=(58*91-(4-pi)*2.5**2)*t
    for x,y,d in holes:
        r=d/2
        ideal-=pi*r*r*t
        levels=[(t,r),(0,r)]
        if t==2:
            R=2.6
            levels=[(0,R),(R-r,r),(t,r)]
            ideal-=pi*(R-r)*((R*R+R*r+r*r)/3-r*r)
        for z,radius in levels:
            ring=[dist(p[:2],(x,y)) for p in adj if abs(p[2]-z)<1e-5]
            assert sum(abs(e-radius)<2e-5 for e in ring)==32 and min(ring)>radius-2e-5
    assert isclose(vol,ideal,rel_tol=.001)
    print(f'{name:11}  {w} x {h} x {t}   {len(holes):2} bores   {n:4} facets   {vol:9.2f} / {ideal:9.2f} mm³')

def interfaces(files):
    # Project actual bore centres onto the mating plane. The complete Z stroke
    # of each battery post intersects the frame plane, inside the window.
    def place(name,x0,y0,flip=False):
        w,h,_,_=sizes[name]
        return {(x0+(w-x if flip else x),y0+(h-y if flip else y)) for x,y,d
                in files[name] if d==2.9}
    fixed=place('frame',0,0)
    assert place('gauge',0,0)==place('gauge-foot',6,0)
    for flip in (False,True):
        lower=place('tray',6,1,flip)
        assert lower & fixed=={(x,y) for x,y,d in join}
        posts=lower-fixed
        assert posts=={(x,y) for x in (9.5,58.5)
                       for y in ((39.5,97.5) if flip else (19.5,77.5))}
        # Analytical distance to the R2.5 rectangular aperture, post radius 2.25.
        for x,y in posts:
            a,b=abs(x-34)-26.5,abs(y-58.5)-43
            inside=2.5-min(0,max(a,b))-dist((max(a,0),max(b,0)),(0,0))
            assert inside-2.25>=2
    # No rear screw seat or top nut may break into another hole.
    for name,cuts in files.items():
        radii=[(x,y,(2.6 if d==2.9 else d/2)) for x,y,d in cuts]
        for i,(x,y,r) in enumerate(radii):
            for u,v,s in radii[i+1:]:
                assert dist((x,y),(u,v))-r-s>=1
    print('Mounts    gauge and bridges aligned, both UPS orientations clear the frame')

def screen():
    # Worst-case arithmetic using acceptance limits for measured parts.
    # An extruded, constant section gives the same limits throughout insertion.
    def check(title,actual,limit):
        assert actual+1e-9>=limit,(title,actual,limit)
        print(f'{title:44} {actual:5.2f}   >= {limit:.2f} mm')
    print('\nConditional checks, subject to the hardware limits in README')
    check('Groove roots minus frame, total',74.49-74.1,.30)
    check('Far rail engagement, frame against one wall',2.5-(75.51-73.9),.80)
    check('Groove minus stock (measured groove >= 1.9)',1.9-1.7,.20)
    check('Body length minus frame, total',229.5-228.2,1.0)
    check('Right rib to 8 mm side plug, full float',73.9-2.5-62-8-.3,1)
    check('Left rib to opposite 2 mm projections',6-.3-2-2.5,1)
    check('Tray back to rear wall, flush heads',7.8-5.1-2.1,.5)
    check('Pi assembly to front, including RF plug',39.64-(8.2+1.7+4.1+24.7),.8)
    check('UPS to front, including free pogos',39.64-(8.2-4.9+24.1+11.1),.8)
    check('Cell/holder to tray',23.9-23.3,.5)
    check('Holder to posts each side (centred)',(49-4.5-44)/2,.20)
    check('Cell pack to window edge, nominal', (58-44)/2,2)
    check('Ø5.2 seat edge to tray edge',3.5-2.6,.8)
    check('Web under rear countersinks',1.9-(5.2-2.9)/2,.7)
    check('PCB end gap after 14 mm UPS plug',121-101-14-.6,4)
    check('Top space after 20 mm from Pi edge',228-206-20-.5,1)
    check('Bottom space after 14 mm from UPS edge',16-14-.5,1)
    print('Rejected flat stack on upper frame (nominal): '
          f'{8+1.6+24+11.1:.2f} mm > 40.02 mm clear depth')
    print('Rejected stock K length: 170 mm of bare PCBs > 160 mm body')

if __name__=='__main__':
    print('Rev A   |   DXF and STL readback   |   mesh / analytic volume')
    files={}
    for name,(w,h,t,holes) in sizes.items():
        files[name]=dxf(name,w,h,holes)
        inspect(name,w,h,t,files[name])
    interfaces(files)
    svg=ET.parse(OUT/'template.svg').getroot()
    assert [svg.get(k) for k in ('width','height','viewBox')]==['210mm','297mm','0 0 210 297']
    assert len(svg.findall('.//{*}circle'))==sum(len(v[3])*(1+(v[2]==2)) for v in sizes.values())
    screen()
    print('\nPASS for file geometry and stated assumptions only. Physical fit and power are open.')
